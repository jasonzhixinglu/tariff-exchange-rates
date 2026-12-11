"""2018-20 local projections for the consolidated application (parallel over horizons h = 0..60).

Baseline outcome: the financially adjusted exchange rate (cs_adjust). U.S. tariff announcements only; foreign
announcements never enter as shocks.
  M1 (no retaliation interaction)
    avg:   ebar_{t+h} - ebar_{t-1} = a + lam_avg taubar_t + controls            (panel NEER; VIX, US-EA 10y, 4 own lags)
    rel:   e_{j,t+h} - e_{j,t-1}   = a_j + mu_t + lam_rel tau~_jt + own lags     (date fixed effects)
  M2 (binary retaliation interaction, R = the classification of the set)
    avg:   ... + (lam_avg + del_avg R_t) taubar_t + d_R R_t
    rel:   ... + (lam_rel + del_rel R_t) tau~_jt
The estimator and replicate machinery are ri_models (tariff_retint), unchanged.

Inference: delete-one-event jackknife; month-block jackknife and Driscoll-Kraay (lag h+4) as dependence-robust
checks for `base`. For every adjusted set a block bootstrap of the financial loadings (B = 200) is propagated
through the LP with the events fixed; its variance is added to the jackknife variance (cs_results).

Outputs (data/tariff_consolidated/intermediate/): rep_<set>_{event,month}.csv, dk_<set>.csv, boot_<set>.csv
Sets:
  base       adjusted outcome, corrected database, R = BoE original classification, calendar dating (baseline)
  unadj      as base, unadjusted exchange rate (appendix)
  author     author-matched database (its own R = the authors' markers)
  trade      trade weights
  news       new tariff information only (implementation-only dates carry no shock)
  r_targeted, r_window, r_narrative   alternative binary classifications (M2 only)
  a_pre, a_ex2020, a_lag0             alternative loadings of the financial adjustment
  fix        shocks dated at the first noon fixing after the announcement
  fix_unadj  as fix, unadjusted
  fix_ver    as fix, but announcements whose clock time is not verified (confidence 'low') keep the calendar date
Timing sets (fixing-aligned, adjusted; R as stated; see cs_timing):
  t_distinct  retaliated events kept only if the foreign announcement falls in a later fixing window
  t_same      retaliated events kept only if it does not
  t_genuine   retaliated events kept only if answered by new foreign measures
  t_noimpl    implementation-only dates dropped (both groups)
  t_future    control for U.S. tariff shocks announced during (t, t+h]
  t_no1908, t_noautos, t_nomar1    without August-September 2019; without 23 May 2018; without 1 March 2018
Checks: chk_base, chk_targeted reproduce the retaliation-intensity report (unadjusted, its sample)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import cs_adjust as ADJ  # noqa: E402
import cs_common as C  # noqa: E402
import ri_models as M  # noqa: E402
import ri_estimate as RE  # noqa: E402  (common_rows, future_tariffs)
from cs_common import F  # noqa: E402

B_DRAWS = 200
FULL = [("M1", "avg"), ("M1", "rel"), ("M2", "avg"), ("M2", "rel")]
M2ONLY = [("M2", "avg"), ("M2", "rel")]
ROB = ["author", "trade", "news", "r_targeted", "r_window", "r_narrative", "a_pre", "a_ex2020", "a_lag0"]
TIM = ["t_distinct", "t_same", "t_genuine", "t_noimpl", "t_future", "t_no1908", "t_noautos", "t_nomar1"]
SETS = ["base", "unadj"] + ROB + ["fix", "fix_unadj", "fix_ver"] + TIM + ["chk_base", "chk_targeted"]
_W = {}


def us_events_of(D, D0):
    """Jackknife clusters: U.S. shock days of D plus the foreign announcement days of the original panel."""
    ev0 = F.events(D0)                     # resolved announcement days only
    if D is D0:
        return ev0
    us0 = set(D0.dates[np.asarray(D0.us_event).astype(bool)])
    fo = [e for e in ev0 if e not in us0]
    return sorted(set(D.dates[np.asarray(D.us_event).astype(bool) & D.ok]) | set(fo))


def timing_drops(name):
    """First-fixing dates of announcements removed in a timing set."""
    ut = C.us_times().set_index("date")["first_fixing"]
    rt = C.ret_times()
    rt["fix"] = rt["date"].map(ut)
    later = rt["foreign_first_fixing"] > rt["fix"]
    new = (rt["kind"] == "new") & (rt["response_to_event"] == "yes")
    if name == "t_distinct":
        return list(rt.loc[~(later & new), "fix"])
    if name == "t_same":
        return list(rt.loc[later & new, "fix"])
    if name == "t_genuine":
        return list(rt.loc[~new, "fix"])
    if name == "t_noimpl":
        c = pd.read_csv(C.p_res("r_classification.csv"), parse_dates=["date"])
        return list(c.loc[c["implementation_only"], "date"].map(ut))
    if name == "t_no1908":
        return [f for d, f in ut.items() if pd.Timestamp("2019-08-01") <= d <= pd.Timestamp("2019-09-30")]
    return [ut[pd.Timestamp({"t_noautos": "2018-05-23", "t_nomar1": "2018-03-01"}[name])]]


def context(name):
    """name -> dict(ctx, D, variant of the adjustment or None, models, jackknives, diag, extra)."""
    if name in _W:
        return _W[name]
    o = dict(variant="base", models=FULL, jks=("event",), diag=False, extra=None)
    drop = []
    if name.startswith("chk_"):
        D0 = D = C.with_r(F.data(), {"chk_base": "boe", "chk_targeted": "targeted"}[name])
        o["variant"] = None
    elif name == "author":
        D0 = D = F.data("author")
    elif name == "trade":
        D0 = D = C.with_r(F.data(weights="trade"), "boe")
    elif name == "news":
        D0 = D = C.with_r(F.data("corrected_news"), "boe")
    elif name.startswith("r_"):
        D0 = D = C.with_r(F.data(), name[2:])
        o["models"] = M2ONLY
    else:
        D0 = D = C.with_r(F.data(), "boe")
        if name in ("base", "unadj"):
            o["jks"], o["diag"] = ("event", "month"), True
        if name.startswith("a_"):
            o["variant"] = name[2:]
        if "unadj" in name:
            o["variant"] = None
        if name.startswith(("fix", "t_")):
            D = C.align_fixing(D0, verified_only=name == "fix_ver")
            if name == "fix":
                o["jks"] = ("event", "month")
            if name == "t_future":
                o["extra"] = RE.future_tariffs(D)
            elif name.startswith("t_"):
                drop = timing_drops(name)
    Dy = ADJ.adjusted(D, o["variant"]) if o["variant"] else None
    rows = RE.common_rows(D, [ADJ.adjusted(D, "base")]) if not name.startswith("chk_") else None
    o.update(D=D, Dy=Dy, ctx=M.Ctx(D, rows=rows, events=us_events_of(D, D0), drop_dates=sorted(set(drop))))
    _W[name] = o
    return o


def task(args):
    name, h = args
    o = context(name)
    out, dk = {}, []
    for m, kind in o["models"]:
        for jk in o["jks"]:
            if o["diag"] and jk == "event":
                rep, dg = M.replicates(o["ctx"], m, (kind,), [h], o["Dy"], jk, diag=True)
                dk.append(dg)
            else:
                rep = M.replicates(o["ctx"], m, (kind,), [h], o["Dy"], jk, o["extra"])
            out.setdefault(jk, []).append(rep)
    return name, h, {k: pd.concat(v, axis=1) for k, v in out.items()}, (pd.concat(dk) if dk else None)


def task_boot(b):
    """One draw of the loadings, propagated through every adjusted set."""
    P, out = {}, {}
    for name in _BOOTSETS:
        o = context(name)
        v = o["variant"]
        if v not in P:
            P[v] = ADJ.phi(v, boot=b)
        Dy = ADJ.AD.outcome_data(o["D"], o["D"].L - P[v])
        vals = {}
        for m, kind in o["models"]:
            for h in C.HS:
                f, k = M.fit(o["ctx"], m, kind, h, o["ctx"].rows, Dy, o["extra"])
                for i, n in enumerate(f["names"][:k]):
                    vals["%s_%s|%d|%s" % (m, kind, h, n)] = f["b"][i]
        out[name] = pd.Series(vals, name="b%d" % b)
    return out


_BOOTSETS = []


def _init(sets):
    global _BOOTSETS
    _BOOTSETS = sets


def main(argv):
    sets = [a for a in argv if a in SETS] or SETS
    adj = [s for s in sets if "unadj" not in s and not s.startswith("chk_")]
    with mp.Pool(min(30, os.cpu_count() or 4), initializer=_init, initargs=(adj,)) as pool:
        for name in sets:
            t0 = time.time()
            res = pool.map(task, [(name, h) for h in C.HS], chunksize=1)
            for jk in res[0][2]:
                pd.concat([r[2][jk] for r in res], axis=1).to_csv(C.p_int("rep_%s_%s.csv" % (name, jk)))
            if res[0][3] is not None:
                pd.concat([r[3] for r in res]).to_csv(C.p_int("dk_%s.csv" % name), index=False)
            print("set", name, "done in %.0fs" % (time.time() - t0), flush=True)
        if adj:
            t0 = time.time()
            bs = pool.map(task_boot, range(B_DRAWS), chunksize=1)
            for name in adj:
                pd.DataFrame([b[name] for b in bs]).to_csv(C.p_int("boot_%s.csv" % name))
            print("loading bootstrap done in %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
