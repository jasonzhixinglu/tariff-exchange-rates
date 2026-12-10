"""Paths for the panel exercise (average protection and relative treatment).

Kept separate from the replication: code in code/tariff_panel/, outputs in data/tariff_panel/.
The tariff databases are rebuilt in memory with code/tariff_shocks/build_shocks.py.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data", "tariff_panel")
RAW = os.path.join(DATA, "raw")
PANEL = os.path.join(DATA, "panel")
RESULTS = os.path.join(DATA, "results")
FIGURES = os.path.join(DATA, "figures")
SHOCKS_CODE = os.path.join(ROOT, "code", "tariff_shocks")
if SHOCKS_CODE not in sys.path:
    sys.path.insert(0, SHOCKS_CODE)
