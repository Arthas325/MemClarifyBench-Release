# -*- coding: utf-8 -*-
"""Convenience launcher: python run.py runner.par_batch [args]."""
import importlib
import os
import sys

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "code")
sys.path.insert(0, CODE)
if len(sys.argv) < 2:
    raise SystemExit("usage: python run.py <module> [arguments]")
module = sys.argv[1]
sys.argv = [module] + sys.argv[2:]
target = os.path.join(CODE, *module.split(".")) + ".py"
if not os.path.isfile(target):
    raise SystemExit("unknown package module: %s" % module)
importlib.import_module(module).main()
