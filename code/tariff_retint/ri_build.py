"""Rebuild the retaliation-intensity follow-up end to end:

  python ri_build.py          # gamma -> LP replicates (parallel) -> smooth LP -> results -> figures -> report
  python ri_build.py report   # only re-render the report

Run from code/tariff_retint with PYTHONIOENCODING=utf-8. Total time about 20 minutes on 32 cores.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [["ri_gamma.py"], ["ri_estimate.py"], ["ri_slp.py"], ["ri_results.py"], ["ri_figures.py"], ["ri_report.py"]]


def main(argv):
    steps = STEPS[-1:] if argv[:1] == ["report"] else STEPS
    env = dict(os.environ, PYTHONIOENCODING="utf-8", OMP_NUM_THREADS="1")
    for s in steps:
        print(">>", " ".join(s), flush=True)
        subprocess.run([sys.executable] + s, cwd=HERE, env=env, check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
