"""Shared paths, retaliation classifications and data contexts for the consolidated empirical application.

Reuses, without modifying them: code/tariff_retint (ri_common, ri_models: the LP estimator, the jackknife
replicate machinery and the financially adjusted outcome via ri_estimate.fin_outcomes), and through them
code/tariff_followup, code/tariff_panel, code/tariff_fincontrols and code/tariff_shocks.
All outputs go to data/tariff_consolidated/. Module names carry the prefix 'cs_' (several code folders
put each other on sys.path, and generic names have collided before).

Conventions (unchanged from the previous reports):
  e = 100 log(foreign currency per USD): an increase is a USD appreciation.
  14 partner currencies (H.10 noon fixings), equally weighted unless stated.
  tau_j: change in the average U.S. tariff on goods from j (pp); taubar = sum_j w_j tau_j; tau~ = tau - taubar.
  2018-20 and 2025 are never pooled.
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_retint"))
import ri_common as R  # noqa: E402  (puts tariff_fincontrols, tariff_followup, tariff_panel, tariff_shocks on the path)
from ri_common import F, LP, A, B, PD  # noqa: E402,F401

DATA = os.path.join(ROOT, "data", "tariff_consolidated")
INPUTS = os.path.join(DATA, "inputs")
INTER = os.path.join(DATA, "intermediate")
RESULTS = os.path.join(DATA, "results")
FIGURES = os.path.join(DATA, "figures")
for _d in (INPUTS, INTER, RESULTS, FIGURES):
    os.makedirs(_d, exist_ok=True)

SHOCKS = os.path.join(ROOT, "data", "tariff_shocks")
FOLLOWUP = os.path.join(ROOT, "data", "tariff_followup")
FINCTRL = os.path.join(ROOT, "data", "tariff_fincontrols")
RETINT = os.path.join(ROOT, "data", "tariff_retint")

N1 = 14
HS = list(range(0, 61))                                   # estimated at every business day
SHOW = list(range(0, 11)) + [15, 20, 30, 40, 60]          # displayed
RANGES = {"impact": [0], "1-5": list(range(1, 6)), "6-10": list(range(6, 11)), "11-20": list(range(11, 21)),
          "21-40": list(range(21, 41)), "41-60": list(range(41, 61))}
MAJORS = ["EUR", "JPY", "CHF", "GBP"]
EMCOM = ["CAD", "MXN", "KRW", "TWD", "INR", "BRL", "AUD", "THB", "MYR"]
TAU10 = 10.0

# retaliation classifications (Section 2 of the report)
RCLASS = {
    "boe": "BoE original: the authors' filled Figure 2 marker; 7-day window rule where the event is not charted",
    "targeted": "targeted, direction-matched 7-day rule (corrected database; used in the previous reports)",
    "window": "any Table A.1 action by China, the EU or Canada within 0-7 calendar days",
    "narrative": "documentary narrative link to a foreign response",
    "gamma": "1[matched retaliation intensity > 0] (narr convention of the retaliation-intensity report)",
}


def p_res(name):
    return os.path.join(RESULTS, name)


def p_int(name):
    return os.path.join(INTER, name)


def p_fig(name):
    return os.path.join(FIGURES, name)


# ----------------------------------------------------------------------------- retaliation indicators
def us_events(db="corrected", sample="2018-2020"):
    e = pd.read_csv(os.path.join(SHOCKS, db, "event_tariff_shocks.csv"), parse_dates=["event_date"])
    u = e[(e["side"] == "US") & (e["sample"] == sample) & e["in_sample"]].copy()
    mk = u["author_marker_filled"]
    u["R_boe"] = np.where(mk.notna(), mk.map(lambda x: float(str(x).lower() == "true")), u["retaliation_window"])
    u["R_boe_source"] = np.where(mk.notna(), "author Figure 2 marker", "7-day window rule (not charted)")
    return u


def r_by_day(kind, dates):
    """Daily 0/1 series on U.S. event days (max over the day's legs), 0 elsewhere."""
    if kind == "gamma":
        g = pd.read_csv(os.path.join(RETINT, "intermediate", "gamma_narr.csv"), parse_dates=["date"])
        s = (g.set_index("date")["gamma"] > 0).astype(float)
    else:
        u = us_events()
        col = {"boe": "R_boe", "targeted": "retaliation_targeted", "window": "retaliation_window",
               "narrative": "retaliation_narrative"}[kind]
        s = u.groupby("event_date")[col].max().astype(float)
    return s.reindex(pd.DatetimeIndex(dates)).fillna(0.0).values


def us_times():
    return pd.read_csv(os.path.join(INPUTS, "cs_us_times_2018.csv"), parse_dates=["date", "first_fixing"])


def ret_times():
    return pd.read_csv(os.path.join(INPUTS, "cs_retaliation_times_2018.csv"),
                       parse_dates=["date", "foreign_date", "foreign_first_fixing"])


def align_fixing(D, verified_only=False):
    """Copy of a 2018-20 panel whose U.S. tariff shocks sit on the first H.10 noon fixing after the news, so that
    e_{t+h} - e_{t-1} starts at the last fixing before it. Announcements sharing a first fixing are added up
    (22-23 March 2018); R is the maximum. Unresolved shocks stay missing."""
    import copy
    D2 = copy.copy(D)
    ut = us_times()
    if verified_only:
        ut.loc[ut["confidence"] == "low", "first_fixing"] = ut["date"]
    m = ut.set_index("date")["first_fixing"]
    idx = pd.Index(D.dates)
    tau, Rn, us = np.zeros_like(D.tau), np.zeros(len(idx)), np.zeros(len(idx), bool)
    days = idx[np.asarray(D.us_event).astype(bool)]
    miss = [d for d in days if d not in m.index]
    if miss:
        raise RuntimeError("no announcement time for %s" % miss)
    for d in days:
        i, j = idx.get_loc(d), idx.get_loc(m[d])
        tau[j] += D.tau[i]
        Rn[j] = max(Rn[j], D.R[i])
        us[j] = True
    D2.tau, D2.R, D2.us_event = tau, Rn, us
    D2.ok = ~np.isnan(tau).any(axis=1)
    return D2


def with_r(D, kind):
    """Copy of a panel Data object whose retaliation indicator R is replaced by the classification `kind`."""
    D.R = r_by_day(kind, D.dates)
    D.r_kind = kind
    return D
