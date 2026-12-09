"""Single build command for the Trading Blows databases and the Figure 3, 4 and B.1 replication.

    python code/tariff_shocks/build.py            # uses cached raw data, fetches anything missing
    python code/tariff_shocks/build.py --refresh  # re-download API extracts first

Steps: fetch sources -> transcribe Table A.1 -> digitize Figure 2 and the local-projection figures
(3, 4, B.1) -> build both databases (author/, corrected/) -> Figure 2 per database -> validation
report -> market data -> local projections for both databases -> robustness (ablations,
Mexico/Turkey, leave-one-event-out).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_shocks  # noqa: E402
import digitize_figure2  # noqa: E402
import digitize_lp_figures  # noqa: E402
import extract_table_a1  # noqa: E402
import fetch_market_data  # noqa: E402
import fetch_sources  # noqa: E402
import figures  # noqa: E402
import lp_figures  # noqa: E402
import robustness  # noqa: E402
import validate  # noqa: E402


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    refresh = ["--refresh"] if "--refresh" in argv else []
    steps = [("fetch sources", lambda: fetch_sources.main(refresh)),
             ("extract Table A.1", extract_table_a1.main),
             ("digitize Figure 2", digitize_figure2.main),
             ("digitize Figures 3, 4 and B.1", digitize_lp_figures.main),
             ("build databases", build_shocks.main),
             ("Figure 2 per database", figures.main),
             ("validate", validate.main),
             ("fetch market data", lambda: fetch_market_data.main(refresh)),
             ("local projections (Figures 3, 4, B.1)", lp_figures.main),
             ("robustness", robustness.main)]
    for name, fn in steps:
        t = time.time()
        print("== %s" % name)
        fn()
        print("   (%.1fs)" % (time.time() - t))


if __name__ == "__main__":
    main()
