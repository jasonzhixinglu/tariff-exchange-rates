"""python fn_build.py: bloc estimation, application to 2025, figures, PDF (needs the output of code/tariff_consolidated/cs_build.py)."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for s in ("fn_bloc.py", "fn_calib.py", "fn_figures.py", "fn_report.py"):
    subprocess.run([sys.executable, s], cwd=HERE, check=True, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
