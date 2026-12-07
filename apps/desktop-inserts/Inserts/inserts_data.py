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

MAKERS = ('ruthex', 'jlc3dp', 'custom')

def _h(diameter, depth, wall, cb_diameter=None, cb_depth=None):
    return dict(diameter=diameter, depth=depth, wall=wall,
                cb_diameter=cb_diameter, cb_depth=cb_depth)


# Ruthex, metric rows of the size table "GROESSE" on every insert product page,
# e.g. https://www.ruthex.de/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen
# (image 1Tabelle.PT05, read 2026-12-07). Hole = d3, depth = "L + 1 mm min",
# wall = "min. w". Inch (UNC) rows are left out.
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

CATALOG = {
    'ruthex': RUTHEX,
    'jlc3dp': JLC3DP,
}


def sizes(maker):
    """Sizes of one maker in table order, e.g. ['M2', 'M2.5', ...]."""
    return list(CATALOG.get(maker, {}).keys())


def hole(maker, size):
    """The hole dict for maker/size, or None when the table has no such row."""
    return CATALOG.get(maker, {}).get(size)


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
