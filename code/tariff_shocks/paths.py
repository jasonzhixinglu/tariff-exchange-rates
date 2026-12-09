"""Shared paths for the tariff-shock replication (code/tariff_shocks)."""
import os

CODE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(CODE))
DATA = os.path.join(ROOT, "data", "tariff_shocks")
RAW = os.path.join(DATA, "raw")            # original downloads, untouched
INPUTS = os.path.join(DATA, "inputs")      # hand-curated inputs (transcriptions, coding)
OUT = DATA                                 # deliverable CSVs live at the top level
OUT_DIGITIZED = os.path.join(DATA, "digitized")
OUT_AUDIT = os.path.join(DATA, "audit")
OUT_FIG = os.path.join(DATA, "figures")
