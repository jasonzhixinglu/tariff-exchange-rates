"""Rebuild the follow-up analysis end to end (see README.md).

    python build.py            # everything except the hourly FX download (uses the cache in raw/hourly)
    python build.py --fetch    # also re-download hourly FX (yfinance keeps only the last 730 days)
    python build.py --report   # also render tariff_shock_FOLLOWUP_REPORT.pdf
"""
import sys
import time

import actions
import est_2018
import events_2025
import figures_2018
import figures_2025
import fx_hourly
import retaliation_compare
import run_counterfactual
import validate

STEPS = [
    ("per-action bilateral shocks", actions.main),
    ("2018-20 estimation (event jackknife)", est_2018.main),
    ("2025 announcement units and FX windows", events_2025.main),
    ("validation checks", validate.main),
    ("retaliation across episodes", retaliation_compare.main),
    ("Models A/B/C counterfactuals", run_counterfactual.main),
    ("figures 1-2", figures_2018.main),
    ("figures 3-5", figures_2025.main),
]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--fetch" in sys.argv:
        fx_hourly.fetch()
    for name, fn in STEPS:
        t = time.time()
        print("==> %s" % name, flush=True)
        fn()
        print("    %.0fs" % (time.time() - t), flush=True)
    if "--report" in sys.argv:
        import make_report
        make_report.main()
