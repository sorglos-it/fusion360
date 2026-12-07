# -*- coding: utf-8 -*-
"""Toolbar icon for Inserts: a part with a stepped hole and an insert above it.

    python tools/inserts/make_icon.py

Reuses the renderer of tools/template/make_icon.py, only the shapes differ.
"""
import os
import sys
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
icon = runpy.run_path(os.path.join(REPO, 'tools', 'template', 'make_icon.py'), run_name='icon')
DARK, ACCENT = icon['DARK'], icon['ACCENT']

# Normalised 0..1, y up. Body left and right of the hole, the insert on top.
icon['SHAPES'][:] = [
    (DARK, [(0.05, 0.05), (0.38, 0.05), (0.38, 0.55), (0.05, 0.55)]),
    (DARK, [(0.62, 0.05), (0.95, 0.05), (0.95, 0.55), (0.62, 0.55)]),
    (DARK, [(0.05, 0.05), (0.95, 0.05), (0.95, 0.15), (0.05, 0.15)]),
    (ACCENT, [(0.36, 0.62), (0.64, 0.62), (0.64, 0.95), (0.36, 0.95)]),
    (DARK, [(0.45, 0.62), (0.55, 0.62), (0.55, 0.95), (0.45, 0.95)]),
]

sys.argv = [sys.argv[0], '--root', os.path.join(REPO, 'apps', 'desktop-inserts'), '--addin', 'Inserts']
icon['main']()
