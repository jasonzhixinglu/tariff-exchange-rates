"""Summary statistics from the replicate tables: paths, horizon-range averages, tests 4.1-4.3, implied
single-partner responses, binary vs continuous, robustness, diagnostics.

All inference: delete-one-event jackknife, t(G-1) (G = 49); month-block jackknife and Driscoll-Kraay as
checks. Statistics that combine coefficients (lambda(gamma), range averages, restriction gaps) are computed
on every replicate, so their s.e. reflect the joint distribution across coefficients and horizons.
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

import ri_common as R
from ri_common import F

GAMMAS = [0.0, 0.5, 1.0, 3.2]
RANGES = R.RANGES


def load(name, jk="event"):
    return pd.read_csv(R.p_int("rep_%s_%s.csv" % (name, jk)), index_col=0)


def jk(rep, fn, alt="two"):
    est, se, G, v = F.jk(rep, fn)
    t, p = F.tstats(est, se, G, alt)
    q = stats.t.ppf(0.95, G - 1)
    return dict(est=est, se=se, t=t, p=p, lo90=est - q * se, hi90=est + q * se, G=G)


def col(m, kind, h, c):
    return "%s_%s|%d|%s" % (m, kind, h, c)


def rng_fn(m, kind, coef, hs, gamma=None, coef2=None):
    """Average over hs of coef (+ gamma*coef2)."""
    def f(r):
        v = [r[col(m, kind, h, coef)] + (gamma * r[col(m, kind, h, coef2)] if gamma else 0.0) for h in hs]
        return float(np.mean(v))
    return f


# ----------------------------------------------------------------------------- paths
def paths(rep, m="M3", src="sep", sets=None):
    """lambda, delta and lambda(gamma) by horizon and horizon range."""
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    out = []
    keys = [("h%d" % h, [h]) for h in R.HS] + [(k, v) for k, v in RANGES.items()]
    n1 = int(m[3:]) if m.startswith("M4n") else R.N1
    for lab, hs in keys:
        la, lr = rng_fn(m, ka, "lam_avg", hs), rng_fn(m, kr, "lam_rel", hs)
        both = col(m, ka, hs[0], "lam_avg") in rep.columns and col(m, kr, hs[0], "lam_rel") in rep.columns
        th = [lambda r: R.theory_delta(la(r), lr(r), n1)[0], lambda r: R.theory_delta(la(r), lr(r), n1)[1]]
        for i, (side, kind, lam, dl) in enumerate((("avg", ka, "lam_avg", "del_avg"), ("rel", kr, "lam_rel", "del_rel"))):
            if col(m, kind, hs[0], lam) not in rep.columns:
                continue
            lfn = la if side == "avg" else lr
            if m.startswith("M4"):
                dfn = th[i]
            elif col(m, kind, hs[0], dl) in rep.columns:
                dfn = rng_fn(m, kind, dl, hs)
            else:
                out.append(dict(model=m, src=src, horizon=lab, side=side, stat="lam", **jk(rep, lfn)))
                continue
            fns = [("lam", lfn), ("del", dfn)] + ([("del_theory", th[i])] if both else []) + \
                [("lam(g=%g)" % g, lambda r, g=g, lfn=lfn, dfn=dfn: lfn(r) + g * dfn(r)) for g in GAMMAS[1:]]
            for stat, fn in fns:
                s = jk(rep, fn)
                out.append(dict(model=m, src=src, horizon=lab, side=side, stat=stat, **s))
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------- tests
def tests_41(rep, m="M3", src="sep"):
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    keys = [("h%d" % h, [h]) for h in R.SHOW] + [(k, v) for k, v in RANGES.items()]
    out = []
    for lab, hs in keys:
        la, lr = rng_fn(m, ka, "lam_avg", hs), rng_fn(m, kr, "lam_rel", hs)
        for test, fn, alt in (("lam_avg > 0", la, "greater"), ("lam_rel > 0", lr, "greater"),
                              ("lam_avg = lam_rel", lambda r: la(r) - lr(r), "two"),
                              ("lam_rel > lam_avg", lambda r: lr(r) - la(r), "greater")):
            out.append(dict(model=m, src=src, horizon=lab, test=test, **jk(rep, fn, alt)))
    return pd.DataFrame(out)


def tests_42(rep, m="M3", src="sep", band=0.1):
    """delta_avg < 0; delta_rel precisely small (90% CI inside +-band) vs imprecise; attenuation of the effective
    response at gamma = 1; relative differentiation positive at gamma = 0.5, 1."""
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    keys = [("h%d" % h, [h]) for h in R.SHOW] + [(k, v) for k, v in RANGES.items()]
    out = []
    for lab, hs in keys:
        da, dr = rng_fn(m, ka, "del_avg", hs), rng_fn(m, kr, "del_rel", hs)
        la, lr = rng_fn(m, ka, "lam_avg", hs), rng_fn(m, kr, "lam_rel", hs)
        s = jk(rep, da, "less")
        out.append(dict(horizon=lab, test="delta_avg < 0", **s))
        s = jk(rep, dr)
        cls = "precisely small" if (s["lo90"] > -band and s["hi90"] < band) else "imprecise" if s["hi90"] - s["lo90"] > 2 * band else "not small"
        out.append(dict(horizon=lab, test="delta_rel small (|.|<%.2f)" % band, verdict=cls, **s))
        s = jk(rep, lambda r: abs(dr(r)) / max(abs(da(r)), 1e-9))
        out.append(dict(horizon=lab, test="|delta_rel|/|delta_avg|", **s))
        for g in (0.5, 1.0):
            out.append(dict(horizon=lab, test="lam_rel(g=%g) > 0" % g, **jk(rep, lambda r, g=g: lr(r) + g * dr(r), "greater")))
            out.append(dict(horizon=lab, test="lam_avg(g=%g) < lam_avg(0)" % g, **jk(rep, lambda r, g=g: g * da(r), "less")))
    o = pd.DataFrame(out)
    o.insert(0, "src", src)
    o.insert(0, "model", m)
    return o


def restriction_fns(m, ka, kr, hs, n1):
    la, lr = rng_fn(m, ka, "lam_avg", hs), rng_fn(m, kr, "lam_rel", hs)
    da, dr = rng_fn(m, ka, "del_avg", hs), rng_fn(m, kr, "del_rel", hs)

    def g1(r):
        return da(r) - R.theory_delta(la(r), lr(r), n1)[0]

    def g2(r):
        return dr(r) - R.theory_delta(la(r), lr(r), n1)[1]
    return g1, g2


def tests_43(rep, m="M3", src="joint", n1s=(14, 7, 4, 30)):
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    keys = [("h%d" % h, [h]) for h in R.SHOW] + [(k, v) for k, v in RANGES.items()]
    out = []
    for n1 in n1s:
        for lab, hs in keys:
            g1, g2 = restriction_fns(m, ka, kr, hs, n1)
            Fs, p, G = F.jk_wald(rep, [g1, g2])
            s1, s2 = jk(rep, g1), jk(rep, g2)
            la, lr = rng_fn(m, ka, "lam_avg", hs)(rep.loc["none"]), rng_fn(m, kr, "lam_rel", hs)(rep.loc["none"])
            ta, tr = R.theory_delta(la, lr, n1)
            out.append(dict(model=m, src=src, n1=n1, horizon=lab, F=Fs, p=p, G=G,
                            del_avg=rng_fn(m, ka, "del_avg", hs)(rep.loc["none"]), del_avg_theory=ta,
                            gap_avg=s1["est"], gap_avg_se=s1["se"], gap_avg_p=s1["p"],
                            del_rel=rng_fn(m, kr, "del_rel", hs)(rep.loc["none"]), del_rel_theory=tr,
                            gap_rel=s2["est"], gap_rel_se=s2["se"], gap_rel_p=s2["p"]))
    return pd.DataFrame(out)


def supt(rep, cols, level=0.90, ndraw=100000, seed=1):
    """Sup-t band critical value from the jackknife covariance of a coefficient path."""
    r = rep.drop(index="none")[cols].values
    G = len(r)
    dv = r - r.mean(0)
    V = (G - 1) / G * dv.T @ dv
    se = np.sqrt(np.diag(V))
    C = V / np.outer(se, se)
    w, U = np.linalg.eigh(C)
    L = U * np.sqrt(np.clip(w, 0, None))
    z = np.random.default_rng(seed).standard_normal((ndraw, len(cols))) @ L.T
    df = G - 1
    chi = np.sqrt(np.random.default_rng(seed + 1).chisquare(df, ndraw) / df)
    crit = float(np.quantile(np.abs(z / chi[:, None]).max(1), level))
    est = rep.loc["none", cols].values
    return crit, est, se


def supt_tests(rep, specs):
    out = []
    for lab, m, kind, coef in specs:
        cols = [col(m, kind, h, coef) for h in R.HS]
        crit, est, se = supt(rep, cols)
        tmax = float(np.max(np.abs(est / se)))
        out.append(dict(path=lab, crit90=crit, max_abs_t=tmax, reject_zero_path_10pct=tmax > crit,
                        horizons_outside=",".join(str(h) for h, e, s in zip(R.HS, est, se) if abs(e / s) > crit)))
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------- implied single-partner
def implied(rep, m="M3", src="sep", w=None, n1=R.N1, label="equal", theory_from=None):
    """10pp tariff on one partner (weight w), gamma in {0, .5, 1}: target, bystander, effective (x10 in pp)."""
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    keys = [("h%d" % h, [h]) for h in R.SHOW] + [(k, v) for k, v in RANGES.items()]
    out = []
    for lab, hs in keys:
        la, lr = rng_fn(m, ka, "lam_avg", hs), rng_fn(m, kr, "lam_rel", hs)
        if m.startswith("M4"):
            nn = int(m[3:]) if len(m) > 3 and m[2:3] == "n" else n1
            da = lambda r: R.theory_delta(la(r), lr(r), nn)[0]  # noqa: E731
            dr = lambda r: R.theory_delta(la(r), lr(r), nn)[1]  # noqa: E731
        elif col(m, ka, hs[0], "del_avg") in rep.columns:
            da, dr = rng_fn(m, ka, "del_avg", hs), rng_fn(m, kr, "del_rel", hs)
        else:   # M1: no interaction
            da = dr = lambda r: 0.0  # noqa: E731
        for g in ((0.0,) if not m.startswith("M4") and col(m, ka, hs[0], "del_avg") not in rep.columns else (0.0, 0.5, 1.0)):
            for i, nm in enumerate(("target", "bystander", "effective")):
                fn = lambda r, g=g, i=i: R.single_partner(la(r) + g * da(r), lr(r) + g * dr(r), R.TAU10, w, n1)[i]  # noqa: E731
                out.append(dict(model=m, weights=label, horizon=lab, gamma=g, response=nm, **jk(rep, fn)))
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------- fit comparison
def fit_compare():
    dk = pd.read_csv(R.p_int("dk_main.csv"))
    if os.path.exists(R.p_int("dk_bin.csv")):
        dk = pd.concat([dk, pd.read_csv(R.p_int("dk_bin.csv"))])
    j = dk[dk["kind"] == "joint"].pivot_table(index="h", columns="model", values="rss")
    cv = pd.read_csv(R.p_int("cv_models.csv")).pivot_table(index="h", columns="model", values="cv")
    rows = []
    for lab, hs in [("h%d" % h, [h]) for h in R.SHOW] + list(RANGES.items()):
        d = dict(horizon=lab)
        for mm in j.columns:
            d["rss_" + mm] = float(j.loc[hs, mm].sum())
        for mm in cv.columns:
            d["cv_" + mm] = float(cv.loc[hs, mm].sum())
        rows.append(d)
    o = pd.DataFrame(rows)
    for mm in cv.columns:
        if mm != "M3":
            o["cv_ratio_%s_vs_M3" % mm] = o["cv_" + mm] / o["cv_M3"]
    return o


# ----------------------------------------------------------------------------- diagnostics
def diagnostics(D):
    import ri_models as M
    c = M.Ctx(D)
    us = D.us_event.astype(bool) & D.ok
    g = c.g[:, 0]
    tb = c.tb[:, 0]
    out = {}
    # partial variation: R2 of gamma*tau on tau (event days; regressors are zero elsewhere)
    x, z = (g * tb)[us], tb[us]
    b = (x @ z) / (z @ z)
    out["R2(g taubar | taubar), U.S. event days"] = 1 - ((x - b * z) ** 2).sum() / ((x - x.mean()) ** 2).sum()
    out["share of var(g taubar) not explained by taubar (no constant)"] = ((x - b * z) ** 2).sum() / (x ** 2).sum()
    X, Z = (g[:, None] * c.tt)[us].ravel(), c.tt[us].ravel()
    b = (X @ Z) / (Z @ Z)
    out["R2(g tau~ | tau~), pooled"] = 1 - ((X - b * Z) ** 2).sum() / ((X - X.mean()) ** 2).sum()
    out["share of var(g tau~) not explained by tau~ (no constant)"] = ((X - b * Z) ** 2).sum() / (X ** 2).sum()
    ev = pd.read_csv(R.p_int("gamma_narr.csv"))
    e = ev[ev["gamma"].notna() & (ev["tau_bar"].abs() > 0)]
    out["corr(gamma, taubar) across events"] = float(np.corrcoef(e["gamma"], e["tau_bar"])[0, 1])
    out["corr(gamma, |taubar|) across events"] = float(np.corrcoef(e["gamma"], e["tau_bar"].abs())[0, 1])
    out["spearman(gamma, |taubar|)"] = float(stats.spearmanr(e["gamma"], e["tau_bar"].abs())[0])
    # share of identifying variation in the interaction from the top events
    w = (e["gamma"] * e["tau_bar"]) ** 2
    out["share of sum (g taubar)^2 from top 3 events"] = float(np.sort(w.values)[::-1][:3].sum() / w.sum())
    out["share of sum (g taubar)^2 from gamma > 3 events"] = float(w[e["gamma"] > 3].sum() / w.sum())
    diag = pd.DataFrame([dict(diagnostic=k, value=v) for k, v in out.items()])
    # intervening U.S. events within the horizon
    evd = pd.to_datetime(ev["date"])
    pos = pd.Series(np.arange(len(D.dates)), index=D.dates)
    p = pos.reindex(evd).dropna().astype(int).values
    inter = []
    for h in (5, 10, 20, 40, 60):
        k = [((p > pi) & (p <= pi + h)).sum() for pi in p]
        inter.append(dict(h=h, share_with_later_US_event=float(np.mean(np.array(k) > 0)), mean_later_events=float(np.mean(k))))
    return diag, pd.DataFrame(inter)


def influence(rep, m="M3", src="sep", top=6):
    ka, kr = ("avg", "rel") if src == "sep" else ("joint", "joint")
    stats_ = {}
    for lab, hs in [("1-5", RANGES["1-5"]), ("6-10", RANGES["6-10"]), ("11-20", RANGES["11-20"]), ("21-40", RANGES["21-40"])]:
        for nm, kind, c in (("lam_avg", ka, "lam_avg"), ("del_avg", ka, "del_avg"), ("lam_rel", kr, "lam_rel"), ("del_rel", kr, "del_rel")):
            fn = rng_fn(m, kind, c, hs)
            full = fn(rep.loc["none"])
            v = pd.Series({i: fn(r) for i, r in rep.drop(index="none").iterrows()})
            stats_[(lab, nm)] = full - v      # change when the event is dropped: full minus without
    df = pd.DataFrame(stats_)
    return df


def robustness(sets):
    out = []
    for name in sets:
        try:
            rep = load(name)
        except FileNotFoundError:
            continue
        for m in ("M3", "M1"):
            for lab, hs in RANGES.items():
                for kind, cc in (("avg", "lam_avg"), ("avg", "del_avg"), ("rel", "lam_rel"), ("rel", "del_rel")):
                    if col(m, kind, hs[0], cc) not in rep.columns:
                        continue
                    out.append(dict(set=name, model=m, horizon=lab, coef=cc, **jk(rep, rng_fn(m, kind, cc, hs))))
    return pd.DataFrame(out)


def china_weight(D):
    i = list(D.ccy).index("CNY")
    return float(D.w[:, i].mean())


def main():
    D = F.data()
    rep = load("main")
    repm = load("main", "month")
    repb = load("bin")
    P = [paths(rep, "M3", "sep"), paths(rep, "M3", "joint"), paths(rep, "M4", "joint"), paths(rep, "M1", "sep"), paths(rep, "M2", "sep"),
         paths(rep, "M3c", "sep"), paths(repb, "M2g", "sep"), paths(repb, "M3b", "sep")]
    pm = paths(repm, "M3", "sep")
    pm["src"] = "sep, month-block jackknife"
    P.append(pm)
    for name, lab in (("adj", "adjusted"), ("fin", "financial component"), ("main_c", "original (common sample)")):
        x = paths(load(name), "M3", "sep")
        x["src"] = lab
        P.append(x)
        x = paths(load(name), "M1", "sep")
        x["src"] = lab
        P.append(x)
    pd.concat(P).to_csv(R.p_res("paths.csv"), index=False)
    # Driscoll-Kraay comparison
    dk = pd.read_csv(R.p_int("dk_main.csv"))
    dk.to_csv(R.p_res("dk_main.csv"), index=False)

    t41 = pd.concat([tests_41(rep, "M3", "sep"), tests_41(rep, "M3", "joint"), tests_41(rep, "M1", "sep")])
    t41.to_csv(R.p_res("tests_41.csv"), index=False)
    t42 = pd.concat([tests_42(rep, "M3", "sep"), tests_42(rep, "M3", "joint"), tests_42(load("adj"), "M3", "sep").assign(src="adjusted")])
    t42.to_csv(R.p_res("tests_42.csv"), index=False)
    t43 = pd.concat([tests_43(rep, "M3", "joint"), tests_43(rep, "M3", "sep", (14,)), tests_43(load("adj"), "M3", "joint", (14,)).assign(src="adjusted")])
    t43.to_csv(R.p_res("tests_43.csv"), index=False)
    st = supt_tests(rep, [("delta_avg (M3, aggregate)", "M3", "avg", "del_avg"), ("delta_rel (M3, relative)", "M3", "rel", "del_rel"),
                          ("lam_avg (M3)", "M3", "avg", "lam_avg"), ("lam_rel (M3)", "M3", "rel", "lam_rel"),
                          ("lam_avg (M1)", "M1", "avg", "lam_avg"), ("lam_rel (M1)", "M1", "rel", "lam_rel")])
    st.to_csv(R.p_res("supt.csv"), index=False)

    imp = [implied(rep, "M3", "sep"), implied(rep, "M4", "joint"), implied(load("adj"), "M3", "sep").assign(model="M3 adjusted")]
    trd = F.data(weights="trade")
    imp.append(implied(load("trade"), "M3", "sep", w=china_weight(trd), label="trade (China weight %.2f)" % china_weight(trd)))
    imp.append(implied(load("major7"), "M3", "sep", w=1 / 7, n1=7, label="7 major (w=1/7)"))
    imp.append(implied(load("trade"), "M1", "sep", w=china_weight(trd), label="trade (China weight %.2f)" % china_weight(trd)))
    imp.append(implied(load("major7"), "M1", "sep", w=1 / 7, n1=7, label="7 major (w=1/7)"))
    imp.append(implied(rep, "M1", "sep"))
    pd.concat(imp).to_csv(R.p_res("implied_single_partner.csv"), index=False)

    fit_compare().to_csv(R.p_res("fit_compare.csv"), index=False)
    dg, inter = diagnostics(D)
    dg.to_csv(R.p_res("diagnostics.csv"), index=False)
    inter.to_csv(R.p_res("intervening_events.csv"), index=False)
    influence(rep).to_csv(R.p_res("influence_M3.csv"))
    robustness(["main", "noforeign", "narr_early", "narr_weak", "panel", "value", "mx", "news", "nolarge", "single",
                "escal", "trade", "major7", "future", "adj"]).to_csv(R.p_res("robustness.csv"), index=False)
    # M3c (gamma main effect) and M3m (matched components) range averages
    ex = []
    for m, cs in (("M3c", ["lam_avg", "del_avg", "c_g"]), ("M3m", ["lam_avg", "kap_avg"])):
        for lab, hs in RANGES.items():
            for cc in cs:
                ex.append(dict(model=m, horizon=lab, coef=cc, **jk(rep, rng_fn(m, "avg", cc, hs))))
    for lab, hs in RANGES.items():
        ex.append(dict(model="M3m", horizon=lab, coef="kap_rel", **jk(rep, rng_fn("M3m", "rel", "kap_rel", hs))))
        for m, cs in (("M2g", ["del_avg", "del_rel"]), ("M3b", ["bin_avg", "del_avg", "bin_rel", "del_rel"])):
            for cc in cs:
                kind = "avg" if cc.endswith("avg") else "rel"
                ex.append(dict(model=m, horizon=lab, coef=cc, **jk(repb, rng_fn(m, kind, cc, hs))))
    pd.DataFrame(ex).to_csv(R.p_res("extra_models.csv"), index=False)
    print("results written", flush=True)


if __name__ == "__main__":
    main()
