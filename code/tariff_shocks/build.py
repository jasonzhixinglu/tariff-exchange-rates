"""Single build command for the Trading Blows event and tariff-shock reconstruction.

    python code/tariff_shocks/build.py            # uses cached raw data, fetches anything missing
    python code/tariff_shocks/build.py --refresh  # re-download API extracts first

Steps: fetch sources -> transcribe Table A.1 -> digitize Figure 2 -> build shocks
-> write audit files -> draw Figure 2 -> validation report.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_shocks  # noqa: E402
import digitize_figure2  # noqa: E402
import extract_table_a1  # noqa: E402
import fetch_sources  # noqa: E402
import figures  # noqa: E402
import validate  # noqa: E402
from paths import OUT, OUT_AUDIT  # noqa: E402


def write_audit():
    import pandas as pd
    acts = pd.read_csv(os.path.join(OUT, "event_actions.csv"))
    ex = acts[(acts["in_baseline"] == 0) | (acts["in_table"] == 0)]
    cols = ["action_id", "row_id", "event_date", "imposing", "component", "products", "in_table",
            "in_baseline", "exclusion_reason", "shock_pp", "magnitude_status", "source"]
    ex[cols].to_csv(os.path.join(OUT_AUDIT, "excluded_actions.csv"), index=False)
    un = acts[acts["magnitude_status"] == "unresolved"]
    un[cols + ["coding_note"]].to_csv(os.path.join(OUT_AUDIT, "unresolved_actions.csv"), index=False)
    print("audit: %d excluded/non-table actions, %d unresolved" % (len(ex), len(un)))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    steps = [("fetch sources", lambda: fetch_sources.main(["--refresh"] if "--refresh" in argv else [])),
             ("extract Table A.1", extract_table_a1.main),
             ("digitize Figure 2", digitize_figure2.main),
             ("build shocks", build_shocks.main),
             ("audit files", write_audit),
             ("figures", figures.main),
             ("validate", validate.main)]
    for name, fn in steps:
        t = time.time()
        print("== %s" % name)
        fn()
        print("   (%.1fs)" % (time.time() - t))


if __name__ == "__main__":
    main()
