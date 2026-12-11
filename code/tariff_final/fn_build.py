"""python fn_build.py: bloc estimation, application to 2025, robustness, figures, results PDF and the paper's Section 4.2 tables
(needs the output of code/tariff_consolidated/cs_build.py). The paper figures are drawn by code/figures/fig5_tariff_episodes.py."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for s in ("fn_bloc.py", "fn_calib.py", "fn_robust.py", "fn_figures.py", "fn_report.py", "fn_paper.py"):
    subprocess.run([sys.executable, s], cwd=HERE, check=True, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
