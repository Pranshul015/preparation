"""Rebuild every bank/*.json file. Run: python3 generators/build_all.py"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for mod in ["lr_sets", "lr_single", "lr_verbal", "qa_single", "qa_di", "ar", "va_vocab", "va_grammar", "va_short", "va_rc"]:
    importlib.import_module(mod).build()
