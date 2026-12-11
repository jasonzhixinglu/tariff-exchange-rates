"""Build the consolidated empirical application end to end (about 12 minutes, half of it the loading bootstrap).

    python cs_build.py          # estimation, results, events, timing, figures, report
    python cs_build.py report   # re-render figures and the report only
    python cs_fetch2025.py      # refresh the downloaded 2021-25 financial data (not part of the build)

cs_events runs before cs_estimate: the "no implementation dates" set reads results/r_classification.csv.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = ["cs_events.py", "cs_estimate.py", "cs_results.py", "cs_finresp.py", "cs_timing.py", "cs_theory.py", "cs_figures.py", "cs_report.py"]


def main(argv):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    for s in STEPS[-2:] if "report" in argv else STEPS:
        print(">>", s, flush=True)
        subprocess.run([sys.executable, s], cwd=HERE, check=True, env=env)


if __name__ == "__main__":
    main(sys.argv[1:])
