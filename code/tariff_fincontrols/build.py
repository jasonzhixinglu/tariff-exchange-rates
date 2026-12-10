"""Run the financial-controls follow-up end to end.

    python build.py            # everything except downloading (raw files must exist)
    python build.py --fetch    # download the raw financial data first
    python build.py --from slp # start at a given step
"""
import importlib
import sys
import time

STEPS = [
    ("fin_data", "main"),       # financial panel, coverage, timing, consistency checks
    ("audit", "main"),          # reproduce the previous 2018-20 results; document the specification
    ("adjust", "main"),         # specification D: normal comovement, decomposition, loading bootstrap
    ("estimate", "run_specs"),  # A, B1-B5, C1-C6, C5t with the event jackknife
    ("estimate", "common_sample"),
    ("fin_resp", "run"),        # responses of the financial variables
    ("dynamics", "main"),       # subsequent announcements, distributed lag, isolated events
    ("slp", "main"),            # smooth local projections
    ("estimate", "summarize_all"),
    ("influence", "main"),
    ("fc_figures", "main"),
    ("fc_report", "main"),
]


def main(argv):
    if "--fetch" in argv:
        import fetch_fin
        fetch_fin.fetch()
    start = argv[argv.index("--from") + 1] if "--from" in argv else None
    on = start is None
    t0 = time.time()
    for mod, fn in STEPS:
        on = on or mod == start
        if not on:
            continue
        print("==> %s.%s" % (mod, fn), flush=True)
        getattr(importlib.import_module(mod), fn)()
        print("    (%.0fs)" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
