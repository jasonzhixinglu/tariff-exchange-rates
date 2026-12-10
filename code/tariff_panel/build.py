"""Single entry point for the panel exercise (average protection and relative treatment).

    python code/tariff_panel/build.py            # cached FX data; downloads anything missing
    python code/tariff_panel/build.py --refresh  # re-download the FX and control series

Steps: fetch FX and controls -> build the bilateral tariff panels (from the replication's tariff
databases, rebuilt in memory) -> estimation, tests, model comparison, robustness -> tables.md.
The replication outputs in data/tariff_shocks/ are not modified.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analysis  # noqa: E402
import fetch_fx  # noqa: E402


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    for name, fn in (("fetch FX and controls", lambda: fetch_fx.fetch(refresh="--refresh" in argv)),
                     ("estimate", analysis.main)):
        t = time.time()
        print("== %s" % name)
        fn()
        print("   (%.1fs)" % (time.time() - t))


if __name__ == "__main__":
    main()
