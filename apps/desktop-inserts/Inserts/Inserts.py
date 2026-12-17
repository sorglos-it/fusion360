# -*- coding: utf-8 -*-
"""
Inserts - Fusion 360 add-in entry point.

One button, one dialog: pick a maker (Ruthex, JLC3DP, custom) and a size,
click points, sketch points, circles or spots on a planar face, and every one
gets the receiving hole for a heat-set insert. The hole table and the user's
templates live in inserts_data.py; the shared machinery in inserts_core.py.
"""

import os
import math
import sys
import importlib

import adsk.core
import adsk.fusion

# --- module loading ---------------------------------------------------------
# Fusion caches imported modules, so an edited helper would keep serving its
# old version until Fusion restarts. Dropping it from sys.modules before the
# import makes "stop, run" pick up changes.
#
# The name is renamed per add-in by tools/template/new_addin.py, which is what stops two
# add-ins built from this template from overwriting each other's core module.
_CORE_MODULE = 'inserts_core'

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)
if _CORE_MODULE in sys.modules:
    del sys.modules[_CORE_MODULE]
core = importlib.import_module(_CORE_MODULE)


# ============================================================== CONFIGURE ====

CMD_ID = 'thwInsertsCmd'
WORKSPACE_ID = 'FusionSolidEnvironment'
PANEL_IDS = ('SolidCreatePanel', 'SolidModifyPanel')

IN_MAKER = 'insMaker'
IN_SIZE = 'insSize'
IN_INFO = 'insInfo'
IN_DIA = 'insDia'
IN_DEPTH = 'insDepth'
IN_CB_DIA = 'insCbDia'
IN_CB_DEPTH = 'insCbDepth'
IN_NAME = 'insName'
IN_SAVE = 'insSave'
IN_POINTS = 'insPoints'
IN_FLIP = 'insFlip'
IN_THROUGH = 'insThrough'
IN_PLAY = 'insPlay'
IN_ROT = 'insRot'

CUSTOM_INPUTS = (IN_DIA, IN_DEPTH, IN_CB_DIA, IN_CB_DEPTH, IN_NAME, IN_SAVE)

RESOURCE_FOLDER = os.path.join(_DIR, 'resources', 'Inserts')
LANG_DIR = os.path.join(_DIR, 'lang')

if 'inserts_data' in sys.modules:
    del sys.modules['inserts_data']
import inserts_data as data  # noqa: E402

# =============================================================================

S = core.Strings(LANG_DIR)
S.load(core.FALLBACK_LANGUAGE)
_handlers = core.HandlerRegistry()
_control = None
_updating = False       # re-entrancy guard for inputChanged


def T(key, *args):
    return S.get(key, *args)


def fail(key, *args):
    """Raise an explainable error carrying a language-independent key."""
    raise core.AddInError(S, key, *args)


# ============================================================ YOUR CODE HERE ==

def _is(entity, cls):
    return entity is not None and entity.objectType == cls.classType()


def _mm(value_cm):
    return round(value_cm * 10.0, 4)


def _maker(inputs):
    item = inputs.itemById(IN_MAKER).selectedItem
    return data.MAKERS[item.index] if item else data.MAKERS[0]


def _size(inputs):
    item = inputs.itemById(IN_SIZE).selectedItem
    return item.name if item else ''


def _custom_hole(inputs):
    return dict(diameter=_mm(inputs.itemById(IN_DIA).value),
                depth=_mm(inputs.itemById(IN_DEPTH).value),
                cb_diameter=_mm(inputs.itemById(IN_CB_DIA).value) or None,
                cb_depth=_mm(inputs.itemById(IN_CB_DEPTH).value) or None)


def read_inputs(inputs):
    """Everything execute, preview and validate need, read in one place."""
    maker = _maker(inputs)
    size = _size(inputs)
    hole = _custom_hole(inputs) if maker == 'custom' else data.hole(maker, size)
    play = _mm(inputs.itemById(IN_PLAY).value)
    rotation = math.degrees(inputs.itemById(IN_ROT).value)

    targets = []
    points = inputs.itemById(IN_POINTS)
    for i in range(points.selectionCount):
        sel = points.selection(i)
        targets.append((sel.entity, sel.point))
    through = inputs.itemById(IN_THROUGH).value
    depth = _mm(inputs.itemById(IN_DEPTH).value)
    return dict(maker=maker, size=size, hole=hole, targets=targets, through=through, depth=depth,
                flip=inputs.itemById(IN_FLIP).value, play=play, rotation=rotation)


def is_insert(entry):
    return bool(entry) and entry.get('kind', 'hole') == 'hole'


def validate(values):
    entry = values['hole']
    if is_insert(entry) and not data.valid_hole(entry):
        fail('err.bad_hole')
    if not entry:
        fail('err.bad_hole')
    if entry and entry.get('kind') == 'bore' and not values.get('through', True) \
            and not values.get('depth', 0) > 0:
        fail('err.bad_hole')
    if (not is_insert(entry) or values.get('maker') in data.PLAY_INSERTS) \
            and not 0 <= values.get('play', 0) < 2:
        fail('err.bad_play')
    if not values['targets']:
        fail('err.no_points')


def _v(mm):
    return adsk.core.ValueInput.createByReal(mm / 10.0)


def _insert_input(holes, hole):
    if hole.get('cb_diameter'):
        inp = holes.createCounterboreInput(_v(hole['diameter']), _v(hole['cb_diameter']),
                                           _v(hole['cb_depth']))
    else:
        inp = holes.createSimpleInput(_v(hole['diameter']))
    inp.setDistanceExtent(_v(hole['depth']))
    # Flat bottom: the insert needs the full depth, a drill tip only wastes it.
    inp.tipAngle = adsk.core.ValueInput.createByString('180 deg')
    return inp


def _through(inp):
    """A hole deeper than the whole model, in the same direction the insert holes use.

    "Through all" left a skin or a core in the hole, and Fusion refuses a
    symmetric one. A plain depth past every body behaves like the insert holes.
    """
    box = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent.boundingBox
    depth_cm = box.minPoint.distanceTo(box.maxPoint) + 1.0
    inp.setDistanceExtent(adsk.core.ValueInput.createByReal(depth_cm))
    inp.tipAngle = adsk.core.ValueInput.createByString('180 deg')
    return inp


def _place(inp, entity, click, values):
    if _is(entity, adsk.fusion.SketchCircle):
        inp.setPositionBySketchPoint(entity.centerSketchPoint)
    elif _is(entity, adsk.fusion.SketchPoint):
        inp.setPositionBySketchPoint(entity)
    else:  # a planar face: the clicked spot
        inp.setPositionByPoint(entity, click)
    inp.isDefaultDirection = not values['flip']
    # Never a thread: insert, nut and screw holes are plain, whatever the hole dialog used last.
    inp.setToSimpleHole()


def _sketch_and_centre(component, entity, click):
    """Sketch to draw the nut pocket in, and its centre in that sketch.

    A sketch point's own sketch is reused: asking a sketch on a body face for its
    referencePlane fails once later features changed that face.
    """
    if _is(entity, adsk.fusion.SketchCircle):
        return entity.parentSketch, entity.centerSketchPoint.geometry
    if _is(entity, adsk.fusion.SketchPoint):
        return entity.parentSketch, entity.geometry
    sketch = component.sketches.add(entity)  # a planar face
    return sketch, sketch.modelToSketchSpace(click)


def _nut_pocket(component, entity, click, values, shape):
    sketch, c = _sketch_and_centre(component, entity, click)
    pts = [adsk.core.Point3D.create(c.x + x / 10.0, c.y + y / 10.0, 0) for x, y in shape['corners']]
    lines = sketch.sketchCurves.sketchLines
    for i in range(len(pts)):
        lines.addByTwoPoints(pts[i], pts[(i + 1) % len(pts)])
    # A circle or projected edge can split the polygon: cut every profile inside it.
    xs, ys = [p.x for p in pts], [p.y for p in pts]
    eps = 1e-4
    profiles = adsk.core.ObjectCollection.create()
    for i in range(sketch.profiles.count):
        box = sketch.profiles.item(i).boundingBox
        if (box.minPoint.x >= min(xs) - eps and box.maxPoint.x <= max(xs) + eps
                and box.minPoint.y >= min(ys) - eps and box.maxPoint.y <= max(ys) + eps):
            profiles.add(sketch.profiles.item(i))
    extrudes = component.features.extrudeFeatures
    inp = extrudes.createInput(profiles, adsk.fusion.FeatureOperations.CutFeatureOperation)
    direction = (adsk.fusion.ExtentDirections.PositiveExtentDirection if values['flip']
                 else adsk.fusion.ExtentDirections.NegativeExtentDirection)
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(_v(shape['depth'])), direction)
    extrudes.add(inp)


def build_result(values):
    """One feature (two for a nut) per clicked target."""
    design = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    # shortcut: everything goes into the active component; activate the component
    # first when the target body sits in another one.
    component = design.activeComponent
    holes = component.features.holeFeatures
    entry = values['hole']
    shape = data.cut(values['maker'], entry, values.get('play', 0), values.get('rotation', 0))
    for entity, click in values['targets']:
        if shape['kind'] == 'hole':
            inp = _insert_input(holes, shape)
        elif shape['kind'] == 'bore':
            inp = holes.createSimpleInput(_v(shape['diameter']))
            if values['through']:
                _through(inp)
            else:
                inp.setDistanceExtent(_v(values['depth']))
                inp.tipAngle = adsk.core.ValueInput.createByString('180 deg')
        elif shape['kind'] == 'countersink':
            inp = _through(holes.createCountersinkInput(
                _v(shape['bore']), _v(shape['cs_diameter']),
                adsk.core.ValueInput.createByString('90 deg')))
        elif shape['kind'] == 'counterbore':
            inp = _through(holes.createCounterboreInput(
                _v(shape['bore']), _v(shape['cb_diameter']), _v(shape['cb_depth'])))
        else:
            inp = _through(holes.createSimpleInput(_v(shape['bore'])))
        _place(inp, entity, click, values)
        try:
            holes.add(inp)
        except RuntimeError:
            # Pointing into the air ("no target body"): the other side is the part.
            inp.isDefaultDirection = not inp.isDefaultDirection
            holes.add(inp)
        if shape['kind'] == 'nut':
            # After the bore: the pocket removes the face the bore would start on.
            _nut_pocket(component, entity, click, dict(values, flip=not inp.isDefaultDirection), shape)


def info_text(maker, hole, play=data.DEFAULT_PLAY):
    if hole and not is_insert(hole):
        shape = data.cut(maker, hole, play)
        g = lambda v: '%g' % round(v, 2)  # noqa: E731
        if shape['kind'] == 'bore':
            return T('info.bore', g(shape['diameter']))
        if shape['kind'] == 'nut':
            text = T('info.nut', g(hole['s'] + 2 * play), g(shape['depth']))
        elif shape['kind'] == 'countersink':
            text = T('info.countersink', g(shape['cs_diameter']))
        else:
            text = T('info.head', g(shape['cb_diameter']), g(shape['cb_depth']))
        return text + '\n' + T('info.bore', g(shape['bore']))
    if not data.valid_hole(hole):
        return T('info.invalid')
    hole = data.cut(maker, hole, play)
    text = T('info.hole', '%g' % round(hole['diameter'], 2), '%g' % hole['depth'])
    if hole.get('cb_diameter'):
        text += '\n' + T('info.counterbore', '%g' % hole['cb_diameter'], '%g' % hole['cb_depth'])
    if hole.get('wall'):
        text += '\n' + T('info.wall', '%g' % hole['wall'])
    if maker == 'jlc3dp':
        text += '\n' + T('info.jlc')
    return text


def fill_sizes(inputs, maker, wanted=None):
    """Refill the size list for maker and pick wanted, else the first entry."""
    items = inputs.itemById(IN_SIZE).listItems
    items.clear()
    names = data.sizes(maker) if maker != 'custom' else \
        [T('size.new')] + sorted(data.load_templates())
    for name in names:
        items.add(name, name == wanted)
    if names and wanted not in names:
        items.item(0).isSelected = True


def refresh(inputs):
    """Show the custom fields only for custom; load a picked template; update the info."""
    global _updating
    _updating = True
    try:
        maker = _maker(inputs)
        for key in CUSTOM_INPUTS:
            inputs.itemById(key).isVisible = maker == 'custom'
        inputs.itemById(IN_PLAY).isVisible = maker in data.NORMS + data.PLAY_INSERTS
        inputs.itemById(IN_ROT).isVisible = maker in ('hexnut', 'locknut', 'squarenut')
        through = inputs.itemById(IN_THROUGH)
        through.isVisible = maker == 'bore'
        if maker == 'bore':
            inputs.itemById(IN_DEPTH).isVisible = not through.value
        if maker == 'custom':
            template = data.load_templates().get(_size(inputs))
            if template:
                inputs.itemById(IN_DIA).value = template['diameter'] / 10.0
                inputs.itemById(IN_DEPTH).value = template['depth'] / 10.0
                inputs.itemById(IN_CB_DIA).value = (template['cb_diameter'] or 0) / 10.0
                inputs.itemById(IN_CB_DEPTH).value = (template['cb_depth'] or 0) / 10.0
                inputs.itemById(IN_NAME).value = _size(inputs)
            hole = _custom_hole(inputs)
        else:
            hole = data.hole(maker, _size(inputs))
        inputs.itemById(IN_INFO).text = info_text(maker, hole, _mm(inputs.itemById(IN_PLAY).value))
    finally:
        _updating = False


def build_inputs(inputs):
    last = data.load_last()
    maker = last.get('maker') if last.get('maker') in data.MAKERS else data.MAKERS[0]

    drop = inputs.addDropDownCommandInput(IN_MAKER, T('in.maker'),
                                          adsk.core.DropDownStyles.TextListDropDownStyle)
    for code in data.MAKERS:
        drop.listItems.add(T('maker.' + code), code == maker)
    inputs.addDropDownCommandInput(IN_SIZE, T('in.size'),
                                   adsk.core.DropDownStyles.TextListDropDownStyle)
    fill_sizes(inputs, maker, last.get('size'))

    V = adsk.core.ValueInput.createByReal
    inputs.addValueInput(IN_DIA, T('in.diameter'), 'mm', V(last.get('diameter', 4.0) / 10.0))
    inputs.addValueInput(IN_DEPTH, T('in.depth'), 'mm', V(last.get('depth', 6.0) / 10.0))
    inputs.addValueInput(IN_CB_DIA, T('in.cb_diameter'), 'mm', V((last.get('cb_diameter') or 0) / 10.0))
    inputs.addValueInput(IN_CB_DEPTH, T('in.cb_depth'), 'mm', V((last.get('cb_depth') or 0) / 10.0))
    inputs.addStringValueInput(IN_NAME, T('in.name'), '')
    inputs.addBoolValueInput(IN_SAVE, T('in.save'), False, '', False)
    inputs.addValueInput(IN_PLAY, T('in.play'), 'mm', V(last.get('play', data.DEFAULT_PLAY) / 10.0))
    # Angles are radians internally; 'deg' is only the display unit.
    inputs.addValueInput(IN_ROT, T('in.rotation'), 'deg',
                         adsk.core.ValueInput.createByReal(math.radians(last.get('rotation', 0.0))))
    inputs.addTextBoxCommandInput(IN_INFO, T('in.info'), '', 4, True)

    selection = inputs.addSelectionInput(IN_POINTS, T('in.points'), T('in.points.prompt'))
    for name in ('SketchPoints', 'SketchCircles', 'PlanarFaces'):
        selection.addSelectionFilter(name)
    selection.setSelectionLimits(1, 0)

    inputs.addBoolValueInput(IN_THROUGH, T('in.through'), True, '', last.get('through', True))
    inputs.addBoolValueInput(IN_FLIP, T('in.flip'), True, '', bool(last.get('flip')))
    refresh(inputs)
    return selection


def remember(values):
    """Kept in last.json, so the next dialog - even after a restart - starts here."""
    hole = values['hole']
    last = dict(data.load_last(), maker=values['maker'], size=values['size'], flip=values['flip'],
                play=values.get('play', data.DEFAULT_PLAY), rotation=values.get('rotation', 0.0),
                through=values.get('through', True))
    if values['maker'] == 'bore' and not values.get('through', True):
        last['depth'] = values['depth']
    if values['maker'] == 'custom':
        last.update(diameter=hole['diameter'], depth=hole['depth'],
                    cb_diameter=hole.get('cb_diameter'), cb_depth=hole.get('cb_depth'))
    data.save_last(last)


def save_template(inputs):
    global _updating
    name = inputs.itemById(IN_NAME).value
    try:
        name = data.save_template(name, _custom_hole(inputs))
    except ValueError as err:
        fail('err.template_name' if str(err) == 'name' else 'err.bad_hole')
    _updating = True
    try:
        fill_sizes(inputs, 'custom', name)
    finally:
        _updating = False


def on_input_changed(inputs, changed):
    global _updating
    if changed.id == IN_MAKER:
        _updating = True
        try:
            fill_sizes(inputs, _maker(inputs))
            inputs.itemById(IN_PLAY).value = data.default_play(_maker(inputs)) / 10.0
        finally:
            _updating = False
    if changed.id == IN_SAVE:
        try:
            save_template(inputs)
        except core.AddInError as err:
            adsk.core.Application.get().userInterface.messageBox(str(err), T('cmd.name'))
    if changed.id in (IN_MAKER, IN_SIZE, IN_DIA, IN_DEPTH, IN_CB_DIA, IN_CB_DEPTH, IN_SAVE, IN_PLAY, IN_THROUGH):
        refresh(inputs)


# ========================================================= END OF TEMPLATE ====

def _run_command(inputs):
    values = read_inputs(inputs)
    validate(values)
    build_result(values)
    return values


class ExecuteHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        ui = adsk.core.Application.get().userInterface
        try:
            remember(_run_command(args.firingEvent.sender.commandInputs))
        except core.AddInError as err:
            ui.messageBox(str(err), T('cmd.name'))
        except Exception:
            core.report(ui, S, 'msg.exec_failed')


class ValidateHandler(adsk.core.ValidateInputsEventHandler):
    def notify(self, args):
        try:
            validate(read_inputs(args.firingEvent.sender.commandInputs))
            args.areInputsValid = True
        except Exception:
            args.areInputsValid = False


class InputChangedHandler(adsk.core.InputChangedEventHandler):
    def notify(self, args):
        if _updating:
            return
        try:
            changed = args.input
            on_input_changed(changed.parentCommand.commandInputs, changed)
        except Exception:
            pass


class CommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        ui = adsk.core.Application.get().userInterface
        try:
            command = args.command
            command.isRepeatable = True
            inputs = command.commandInputs

            # Whatever was selected before the button was pressed. Read it
            # before the inputs exist, then hand it to the selection input, so
            # clicking a line and then the button just works.
            preselected = []
            for i in range(ui.activeSelections.count):
                entity = ui.activeSelections.item(i).entity
                if entity and entity.objectType in (adsk.fusion.SketchPoint.classType(),
                                                    adsk.fusion.SketchCircle.classType()):
                    preselected.append(entity)

            selection = build_inputs(inputs)
            for entity in preselected:
                selection.addSelection(entity)

            _handlers.add(command.execute, ExecuteHandler())
            _handlers.add(command.validateInputs, ValidateHandler())
            _handlers.add(command.inputChanged, InputChangedHandler())
        except Exception:
            core.report(ui, S, 'msg.dialog_failed')


def run(context):
    global _control
    ui = None
    try:
        ui = adsk.core.Application.get().userInterface
        S.load(core.detect_language())

        # A definition left behind by a previous run would keep its old label
        # and its old handler, so drop it first.
        stale = ui.commandDefinitions.itemById(CMD_ID)
        if stale:
            stale.deleteMe()

        icons = RESOURCE_FOLDER if os.path.isdir(RESOURCE_FOLDER) else ''
        definition = ui.commandDefinitions.addButtonDefinition(
            CMD_ID,
            core.display_name(T('cmd.name'), core.read_version(_DIR, 'Inserts')),
            T('cmd.tooltip'), icons)
        _handlers.add(definition.commandCreated, CommandCreatedHandler())

        panel = core.find_panel(ui, WORKSPACE_ID, PANEL_IDS)
        if not panel:
            ui.messageBox(T('msg.panel_missing'), T('cmd.name'))
            return
        _control = core.add_button(ui, panel, definition)
    except Exception:
        if ui:
            core.report(ui, S, 'msg.run_failed')


def stop(context):
    global _control
    ui = None
    try:
        ui = adsk.core.Application.get().userInterface
        core.remove_button(ui, WORKSPACE_ID, PANEL_IDS, CMD_ID)
        _control = None
        _handlers.clear()
    except Exception:
        if ui:
            core.report(ui, S, 'msg.stop_failed')
