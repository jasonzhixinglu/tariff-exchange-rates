"""Shared paths and constants for the retaliation-intensity follow-up (2018-20 only).

Reuses, without modifying: code/tariff_followup/fu_common.py (tariff panel, jackknife helpers),
code/tariff_panel/lp_panel.py (LP estimator), code/tariff_fincontrols/{adjust,fin_data,lp_fc}.py
(financial loadings and smooth-LP machinery). Outputs go to data/tariff_retint/.
Module names here carry the prefix 'ri_' (or are unique) to avoid clashes with the other code folders.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_fincontrols"))
import fc_common as FC  # noqa: E402  (puts tariff_followup, tariff_panel, tariff_shocks on the path)
from fc_common import F, LP, A  # noqa: E402,F401
import build_shocks as B  # noqa: E402
import panel_data as PD  # noqa: E402

DATA = os.path.join(ROOT, "data", "tariff_retint")
INTER = os.path.join(DATA, "intermediate")
RESULTS = os.path.join(DATA, "results")
FIGURES = os.path.join(DATA, "figures")
for _d in (INTER, RESULTS, FIGURES):
    os.makedirs(_d, exist_ok=True)

N1 = 14
HS = list(range(0, 61))                       # every business day 0..60 (internal)
SHOW = list(range(0, 11)) + [15, 20, 30, 40, 60]
RANGES = {"impact": [0], "1-5": list(range(1, 6)), "6-10": list(range(6, 11)), "11-20": list(range(11, 21)),
          "21-40": list(range(21, 41)), "41-60": list(range(41, 61))}
TAU10 = 10.0
MAJOR7 = ["CNY", "EUR", "CAD", "JPY", "GBP", "CHF", "AUD"]


def p_res(name):
    return os.path.join(RESULTS, name)


def p_int(name):
    return os.path.join(INTER, name)


def theory_delta(lam_avg, lam_rel, n1=N1):
    """Symmetric proportional retaliation (s_j = gamma tau_j): delta = kappa of the linear-retaliation model
    (fu_common.theory_kappa, verified against the paper's eqs. retal-bilateral / retal-neer)."""
    return (-n1 * lam_rel + (lam_rel - lam_avg) / n1, (lam_rel - lam_avg) / n1)


def single_partner(la, lr, tau=TAU10, w=None, n1=N1):
    """USD responses to a tariff tau on one partner k with weight w (equal: 1/n1):
    target = la w tau + lr (1-w) tau, bystander = (la - lr) w tau, effective = la w tau."""
    w = 1.0 / n1 if w is None else w
    return la * w * tau + lr * (1 - w) * tau, (la - lr) * w * tau, la * w * tau
