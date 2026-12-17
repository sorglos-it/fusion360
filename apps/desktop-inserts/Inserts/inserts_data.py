# -*- coding: utf-8 -*-
"""
Hole sizes for heat-set threaded inserts, plus the user's own templates and
the last choice. No Fusion import here, so tests/test_inserts.py can check it
offline.

All lengths are in mm. Fusion works in cm; Inserts.py converts.
A hole is a dict: diameter, depth, wall (minimum wall around it, info only)
and optionally cb_diameter / cb_depth, a counterbore at the top for an insert
with a collar. Neither maker recommends a chamfer, so there is none.
"""

import io
import os
import json
import math

MAKERS = ('ruthex', 'jlc3dp', 'custom', 'bore', 'hexnut', 'locknut', 'squarenut', 'countersunk', 'socket', 'buttonhead')

# Clearance the add-in adds to nut and head pockets by default, so printed
# parts fit. Not from a standard - a starting value the user changes in the dialog.
DEFAULT_PLAY = 0.2

# Inserts whose hole gets the print tolerance on its diameter.
PLAY_INSERTS = ('ruthex',)

def _h(diameter, depth, wall, cb_diameter=None, cb_depth=None):
    return dict(diameter=diameter, depth=depth, wall=wall,
                cb_diameter=cb_diameter, cb_depth=cb_depth)


# Ruthex, metric rows of the size table "GROESSE" on every insert product page,
# e.g. https://www.ruthex.de/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen
# (image 1Tabelle.PT05, read 2026-12-07). Hole = d3, depth = "L + 1 mm min",
# wall = "min. w". JLC3DP offers no inch inserts.
RUTHEX = {
    'M2 (RX-M2x4)':            _h(3.2, 4.0 + 1, 1.3),
    'M2.5 (RX-M2.5x5.7)':      _h(4.0, 5.7 + 1, 1.6),
    'M3 Short (RX-M3x4.0)':    _h(4.0, 4.0 + 1, 1.6),
    'M3 (RX-M3x5.7)':          _h(4.0, 5.7 + 1, 1.6),
    'M3 Voron (RX-M3x5x4)':    _h(4.4, 4.0 + 1, 1.3),
    'M4 Short (RX-M4Sx4.0)':   _h(5.6, 4.0 + 1, 2.1),
    'M4 (RX-M4x8.1)':          _h(5.6, 8.1 + 1, 2.1),
    'M5 Short (RX-M5Sx5.8)':   _h(6.4, 5.8 + 1, 2.6),
    'M5 (RX-M5x9.5)':          _h(6.4, 9.5 + 1, 2.6),
    'M6 Short (RX-M6x6.8)':    _h(8.0, 6.8 + 1, 3.3),
    'M6 (RX-M6x12.7)':         _h(8.0, 12.7 + 1, 3.3),
    'M8 (RX-M8x12.7)':         _h(9.6, 12.7 + 1, 4.5),
    'M10':                     _h(12.0, 12.7 + 1, 6.0),
    # Inch (UNC) rows of the same table.
    '#2-56':                   _h(3.2, 4.0 + 1, 1.3),
    '#4-40 Short':             _h(4.0, 3.56 + 1, 1.6),
    '#4-40':                   _h(4.0, 5.7 + 1, 1.6),
    '#6-32 Short':             _h(4.8, 3.8 + 1, 1.8),
    '#6-32':                   _h(4.8, 7.1 + 1, 1.8),
    '#8-32 Short':             _h(5.6, 4.7 + 1, 2.1),
    '#8-32':                   _h(5.6, 8.1 + 1, 2.1),
    '#10-24 / #10-32 UNF':     _h(6.4, 9.5 + 1, 2.6),
    '1/4"-20 Short':           _h(8.0, 6.4 + 1, 3.3),
    '1/4"-20':                 _h(8.0, 12.7 + 1, 3.3),
    '5/16"-18':                _h(9.6, 12.7 + 1, 4.5),
    '3/8"-16':                 _h(11.9, 12.7 + 1, 6.0),
}

# JLC3DP threaded insert service, table "Insert Hole Requirements",
# https://jlc3dp.com/help/article/threaded-insert-service (read 2026-12-07).
# Hole Depth, hole diameter, Boss Depth / Boss diameter, Insert Hole Wall.
# JLC only offers these eight types - no M2, M2.5, M6 or larger.
JLC3DP = {
    'M3 TTH-M3*6.25-HD4.7':       _h(4.0, 7.0, 3.0, 4.7, 1.0),
    'M3 DPLK-M3':                 _h(3.9, 7.0, 3.0),
    'M3 ELH1-M3*5.8*0.56-HD5.56': _h(3.8, 7.0, 3.0, 5.6, 0.8),
    'M3 M3*4*3':                  _h(3.6, 5.0, 3.0),
    'M3 M3*4*5':                  _h(3.6, 7.0, 3.0),
    'M4 M4*5*4':                  _h(4.6, 6.0, 3.0),
    'M4 M4*5*8':                  _h(4.6, 10.0, 3.0),
    'M5 M5*6*5':                  _h(5.9, 7.0, 3.0),
}

# ---------------------------------------------------- standard parts ----
# Nominal maximum sizes from the standards; the dialog adds the play.
# Checked 2026-12-07 against (the DIN/ISO texts themselves are paid; where only
# a secondary source was found it is named as such):
#   ISO 4032:1999 Tab. 1 sample, https://cdn.standards.iteh.ai/samples/26382/0f8d850e82f741f5b13e5ed78b236426/ISO-4032-1999.pdf
#   DIN 562 (secondary), https://fasten.it/norms/norm/din_562
#   ISO 10642 (secondary), https://fasten.it/norms/norm/din_en_iso_10642
#   ISO 4762, https://fasten.it/norms/norm/din_en_iso_4762 and the ISO 4762:1997 sample at standards.iteh.ai
#   ISO 7380-1, https://fasten.it/norms/norm/din_en_iso_7380-1
#   ISO 273 medium (secondary), https://www.albanycountyfasteners.com/media/6b/b8/g0/1764944339/clearance-hole-chart.pdf
# ISO 10642 M2/M2.5 (2020 edition) are left out: only one unchecked source.

# Screw clearance hole, ISO 273 medium series.
BORE = {'M2': 2.4, 'M2.5': 2.9, 'M3': 3.4, 'M4': 4.5, 'M5': 5.5, 'M6': 6.6, 'M8': 9.0}

# Inch screws, normal fit, from the "Clearance Hole Chart" of Albany County Fasteners
# (secondary source), https://www.albanycountyfasteners.com/media/6b/b8/g0/1764944339/clearance-hole-chart.pdf
# Read in inch, converted here. M10/M12 come from the same chart (ISO 273 normal fit).
UNC_BORE = [(size, round(inch * 25.4, 2)) for size, inch in (
    ('#2', 0.0960), ('#4', 0.1285), ('#6', 0.1495), ('#8', 0.1800), ('#10', 0.2055),
    ('1/4"', 0.2656), ('5/16"', 0.3438), ('3/8"', 0.4062), ('7/16"', 0.4688), ('1/2"', 0.5312))]

# Plain clearance holes: ISO 273 medium, then the inch ones. Default play 0 - the
# clearance already is the fit.
BOREHOLE = dict([(size, dict(kind='bore', d=d)) for size, d in list(BORE.items()) + [('M10', 11.0), ('M12', 13.5)]]
                + [(size, dict(kind='bore', d=d)) for size, d in UNC_BORE])


def default_play(maker):
    return 0.0 if maker == 'bore' else DEFAULT_PLAY


def _nut(size, s, m):
    return dict(kind='nut', s=s, m=m, bore=BORE[size])


def _head(size, dk, k=None):
    return dict(kind='countersink' if k is None else 'counterbore', dk=dk, k=k, bore=BORE[size])


# Hex nut ISO 4032: width across flats s, height m max.
HEXNUT = {size: _nut(size, s, m) for size, s, m in (
    ('M2', 4.0, 1.6), ('M2.5', 5.0, 2.0), ('M3', 5.5, 2.4), ('M4', 7.0, 3.2),
    ('M5', 8.0, 4.7), ('M6', 10.0, 5.2), ('M8', 13.0, 6.8))}

# Lock nut with nylon ring DIN 985 (withdrawn 1987, still the usual name): s, total
# height h max. https://www.fasten.it/norms/norm/din_985 - DIN 985 has no M2 or M2.5.
LOCKNUT = {size: _nut(size, s, m) for size, s, m in (
    ('M3', 5.5, 4.0), ('M4', 7.0, 5.0), ('M5', 8.0, 5.0), ('M6', 10.0, 6.0), ('M8', 13.0, 8.0))}

# Square nut, thin, DIN 562: s, m max.
SQUARENUT = {size: _nut(size, s, m) for size, s, m in (
    ('M2', 4.0, 1.2), ('M2.5', 5.0, 1.6), ('M3', 5.5, 1.8), ('M4', 7.0, 2.2),
    ('M5', 8.0, 2.7), ('M6', 10.0, 3.2), ('M8', 13.0, 4.0))}

# Countersunk socket screw ISO 10642, 90 degree head, theoretical head diameter dk.
COUNTERSUNK = {size: _head(size, dk) for size, dk in (
    ('M3', 6.72), ('M4', 8.96), ('M5', 11.20), ('M6', 13.44), ('M8', 17.92))}

# Socket head cap screw ISO 4762: dk max, k max.
SOCKET = {size: _head(size, dk, k) for size, dk, k in (
    ('M2', 3.8, 2.0), ('M2.5', 4.5, 2.5), ('M3', 5.5, 3.0), ('M4', 7.0, 4.0),
    ('M5', 8.5, 5.0), ('M6', 10.0, 6.0), ('M8', 13.0, 8.0))}

# Button head socket screw ISO 7380-1: dk max, k max.
BUTTONHEAD = {size: _head(size, dk, k) for size, dk, k in (
    ('M3', 5.7, 1.65), ('M4', 7.6, 2.2), ('M5', 9.5, 2.75), ('M6', 10.5, 3.3), ('M8', 14.0, 4.4))}

NORMS = ('bore', 'hexnut', 'locknut', 'squarenut', 'countersunk', 'socket', 'buttonhead')

CATALOG = {
    'ruthex': RUTHEX,
    'jlc3dp': JLC3DP,
    'bore': BOREHOLE,
    'hexnut': HEXNUT,
    'locknut': LOCKNUT,
    'squarenut': SQUARENUT,
    'countersunk': COUNTERSUNK,
    'socket': SOCKET,
    'buttonhead': BUTTONHEAD,
}


def sizes(maker):
    """Sizes of one maker in table order, e.g. ['M2', 'M2.5', ...]."""
    return list(CATALOG.get(maker, {}).keys())


def hole(maker, size):
    """The hole dict for maker/size, or None when the table has no such row."""
    return CATALOG.get(maker, {}).get(size)


def polygon(sides, across_flats, rotation_deg=0.0):
    """Corners of a regular polygon around (0, 0) with the given width
    across flats, in mm. A flat lies parallel to the x axis at rotation 0."""
    radius = across_flats / 2.0 / math.cos(math.pi / sides)
    start = math.radians(rotation_deg) - math.pi / 2 + math.pi / sides
    return [(radius * math.cos(start + 2 * math.pi * i / sides),
             radius * math.sin(start + 2 * math.pi * i / sides)) for i in range(sides)]


def polygon_area(corners):
    """Shoelace area of a closed polygon, mm^2."""
    n = len(corners)
    return abs(sum(corners[i][0] * corners[(i + 1) % n][1] - corners[(i + 1) % n][0] * corners[i][1]
                   for i in range(n))) / 2.0


def cut(maker, entry, play=DEFAULT_PLAY, rotation_deg=0.0):
    """What to cut for one entry, all in mm.

    kind 'hole'        - insert hole: diameter, depth, optional counterbore
    kind 'nut'         - nut pocket: corners, depth, plus a through bore
    kind 'countersink' - through bore with a 90 degree countersink
    kind 'counterbore' - through bore with a counterbore for the head
    """
    kind = entry.get('kind', 'hole')
    if kind == 'hole':
        out = dict(entry, kind='hole')
        if maker in PLAY_INSERTS:
            # Once on the diameter, not per side: the insert holds by its press fit.
            out['diameter'] = entry['diameter'] + play
        return out
    if kind == 'bore':
        return dict(kind='bore', diameter=entry['d'] + play)
    if kind == 'nut':
        sides = 4 if maker == 'squarenut' else 6
        return dict(kind='nut', corners=polygon(sides, entry['s'] + 2 * play, rotation_deg),
                    depth=entry['m'] + play, bore=entry['bore'])
    if kind == 'countersink':
        return dict(kind='countersink', bore=entry['bore'], cs_diameter=entry['dk'] + 2 * play)
    return dict(kind='counterbore', bore=entry['bore'],
                cb_diameter=entry['dk'] + 2 * play, cb_depth=entry['k'] + play)


def valid_hole(entry):
    """True when diameter and depth are positive and a counterbore, if any,
    is wider than the hole and shallower than it."""
    if not entry:
        return False
    d, t = entry.get('diameter'), entry.get('depth')
    cd, ct = entry.get('cb_diameter'), entry.get('cb_depth')
    if not d or not t or d <= 0 or t <= 0:
        return False
    if not cd and not ct:
        return True
    return bool(cd and ct) and cd > d and 0 < ct < t


# ------------------------------------------------------------ user data ----

def data_dir():
    """Per-user folder outside the add-in, so an update does not wipe it."""
    base = os.environ.get('APPDATA') or os.path.expanduser('~/Library/Application Support')
    return os.path.join(base, 'Sorglos', 'Inserts')


def _load(name, default, folder=None):
    path = os.path.join(folder or data_dir(), name)
    try:
        with io.open(path, encoding='utf-8') as handle:
            value = json.load(handle)
        return value if isinstance(value, type(default)) else default
    except Exception:
        return default


def _save(name, value, folder=None):
    folder = folder or data_dir()
    if not os.path.isdir(folder):
        os.makedirs(folder)
    path = os.path.join(folder, name)
    # Write a temp file first so a crash cannot leave half a JSON behind.
    with io.open(path + '.tmp', 'w', encoding='utf-8') as handle:
        handle.write(json.dumps(value, indent=2, ensure_ascii=False))
    os.replace(path + '.tmp', path)


def load_templates(folder=None):
    """{name: hole} of the user's own templates; bad rows are dropped."""
    raw = _load('templates.json', {}, folder)
    out = {}
    for name, entry in raw.items():
        if not isinstance(entry, dict):
            continue
        try:
            row = _h(float(entry['diameter']), float(entry['depth']), None,
                     float(entry['cb_diameter']) if entry.get('cb_diameter') else None,
                     float(entry['cb_depth']) if entry.get('cb_depth') else None)
        except (KeyError, TypeError, ValueError):
            continue
        if name.strip() and valid_hole(row):
            out[name.strip()] = row
    return out


def save_template(name, entry, folder=None):
    """Add or replace one template. Returns the cleaned name."""
    name = (name or '').strip()
    if not name:
        raise ValueError('name')
    if not valid_hole(entry):
        raise ValueError('hole')
    templates = load_templates(folder)
    templates[name] = _h(entry['diameter'], entry['depth'], None,
                         entry.get('cb_diameter') or None, entry.get('cb_depth') or None)
    _save('templates.json', templates, folder)
    return name


def load_last(folder=None):
    return _load('last.json', {}, folder)


def save_last(choice, folder=None):
    try:
        _save('last.json', choice, folder)
    except Exception:
        pass  # remembering is a convenience; never fail the command over it
