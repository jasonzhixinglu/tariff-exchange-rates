"""Shared paths, constants and helpers for the financial-controls follow-up (2018-20 only).

Reuses, without modifying them:
  code/tariff_followup/fu_common.py  (tariff panel, LP specifications, event jackknife helpers)
  code/tariff_panel/lp_panel.py      (the panel local-projection estimator)
All outputs go to data/tariff_fincontrols/.
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_followup"))
import fu_common as F  # noqa: E402  (also puts code/tariff_panel and code/tariff_shocks on sys.path)
import lp_panel as LP  # noqa: E402
import analysis as A  # noqa: E402

DATA = os.path.join(ROOT, "data", "tariff_fincontrols")
RAW = os.path.join(DATA, "raw")
INTER = os.path.join(DATA, "intermediate")
RESULTS = os.path.join(DATA, "results")
FIGURES = os.path.join(DATA, "figures")
for _d in (RAW, INTER, RESULTS, FIGURES):
    os.makedirs(_d, exist_ok=True)

CCY = ["CNY", "EUR", "CAD", "MXN", "JPY", "KRW", "TWD", "INR", "GBP", "CHF", "BRL", "AUD", "THB", "MYR"]
N1 = 14
HS = list(range(0, 11))
LATE = list(range(5, 11))
TAU10 = 10.0
SAMPLE = ("2018-01-01", "2020-12-31")


def p_res(name):
    return os.path.join(RESULTS, name)


def p_int(name):
    return os.path.join(INTER, name)


def save(df, name, index=False):
    df.to_csv(p_res(name), index=index)
    return df


def jk_stat(rep, fn, alt="two", extra_var=None):
    """Jackknife statistic; extra_var adds a variance component (e.g. from the bootstrap of
    estimated financial loadings). Returns dict(est, se, G, t, p, lo90, hi90, lo95, hi95)."""
    est, se, G, v = F.jk(rep, fn)
    if extra_var is not None:
        se = float(np.sqrt(se ** 2 + extra_var))
    t, p = F.tstats(est, se, G, alt)
    lo90, hi90 = F.ci(est, se, G, 0.90)
    lo95, hi95 = F.ci(est, se, G, 0.95)
    return dict(est=est, se=se, G=G, t=t, p=p, lo90=lo90, hi90=hi90, lo95=lo95, hi95=hi95)
