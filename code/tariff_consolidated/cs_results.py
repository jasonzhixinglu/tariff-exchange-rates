"""Summary statistics for the 2018-20 application from the replicate tables of cs_estimate.

Every statistic that combines coefficients (lam + del, horizon-range averages, differences, implied responses)
is computed on each jackknife replicate, so its s.e. uses the joint distribution across coefficients and
horizons. Baseline inference: delete-one-event jackknife, t(G-1). For adjusted outcomes the variance of the same
statistic over the block-bootstrap draws of the financial loadings is added. Dependence-robust checks:
month-block jackknife (all announcements of a calendar month deleted together) and Driscoll-Kraay.

Outputs (data/tariff_consolidated/results/):
  paths.csv        M1 and M2 response paths (h = 0..60 and ranges), baseline (adjusted) outcome
  tests.csv        principal hypothesis tests (one- and two-sided as stated)
  implied.csv      implied USD responses vs a 10pp-tariffed partner, a bystander and in effective terms
  robustness.csv   key statistics across the limited robustness sets
  inference.csv    event vs month-block jackknife vs Driscoll-Kraay s.e. for the key statistics
  influence.csv    most influential events for the key statistics
  finadj.csv       unadjusted vs financially adjusted paths (common sample) and their differences
  checks.csv       consistency checks against the previous reports
"""
import os

import numpy as np
import pandas as pd

from scipy import stats

import cs_common as C

KEYS = [("h%d" % h, [h]) for h in C.HS] + list(C.RANGES.items())


class Rep:
    """Replicate table (row 'none' + jackknife replicates) and, if available, the loading-bootstrap table."""

    def __init__(self, rep, boot=None):
        self.rep, self.boot = rep, boot


def load(name, jk="event"):
    k = (name, jk)
    if k not in _CACHE:
        b = C.p_int("boot_%s.csv" % name)
        _CACHE[k] = Rep(pd.read_csv(C.p_int("rep_%s_%s.csv" % (name, jk)), index_col=0),
                        pd.read_csv(b, index_col=0) if os.path.exists(b) else None)
    return _CACHE[k]


_CACHE = {}


def col(m, kind, h, c):
    return "%s_%s|%d|%s" % (m, kind, h, c)


def avg_fn(m, kind, coef, hs, plus=None):
    """mean over hs of coef (+ plus); evaluated on all replicate rows at once (rep: DataFrame)."""
    def f(r):
        v = sum(r[col(m, kind, h, coef)] + (r[col(m, kind, h, plus)] if plus else 0.0) for h in hs) / len(hs)
        return np.asarray(v, dtype=float)
    return f


def jk_vec(v, alt="two", extra_var=0.0):
    """v: statistic on [full sample, replicate 1..G]; extra_var: variance from the estimated loadings."""
    v = np.asarray(v, dtype=float)
    est, r = float(v[0]), v[1:]
    G = len(r)
    se = float(np.sqrt((G - 1) / G * ((r - r.mean()) ** 2).sum() + extra_var))
    t, p = C.F.tstats(est, se, G, alt)
    q = stats.t.ppf(0.95, G - 1)
    return dict(est=est, se=se, t=t, p=p, lo90=est - q * se, hi90=est + q * se, G=G)


def jkv(R, fn, alt="two"):
    assert R.rep.index[0] == "none"
    xv = float(np.var(np.asarray(fn(R.boot)), ddof=1)) if R.boot is not None else 0.0
    return jk_vec(fn(R.rep), alt, xv)


def jk_wald(R, fns):
    M = np.column_stack([fn(R.rep) for fn in fns])
    full, R_ = M[0], M[1:]
    G, q = R_.shape
    dv = R_ - R_.mean(axis=0)
    V = (G - 1) / G * dv.T @ dv
    if R.boot is not None:
        V = V + np.atleast_2d(np.cov(np.column_stack([fn(R.boot) for fn in fns]), rowvar=False))
    Fst = float(full @ np.linalg.pinv(V) @ full) / q
    return Fst, float(1 - stats.f.cdf(Fst, q, G - 1)), G


def stat_fns(hs):
    """Named statistics for a horizon set (separate regressions)."""
    return {
        "M1 lam_avg": avg_fn("M1", "avg", "lam_avg", hs),
        "M1 lam_rel": avg_fn("M1", "rel", "lam_rel", hs),
        "M1 lam_avg - lam_rel": lambda r: avg_fn("M1", "avg", "lam_avg", hs)(r) - avg_fn("M1", "rel", "lam_rel", hs)(r),
        "M2 lam_avg(0)": avg_fn("M2", "avg", "lam_avg", hs),
        "M2 lam_avg(1)": avg_fn("M2", "avg", "lam_avg", hs, "del_avg"),
        "M2 del_avg": avg_fn("M2", "avg", "del_avg", hs),
        "M2 d_R": avg_fn("M2", "avg", "d_R", hs),
        "M2 lam_rel(0)": avg_fn("M2", "rel", "lam_rel", hs),
        "M2 lam_rel(1)": avg_fn("M2", "rel", "lam_rel", hs, "del_rel"),
        "M2 del_rel": avg_fn("M2", "rel", "del_rel", hs),
        "M2 lam_avg(0) - lam_rel(0)": lambda r: avg_fn("M2", "avg", "lam_avg", hs)(r) - avg_fn("M2", "rel", "lam_rel", hs)(r),
    }



def summarize(rep, keys=KEYS, stats=None, alt="two"):
    out = []
    for lab, hs in keys:
        for name, fn in stat_fns(hs).items():
            if stats and name not in stats:
                continue
            try:
                fn(rep.rep.iloc[:1])
            except KeyError:          # statistic not estimated in this set
                continue
            out.append(dict(horizon=lab, stat=name, **jkv(rep, fn, alt)))
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------- main blocks
def paths():
    rep = load("base")
    p = summarize(rep)
    repm = load("base", "month")
    pm = summarize(repm).rename(columns={"se": "se_month", "p": "p_month", "lo90": "lo90_month", "hi90": "hi90_month", "G": "G_month"})
    p = p.merge(pm[["horizon", "stat", "se_month", "p_month", "lo90_month", "hi90_month", "G_month"]], on=["horizon", "stat"])
    p.to_csv(C.p_res("paths.csv"), index=False)
    return p


TESTS = [("M1 lam_avg", "greater"), ("M1 lam_rel", "greater"), ("M1 lam_avg - lam_rel", "two"),
         ("M2 lam_avg(0)", "greater"), ("M2 del_avg", "less"), ("M2 lam_avg(1)", "two"),
         ("M2 lam_rel(0)", "greater"), ("M2 lam_rel(1)", "greater"), ("M2 del_rel", "two"),
         ("M2 lam_avg(0) - lam_rel(0)", "two")]


def tests():
    out = []
    keys = [("h%d" % h, [h]) for h in C.SHOW] + list(C.RANGES.items())
    for jk in ("event", "month"):
        rep = load("base", jk)
        for lab, hs in keys:
            fns = stat_fns(hs)
            for name, alt in TESTS:
                s = jkv(rep, fns[name], alt)
                out.append(dict(jk=jk, horizon=lab, stat=name, alt=alt, **s))
    t = pd.DataFrame(out)
    # joint Wald: del_avg = 0 at all six ranges (event jackknife; covariance across horizons from the replicates)
    rows = []
    for jk in ("event", "month"):
        rep = load("base", jk)
        for name, coef, kind in (("del_avg all ranges", "del_avg", "avg"), ("del_rel all ranges", "del_rel", "rel"),
                                 ("lam_avg = lam_rel all ranges (M1)", None, None),
                                 ("lam_avg = lam_rel ranges up to 20 (M1)", None, "short")):
            rg = list(C.RANGES.values())[:4] if kind == "short" else list(C.RANGES.values())
            if coef:
                fns = [avg_fn("M2", kind, coef, hs) for hs in rg]
            else:
                fns = [stat_fns(hs)["M1 lam_avg - lam_rel"] for hs in rg]
            Fst, p, G = jk_wald(rep, fns)
            rows.append(dict(jk=jk, horizon="ranges", stat=name, alt="wald", est=Fst, p=p, G=G))
    t = pd.concat([t, pd.DataFrame(rows)], ignore_index=True)
    t.to_csv(C.p_res("tests.csv"), index=False)
    return t


def implied():
    rep = load("base")
    w, tau = 1.0 / C.N1, C.TAU10
    out = []
    for lab, hs in list(C.RANGES.items()) + [("h%d" % h, [h]) for h in C.SHOW]:
        f = stat_fns(hs)
        for spec, la, lr in (("M1", f["M1 lam_avg"], f["M1 lam_rel"]), ("M2 R=0", f["M2 lam_avg(0)"], f["M2 lam_rel(0)"]),
                             ("M2 R=1", f["M2 lam_avg(1)"], f["M2 lam_rel(1)"])):
            for resp, fn in (("target", lambda r, la=la, lr=lr: la(r) * w * tau + lr(r) * (1 - w) * tau),
                             ("bystander", lambda r, la=la, lr=lr: (la(r) - lr(r)) * w * tau),
                             ("effective", lambda r, la=la: la(r) * w * tau)):
                out.append(dict(horizon=lab, spec=spec, response=resp, **jkv(rep, fn)))
    o = pd.DataFrame(out)
    o.to_csv(C.p_res("implied.csv"), index=False)
    return o


KEYSTATS = [("M1 lam_avg", "impact"), ("M1 lam_avg", "1-5"), ("M1 lam_avg", "11-20"), ("M1 lam_avg", "41-60"),
            ("M1 lam_rel", "impact"), ("M1 lam_rel", "11-20"), ("M1 lam_rel", "41-60"),
            ("M2 lam_avg(0)", "impact"), ("M2 lam_avg(0)", "1-5"), ("M2 lam_avg(0)", "11-20"), ("M2 del_avg", "impact"), ("M2 del_avg", "1-5"), ("M2 del_avg", "11-20"),
            ("M2 lam_avg(1)", "impact"), ("M2 lam_avg(1)", "11-20"),
            ("M2 lam_rel(0)", "11-20"), ("M2 lam_rel(1)", "11-20"), ("M2 del_rel", "11-20"), ("M2 del_rel", "41-60")]
ALT = {"M1 lam_avg": "greater", "M1 lam_rel": "greater", "M2 lam_avg(0)": "greater", "M2 del_avg": "less",
       "M2 lam_avg(1)": "two", "M2 lam_rel(0)": "greater", "M2 lam_rel(1)": "greater", "M2 del_rel": "two"}
ROBSETS = [("base", "baseline (adjusted outcome, corrected database, BoE R, equal weights)"),
           ("author", "author-matched database (its own R = authors' markers)"),
           ("trade", "trade weights"),
           ("news", "new tariff information only (implementation dates carry no shock)"),
           ("r_targeted", "R: targeted 7-day rule"), ("r_window", "R: any-responder 7-day rule"),
           ("r_narrative", "R: narrative link"),
           ("a_pre", "loadings trained 2014-17"), ("a_ex2020", "loadings without Feb-Jun 2020"),
           ("a_lag0", "contemporaneous factors only"), ("fix", "shocks dated at the first fixing after the news"),
           ("fix_ver", "as before, only for announcements with a verified time")]


def robustness():
    out = []
    for name, lab in ROBSETS:
        rep = load(name)
        for stat, rg in KEYSTATS:
            hs = C.RANGES[rg]
            fns = stat_fns(hs)
            try:
                s = jkv(rep, fns[stat], ALT[stat])
            except KeyError:
                continue
            out.append(dict(set=name, set_label=lab, stat=stat, horizon=rg, **s))
    o = pd.DataFrame(out)
    o.to_csv(C.p_res("robustness.csv"), index=False)
    return o


def inference():
    """Event vs month-block jackknife vs Driscoll-Kraay (single horizons) for the key statistics."""
    rep, repm = load("base"), load("base", "month")
    dk = pd.read_csv(C.p_int("dk_base.csv"))
    out = []
    for stat, rg in KEYSTATS:
        hs = C.RANGES[rg]
        fn = stat_fns(hs)[stat]
        e, m = jkv(rep, fn), jkv(repm, fn)
        row = dict(stat=stat, horizon=rg, est=e["est"], se_event=e["se"], p_event=e["p"], se_month=m["se"], p_month=m["p"],
                   G_month=m["G"], se_dk=np.nan)
        if len(hs) == 1 and stat.split()[1] in ("lam_avg", "lam_rel", "del_avg", "del_rel", "lam_avg(0)", "lam_rel(0)"):
            mdl, coef = stat.split()[0], stat.split()[1].replace("(0)", "")
            kind = "rel" if "rel" in coef else "avg"
            z = dk[(dk["model"] == mdl) & (dk["kind"] == kind) & (dk["h"] == hs[0])]
            if len(z) and "se_dk_" + coef in z:
                row["se_dk"] = float(z["se_dk_" + coef].iloc[0])
        out.append(row)
    o = pd.DataFrame(out)
    o.to_csv(C.p_res("inference.csv"), index=False)
    return o


def influence():
    rep = load("base")
    out = []
    for stat, rg in KEYSTATS:
        fn = stat_fns(C.RANGES[rg])[stat]
        v = pd.Series(fn(rep.rep), index=rep.rep.index)
        full, vals = v["none"], v.drop("none")
        infl = (full - vals).sort_values(key=np.abs, ascending=False)
        for k, (ev, d) in enumerate(infl.head(3).items()):
            out.append(dict(stat=stat, horizon=rg, full=full, rank=k + 1, event=ev, influence=d, without=vals[ev]))
    o = pd.DataFrame(out)
    o.to_csv(C.p_res("influence.csv"), index=False)
    return o


FINSTATS = ["M1 lam_avg", "M1 lam_rel", "M1 lam_avg - lam_rel", "M2 lam_avg(0)", "M2 lam_avg(1)", "M2 del_avg",
            "M2 lam_rel(0)", "M2 lam_rel(1)", "M2 del_rel"]


def finadj():
    """Unadjusted vs adjusted on paired replicates, calendar and fixing-aligned dating. The loading variance enters the
    adjusted estimate and the difference (the unadjusted estimate does not depend on the loadings)."""
    out = []
    for dating, sa, su in (("calendar", "base", "unadj"), ("fixing", "fix", "fix_unadj")):
        a, b = load(sa), load(su)
        assert list(a.rep.index) == list(b.rep.index)
        for lab, hs in KEYS:
            f = stat_fns(hs)
            for n in FINSTATS:
                vo, va = f[n](b.rep), f[n](a.rep)
                xv = float(np.var(np.asarray(f[n](a.boot)), ddof=1))
                for outc, v, x in (("unadjusted", vo, 0.0), ("adjusted", va, xv), ("adjusted - unadjusted", va - vo, xv)):
                    out.append(dict(dating=dating, horizon=lab, stat=n, outcome=outc, **jk_vec(v, extra_var=x)))
    o = pd.DataFrame(out)
    o.to_csv(C.p_res("finadj.csv"), index=False)
    return o


def checks():
    """The unadjusted M1 must reproduce the retaliation-intensity report's M1 (identical data, controls, events);
    M2 with R = targeted must reproduce its M2; the adjusted M1 must reproduce its adjusted M1."""
    ri = os.path.join(C.RETINT, "intermediate")
    old = pd.read_csv(os.path.join(ri, "rep_main_event.csv"), index_col=0)
    olda = pd.read_csv(os.path.join(ri, "rep_adj_event.csv"), index_col=0)
    rows = []
    for lab, a, b, pre in (("M1 unadjusted vs retint main", load("chk_base").rep, old, "M1_"),
                           ("M2 R=targeted vs retint main", load("chk_targeted").rep, old, "M2_"),
                           ("M1 adjusted vs retint adj", load("base").rep, olda, "M1_")):
        cols = [c for c in a.columns if c in b.columns and c.startswith(pre)]
        d = (a[cols] - b.loc[a.index, cols]).abs().max().max() if cols else np.nan
        rows.append(dict(check=lab, n_cols=len(cols), max_abs_diff=d))
    o = pd.DataFrame(rows)
    o.to_csv(C.p_res("checks.csv"), index=False)
    print(o)
    return o


def main():
    checks()
    paths()
    tests()
    implied()
    robustness()
    inference()
    influence()
    finadj()
    print("results done")


if __name__ == "__main__":
    main()
