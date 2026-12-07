# -*- coding: utf-8 -*-
"""Forwards to apps/desktop-inserts/tests/test_inserts.py, like tools/template/test_addin.py."""
import os
import sys
import runpy

TARGET = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                      'apps', 'desktop-inserts', 'tests', 'test_inserts.py')
sys.argv[0] = TARGET
runpy.run_path(TARGET, run_name='__main__')
