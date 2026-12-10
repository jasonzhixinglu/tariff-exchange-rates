"""Estimation driver (parallel over horizons): replicate tables for h = 0..60.

Outputs (data/tariff_retint/intermediate/):
  rep_<set>_event.csv   full-sample row 'none' + delete-one-event replicates; columns '<model>_<kind>|h|coef'
  rep_<set>_month.csv   month-block jackknife replicates (main set only)
  dk_<set>.csv          Driscoll-Kraay s.e., n, RSS by (model, kind, h)
  cv_models.csv         leave-one-event-out prediction error of the joint models M1-M4
  boot_adj.csv          loading bootstrap of the financially adjusted M3 (full-sample fits only)
Sets: main (original outcome), adj (financially adjusted), fin (financial component), and robustness sets.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp  # noqa: E402
import sys
import time

import numpy as np
import pandas as pd

import ri_common as R
import ri_models as M
from ri_common import F, LP, B, PD

FC_DIR = os.path.join(R.ROOT, "code", "tariff_fincontrols")
B_DRAWS = 200

MAIN = [("M1", "avg"), ("M1", "rel"), ("M1", "joint"), ("M2", "avg"), ("M2", "rel"), ("M2", "joint"),
        ("M3", "avg"), ("M3", "rel"), ("M3", "joint"), ("M3c", "avg"), ("M3c", "joint"),
        ("M3m", "avg"), ("M3m", "rel"), ("M3m", "joint"), ("M4", "joint")]
N1_SENS = [7, 4, 30]          # theory N-1 sensitivity for M4 (data panel unchanged: 14 currencies)
FINSET = [("M1", "avg"), ("M1", "rel"), ("M3", "avg"), ("M3", "rel"), ("M3", "joint")]
ROB = [("M3", "avg"), ("M3", "rel"), ("M1", "avg"), ("M1", "rel")]

_W = {}


# ----------------------------------------------------------------------------- data contexts
def fin_outcomes(D):
    if "_finobj" not in _W:
        sys.path.insert(0, FC_DIR)
        import adjust as AD
        import fin_data as FD
        finraw = FD.load()
        cov = FD.covered_set(finraw)
        ev = F.events(D)
        Bt, _ = AD.fit_loadings(finraw, cov, AD.train_days(finraw, ev))
        Phi = AD.phi_matrix(finraw, cov, Bt, F.fx().index)
        _W["_finobj"] = (AD, FD, finraw, cov, ev, Phi)
    AD, FD, finraw, cov, ev, Phi = _W["_finobj"]
    return AD.outcome_data(D, D.L - Phi), AD.outcome_data(D, Phi)


def common_rows(D, Dys):
    r = D.ok.copy()
    for Dy in Dys:
        for h in (0, 60):
            r &= ~np.isnan(Dy.y(h)).any(axis=1)
    return r


def future_tariffs(D):
    """Cumulative later U.S. tariff shocks over (t, t+h]: arrays per h for avg (T x 1) and rel (T x J)."""
    tb = np.nan_to_num(D.avg(D.tau))
    tt = np.nan_to_num(D.dev(D.tau))
    cb = np.r_[0, np.cumsum(tb)]
    ct = np.vstack([np.zeros((1, tt.shape[1])), np.cumsum(tt, axis=0)])
    T = len(tb)

    def get(kind, h):
        idx = np.arange(T)
        hi = np.minimum(idx + h, T - 1) + 1
        fb = (cb[hi] - cb[idx + 1])[:, None]
        ft = ct[hi] - ct[idx + 1]
        if kind == "avg":
            return [("fut_avg", fb)]
        if kind == "rel":
            return [("fut_rel", ft)]
        return [("fut_avg", fb), ("fut_rel", ft)]
    return get


def context(name):
    """name -> (Ctx, Dy or None, extra or None, model list, jackknife kinds)."""
    if name in _W:
        return _W[name]
    D = F.data()
    if name in ("main", "adj", "fin", "main_c"):
        Dadj, Dfin = fin_outcomes(D)
        rows = common_rows(D, [Dadj, Dfin])
        if name == "main":
            out = (M.Ctx(D), None, None, MAIN, ("event", "month"))
        elif name == "main_c":   # original outcome on the financial common sample (for the decomposition)
            out = (M.Ctx(D, rows=rows), None, None, FINSET, ("event",))
        else:
            out = (M.Ctx(D, rows=rows), Dadj if name == "adj" else Dfin, None, FINSET, ("event",))
    elif name == "bin":
        out = (M.Ctx(D), None, None, [("M2g", "avg"), ("M2g", "rel"), ("M3b", "avg"), ("M3b", "rel"), ("M2g", "joint"),
                                      ("M3b", "joint")], ("event", "month"))
    elif name in ("narr_early", "narr_weak", "panel", "value"):
        kind = "gamma_value" if name == "value" else "gamma"
        out = (M.Ctx(D, conv=name, gamma_kind=kind), None, None, ROB[:2], ("event",))
    elif name == "mx":
        Dm = LP.Data(PD.build(dict(B.CONFIGS["corrected"], mx_tr=True)), F.fx(), samples=("2018-2020",))
        out = (M.Ctx(Dm, conv="mx"), None, None, ROB[:2], ("event",))
    elif name == "news":
        out = (M.Ctx(F.data("corrected_news"), conv="news"), None, None, ROB[:2], ("event",))
    elif name == "noforeign":
        us = set(D.dates[D.us_event.astype(bool)])
        fo = [e for e in F.events(D) if e not in us]
        out = (M.Ctx(D, drop_dates=fo), None, None, ROB, ("event",))
    elif name in ("nolarge", "single", "escal"):
        ev = pd.read_csv(R.p_int("gamma_narr.csv"), parse_dates=["date"])
        if name == "nolarge":
            drop = ev.loc[(ev["gamma"] > 3) | ev["small_denominator"], "date"]
        elif name == "single":
            drop = ev.loc[~ev["single_target"], "date"]
        else:
            drop = ev.loc[ev["direction"] != "escalation", "date"]
        out = (M.Ctx(D, drop_dates=list(drop)), None, None, ROB, ("event",))
    elif name == "trade":
        out = (M.Ctx(F.data(weights="trade")), None, None, ROB, ("event",))
    elif name == "major7":
        D7 = LP.Data(F.panel("corrected"), F.fx(), samples=("2018-2020",), weights="equal", ccy=R.MAJOR7)
        out = (M.Ctx(D7), None, None, ROB, ("event",))
    elif name == "future":
        c = M.Ctx(D)
        out = (c, None, future_tariffs(D), ROB, ("event",))
    else:
        raise ValueError(name)
    _W[name] = out
    return out


# ----------------------------------------------------------------------------- tasks
def task_rep(args):
    name, h = args
    c, Dy, extra, models, jks = context(name)
    out = {}
    dk = []
    specs = [(m, k, None) for m, k in models]
    if name == "main":
        specs += [("M4", "joint", n) for n in N1_SENS]
    for m, kind, n1 in specs:
        tag = m if n1 is None else "M4n%d" % n1
        for jk in jks:
            rep, dg = M.replicates(c, m, (kind,), [h], Dy, jk, extra, n1, diag=True)
            rep.columns = [col.replace(m + "_", tag + "_", 1) for col in rep.columns]
            out.setdefault(jk, []).append(rep)
            if jk == "event":
                dg["model"] = tag
                dk.append(dg)
    return name, h, {k: pd.concat(v, axis=1) for k, v in out.items()}, pd.concat(dk)


CV_MODELS = (("M1", None), ("M2", None), ("M2g", None), ("M3", None), ("M3b", None), ("M3c", None), ("M3m", None),
             ("M4", None), ("M4", 7), ("M4", 30))


def task_cv(args):
    h, models = args if isinstance(args, tuple) else (args, CV_MODELS)
    c = context("main")[0]
    rows = []
    for m, n1 in models:
        tag = m if n1 is None else "M4n%d" % n1
        rows.append(dict(model=tag, h=h, cv=M.cv_error(c, m, "joint", h, None, n1)))
    return rows


def task_boot(b):
    D = F.data()
    Dadj, Dfin = fin_outcomes(D)
    AD, FD, finraw, cov, ev, Phi0 = _W["_finobj"]
    rng = np.random.default_rng(20180301 + b)
    days = AD.train_days(finraw, ev)
    take = AD.block_bootstrap_days(days, rng)
    Bb = AD.fit_loadings_idx(finraw, cov, take)
    Phi = AD.phi_matrix(finraw, cov, Bb, F.fx().index)
    Dy = AD.outcome_data(D, D.L - Phi)
    c = context("adj")[0]
    vals = {}
    for m, kind in (("M3", "avg"), ("M3", "rel"), ("M1", "avg"), ("M1", "rel")):
        for h in R.HS:
            f, k = M.fit(c, m, kind, h, c.rows, Dy)
            for i, n in enumerate(f["names"][:k]):
                vals["%s_%s|%d|%s" % (m, kind, h, n)] = f["b"][i]
    return pd.Series(vals, name="b%d" % b)


def run(sets, pool):
    for name in sets:
        t0 = time.time()
        res = pool.map(task_rep, [(name, h) for h in R.HS], chunksize=1)
        jks = res[0][2].keys()
        for jk in jks:
            rep = pd.concat([r[2][jk] for r in res], axis=1)
            rep.to_csv(R.p_int("rep_%s_%s.csv" % (name, jk)))
        pd.concat([r[3] for r in res]).to_csv(R.p_int("dk_%s.csv" % name), index=False)
        print("set", name, "done in %.0fs" % (time.time() - t0), flush=True)


ALL_SETS = ["bin", "main", "main_c", "adj", "fin", "narr_early", "narr_weak", "panel", "value", "mx", "news",
            "noforeign", "nolarge", "single", "escal", "trade", "major7", "future"]


def main(argv):
    sets = [a for a in argv if not a.startswith("--")] or ALL_SETS
    with mp.Pool(min(30, os.cpu_count() or 4)) as pool:
        run([s for s in sets if s in ALL_SETS], pool)
        if "--cv" in argv or "--cvextra" in argv or not argv:
            t0 = time.time()
            extra = "--cvextra" in argv   # only the models added after the first run
            ms = (("M2g", None), ("M3b", None)) if extra else CV_MODELS
            cv = pd.DataFrame([r for x in pool.map(task_cv, [(h, ms) for h in R.HS], chunksize=1) for r in x])
            if extra:
                cv = pd.concat([pd.read_csv(R.p_int("cv_models.csv")), cv]).drop_duplicates(["model", "h"], keep="last")
            cv.to_csv(R.p_int("cv_models.csv"), index=False)
            print("cv done in %.0fs" % (time.time() - t0), flush=True)
        if "--boot" in argv or not argv:
            t0 = time.time()
            bs = pool.map(task_boot, range(B_DRAWS), chunksize=2)
            pd.DataFrame(bs).to_csv(R.p_int("boot_adj.csv"))
            print("boot done in %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
