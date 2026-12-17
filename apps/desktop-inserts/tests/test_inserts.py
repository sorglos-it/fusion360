# -*- coding: utf-8 -*-
"""Check the Inserts add-in without Fusion.

    python apps/desktop-inserts/tests/test_inserts.py

First the generic template check (manifest, import, all five language files,
icons), then the hole tables, the template file and the point selection rules.
"""
import os
import sys
import types
import runpy
import shutil
import tempfile
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ADDIN = os.path.join(os.path.dirname(HERE), 'Inserts')
GENERIC = os.path.join(REPO, 'apps', 'desktop-template', 'tests', 'test_addin.py')

failures = []


def check(condition, message):
    print('  %s %s' % ('ok   ' if condition else 'FAIL ', message))
    if not condition:
        failures.append(message)


print('== generic add-in check')
generic = subprocess.call([sys.executable, GENERIC, '--path', ADDIN])
check(generic == 0, 'template check passes')

print('== hole tables')
sys.path.insert(0, ADDIN)
import inserts_data as data  # noqa: E402

for maker in ('ruthex', 'jlc3dp'):
    rows = data.sizes(maker)
    check(rows, '%s has sizes' % maker)
    bad = [s for s in rows if not data.valid_hole(data.hole(maker, s))]
    check(not bad, '%s: every row is a valid hole %s' % (maker, bad or ''))
    check(all(data.hole(maker, s)['diameter'] < 15 and data.hole(maker, s)['depth'] < 20
              for s in rows), '%s: no value off by a factor of ten' % maker)
check(data.hole('ruthex', 'M3 (RX-M3x5.7)')['diameter'] == 4.0, 'Ruthex M3 hole is 4.0 mm (d3)')
check(abs(data.hole('ruthex', 'M3 (RX-M3x5.7)')['depth'] - 6.7) < 1e-9, 'Ruthex M3 depth is L + 1 = 6.7 mm')
check(abs(data.hole('ruthex', '#6-32')['depth'] - 8.1) < 1e-9 and data.hole('ruthex', '3/8"-16')['diameter'] == 11.9,
      'Ruthex UNC rows: #6-32 depth 7.1 + 1, 3/8"-16 hole 11.9')
check(data.hole('jlc3dp', 'M3 TTH-M3*6.25-HD4.7')['cb_diameter'] == 4.7, 'JLC TTH has its 4.7 mm boss')
check(not any(s.startswith('M2') for s in data.sizes('jlc3dp')), 'JLC3DP offers no M2')
check(data.sizes('custom') == [] and data.hole('custom', 'x') is None, 'custom has no table')
check(not data.valid_hole(dict(diameter=4, depth=6, cb_diameter=3, cb_depth=1)), 'counterbore narrower than hole is refused')
check(not data.valid_hole(dict(diameter=4, depth=6, cb_diameter=5, cb_depth=None)), 'half a counterbore is refused')
check(not data.valid_hole(dict(diameter=0, depth=6)), 'zero diameter is refused')

print('== nuts and screws')
import math  # noqa: E402
check(set(data.NORMS) <= set(data.MAKERS), 'every standard is selectable')
for maker in data.NORMS:
    rows = data.sizes(maker)
    # Thread size in mm: metric from the name, inch from the bore table's own diameter order.
    holes = [data.cut(maker, data.hole(maker, s), 0)['diameter' if maker == 'bore' else 'bore']
             for s in rows]
    metric = [(float(s[1:]), h) for s, h in zip(rows, holes) if s.startswith('M')]
    check(rows and all(h >= t for t, h in metric) and all(h > 0 for h in holes),
          '%s: every through hole is wider than the thread' % maker)
hexagon = data.cut('hexnut', data.hole('hexnut', 'M3'), 0.2)
check(len(hexagon['corners']) == 6, 'hex nut pocket has six corners')
check(abs(min(abs(y) for _, y in hexagon['corners']) - 0) < 1e-9
      and abs(max(y for _, y in hexagon['corners']) - 2.95) < 1e-9,
      'hex pocket is 5.5 + 2 x 0.2 = 5.9 mm across flats')
check(abs(hexagon['depth'] - 2.6) < 1e-9 and hexagon['bore'] == 3.4, 'hex pocket depth m + play, ISO 273 bore')
bore = data.cut('bore', data.hole('bore', 'M5'), data.default_play('bore'))
check(bore['kind'] == 'bore' and bore['diameter'] == 5.5, 'M5 clearance hole ISO 273 = 5.5 with default play 0')
check(data.default_play('hexnut') == 0.2, 'other kinds keep 0.2 play')
check(data.hole('bore', '#10')['d'] == 5.22 and data.hole('bore', 'M12')['d'] == 13.5, 'UNC #10 = 5.22 mm, M12 = 13.5 mm')
lock = data.cut('locknut', data.hole('locknut', 'M6'), 0.2)
check(len(lock['corners']) == 6 and abs(lock['depth'] - 6.2) < 1e-9, 'lock nut DIN 985: hex pocket, h + play')
square = data.cut('squarenut', data.hole('squarenut', 'M4'), 0.0, 45)
check(abs(data.polygon_area(square['corners']) - 49.0) < 1e-6, 'square pocket area s^2, also rotated')
check(abs(max(x for x, _ in square['corners']) - 7.0 / math.sqrt(2)) < 1e-9, 'rotation 45 puts a corner on the x axis')
cs = data.cut('countersunk', data.hole('countersunk', 'M5'), 0.2)
check(cs['kind'] == 'countersink' and abs(cs['cs_diameter'] - 11.6) < 1e-9, 'countersink dk + 2 x play')
cb = data.cut('buttonhead', data.hole('buttonhead', 'M3'), 0.2)
check(cb['kind'] == 'counterbore' and abs(cb['cb_depth'] - 1.85) < 1e-9, 'button head pocket k + play')
check(data.cut('ruthex', data.hole('ruthex', 'M3 (RX-M3x5.7)'))['kind'] == 'hole', 'inserts stay plain holes')
check(abs(data.cut('ruthex', data.hole('ruthex', 'M3 (RX-M3x5.7)'), 0.2)['diameter'] - 4.2) < 1e-9,
      'Ruthex M3 with 0.2 print tolerance: 4.2 mm')
check(data.cut('jlc3dp', data.hole('jlc3dp', 'M4 M4*5*4'), 0.2)['diameter'] == 4.6, 'JLC3DP gets no tolerance')
check(data.hole('ruthex', 'M3 (RX-M3x5.7)')['diameter'] == 4.0, 'the table itself stays untouched')

print('== templates and last choice')
folder = tempfile.mkdtemp()
try:
    check(data.load_templates(folder) == {}, 'no file means no templates')
    data.save_template('  Mine  ', dict(diameter=4.2, depth=7, cb_diameter=None, cb_depth=None), folder)
    data.save_template('Boss', dict(diameter=4.0, depth=7, cb_diameter=5.0, cb_depth=1.0), folder)
    loaded = data.load_templates(folder)
    check(sorted(loaded) == ['Boss', 'Mine'], 'templates round-trip, name trimmed')
    check(loaded['Boss']['cb_diameter'] == 5.0, 'counterbore survives the round-trip')
    for name, entry in (('', dict(diameter=4, depth=6)), ('x', dict(diameter=-1, depth=6))):
        try:
            data.save_template(name, entry, folder)
            check(False, 'bad template %r refused' % name)
        except ValueError:
            check(True, 'bad template %r refused' % name)
    with open(os.path.join(folder, 'templates.json'), 'w') as handle:
        handle.write('{"ok": {"diameter": 3, "depth": 5}, "broken": {"diameter": "x"}, "list": []}')
    check(list(data.load_templates(folder)) == ['ok'], 'hand-edited bad rows are dropped')
    with open(os.path.join(folder, 'templates.json'), 'w') as handle:
        handle.write('not json')
    check(data.load_templates(folder) == {}, 'a broken file does not crash')
    data.save_last(dict(maker='jlc3dp', size='M4 M4*5*8'), folder)
    check(data.load_last(folder)['size'] == 'M4 M4*5*8', 'last choice round-trips')
finally:
    shutil.rmtree(folder)

print('== point selection')
runpy.run_path(GENERIC, run_name='stubs')['install_adsk_stubs']()
import Inserts as addin  # noqa: E402


class Kind(object):
    def __init__(self, name):
        self.name = name

    def classType(self):
        return self.name


for name in ('SketchPoint', 'SketchCircle', 'ConstructionPoint', 'BRepVertex', 'BRepFace'):
    setattr(sys.modules['adsk.fusion'], name, Kind(name))


def entity(kind):
    return types.SimpleNamespace(objectType=kind)


hole = data.hole('ruthex', 'M3 (RX-M3x5.7)')


def error_of(**values):
    base = dict(hole=hole, targets=[(entity('SketchPoint'), None)])
    base.update(values)
    try:
        addin.validate(base)
        return None
    except Exception as err:
        return getattr(err, 'key', repr(err))


check(error_of() is None, 'a sketch point alone is enough')
check(error_of(targets=[(entity('BRepFace'), (0, 0, 0))]) is None, 'a click on a face is enough')
check(error_of(targets=[]) == 'err.no_points', 'no point is refused')
check(error_of(hole=None) == 'err.bad_hole', 'a missing hole is refused')
nut = data.hole('hexnut', 'M3')
check(error_of(hole=nut, play=0.2) is None, 'a hex nut with normal play is accepted')
check(error_of(hole=nut, play=-0.1) == 'err.bad_play', 'negative play is refused')

print()
print('FAILED: %d' % len(failures) if failures else 'all checks passed')
sys.exit(1 if failures else 0)
