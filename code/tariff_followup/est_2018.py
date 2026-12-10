"""2018-20: average protection, relative treatment and retaliation, with event-jackknife inference.

Baseline: corrected database, equal weights, foreign retaliation on its own announcement date (s_con),
sample = all business days 2018-01-02..2020-12-31 (shocks zero on non-event days, so foreign-only
announcement days are in the sample and are jackknife clusters).

Outputs (data/tariff_followup/results/):
  est2018_replicates_<variant>.csv   full-sample row + delete-one-event replicates, columns spec|h|coef
  est2018_stats.csv                  every reported statistic: estimate, jk s.e., t, p, 90/95% CI, DK s.e.
  est2018_dynamics_influence.csv     dynamics contrast after dropping the most influential events
"""
import time

import numpy as np
import pandas as pd

import fu_common as F

SPECS_BASE = ["Q_joint", "Q_avg", "Q_rel", "B_joint", "B_avg", "B_rel", "T_joint", "N_joint", "Qa_joint"]
SPECS_ROB = ["Q_joint", "Q_avg", "Q_rel", "T_joint", "B_joint"]
VARIANTS = {  # name: (panel, weights)
    "baseline": ("corrected", "equal"),
    "author": ("author", "equal"),
    "trade": ("corrected", "trade"),
    "news": ("corrected_news", "equal"),
}
TAU10 = 10.0  # implied responses are per 10pp tariff (or retaliation) on one partner


def col(spec, h, c):
    return "%s|%d|%s" % (spec, h, c)


def statistics(rep, dk, variant, src="sep"):
    """All statistics for one replicate table. src: 'sep' = lambda_avg/kappa_avg from the NEER
    regression and lambda_rel/kappa_rel from the date-FE regression; 'joint' = the joint panel."""
    out = []
    jA, jR = ("Q_avg", "Q_rel") if src == "sep" else ("Q_joint", "Q_joint")
    hs = sorted({int(c.split("|")[1]) for c in rep.columns if c.startswith("Q_joint|")})

    def add(name, h, fn, alt="two", dkse=np.nan, group=""):
        est, se, G, _ = F.jk(rep, fn)
        t, p = F.tstats(est, se, G, alt)
        lo90, hi90 = F.ci(est, se, G, 0.90)
        lo95, hi95 = F.ci(est, se, G, 0.95)
        out.append(dict(variant=variant, source=src, group=group, stat=name, h=h, est=est, se_jk=se, G=G,
                        alt=alt, t=t, p=p, lo90=lo90, hi90=hi90, lo95=lo95, hi95=hi95, se_dk=dkse))

    def la(h):
        return lambda r: r[col(jA, h, "lam_avg")]

    def lr(h):
        return lambda r: r[col(jR, h, "lam_rel")]

    def ka(h):
        return lambda r: r[col(jA, h, "kap_avg")]

    def kr(h):
        return lambda r: r[col(jR, h, "kap_rel")]

    def mean_h(fn, H):
        return lambda r: np.mean([fn(h)(r) for h in H])

    for h in hs:
        add("lam_avg", h, la(h), dkse=dk.get(col(jA, h, "lam_avg"), np.nan), group="coef")
        add("lam_rel", h, lr(h), dkse=dk.get(col(jR, h, "lam_rel"), np.nan), group="coef")
        add("kap_avg", h, ka(h), dkse=dk.get(col(jA, h, "kap_avg"), np.nan), group="coef")
        add("kap_rel", h, kr(h), dkse=dk.get(col(jR, h, "kap_rel"), np.nan), group="coef")
        # own-bilateral-exposure restriction lam_avg = lam_rel; dominance lam_rel > lam_avg
        add("lam_avg-lam_rel", h, lambda r, h=h: la(h)(r) - lr(h)(r), group="test")
        add("lam_rel-lam_avg>0", h, lambda r, h=h: lr(h)(r) - la(h)(r), alt="greater", group="test")
        add("lam_avg>0", h, la(h), alt="greater", group="test")
        add("lam_rel>0", h, lr(h), alt="greater", group="test")
        # implied responses to a 10pp tariff on one partner (no retaliation)
        for k, nm in enumerate(("target", "bystander", "neer")):
            add("tariff10_" + nm, h, lambda r, h=h, k=k: F.single_partner(la(h)(r), lr(h)(r), tau=TAU10)[k],
                group="implied_tariff")
        # implied responses to 10pp retaliation by one partner: unrestricted kappas and theory kappas
        for k, nm in enumerate(("retaliator", "bystander", "neer")):
            add("retal10_" + nm, h, lambda r, h=h, k=k: F.single_partner(0, 0, ka(h)(r), kr(h)(r), s=TAU10)[k],
                group="implied_retal")
            add("retal10_theory_" + nm, h,
                lambda r, h=h, k=k: F.single_partner(0, 0, *F.theory_kappa(la(h)(r), lr(h)(r)), s=TAU10)[k],
                group="implied_retal_theory")
        # kappa minus its theory value
        add("kap_avg-theory", h, lambda r, h=h: ka(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[0], group="restr")
        add("kap_rel-theory", h, lambda r, h=h: kr(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[1], group="restr")
        add("kap_avg<0", h, ka(h), alt="less", group="mech")
        add("retal10_retaliator<0", h, lambda r, h=h: F.single_partner(0, 0, ka(h)(r), kr(h)(r), s=TAU10)[0],
            alt="less", group="mech")

    H0 = [h for h in F.H_MAIN if h in hs]
    for nm, fn in (("lam_avg", la), ("lam_rel", lr), ("kap_avg", ka), ("kap_rel", kr)):
        add(nm + " mean h0-10", -1, mean_h(fn, H0), group="coef")
        add(nm + " mean h5-10", -2, mean_h(fn, F.LATE), group="coef")
    add("lam_avg-lam_rel mean h0-10", -1, lambda r: mean_h(la, H0)(r) - mean_h(lr, H0)(r), group="test")
    add("lam_rel-lam_avg>0 mean h0-10", -1, lambda r: mean_h(lr, H0)(r) - mean_h(la, H0)(r), alt="greater", group="test")
    add("lam_rel-lam_avg>0 mean h5-10", -2, lambda r: mean_h(lr, F.LATE)(r) - mean_h(la, F.LATE)(r), alt="greater", group="test")
    for k, nm in enumerate(("target", "bystander", "neer")):
        add("tariff10_%s mean h5-10" % nm, -2,
            lambda r, k=k: F.single_partner(mean_h(la, F.LATE)(r), mean_h(lr, F.LATE)(r), tau=TAU10)[k],
            group="implied_tariff")
    # dynamics: is average protection front-loaded and relative treatment gradual?
    add("dyn: lam_avg(0) - lam_avg(5-10)", -3, lambda r: la(0)(r) - mean_h(la, F.LATE)(r), group="dyn")
    add("dyn: lam_rel(5-10) - lam_rel(0)", -3, lambda r: mean_h(lr, F.LATE)(r) - lr(0)(r), group="dyn")
    add("dyn: DiD [rel build-up] - [avg build-up]", -3,
        lambda r: (mean_h(lr, F.LATE)(r) - lr(0)(r)) - (mean_h(la, F.LATE)(r) - la(0)(r)), group="dyn")
    add("dyn: lam_avg(0) - lam_rel(0)", -3, lambda r: la(0)(r) - lr(0)(r), group="dyn")
    add("dyn: lam_rel(5-10) - lam_avg(5-10)", -3, lambda r: mean_h(lr, F.LATE)(r) - mean_h(la, F.LATE)(r), group="dyn")
    return out


def restriction_tests(rep, variant, sources=("joint", "sep")):
    """Symmetric retaliation restrictions (2 restrictions) with the jackknife covariance, F(2, G-1),
    from the joint panel and from the separate regressions; and binary-R tests."""
    out = []
    hs = sorted({int(c.split("|")[1]) for c in rep.columns if c.startswith("Q_joint|")})
    for src, (jA, jR) in (("joint", ("Q_joint", "Q_joint")), ("sep", ("Q_avg", "Q_rel"))):
        if src not in sources:
            continue
        for h in hs:
            def r1(r, h=h):
                la, lr, ka, kr = (r[col(jA, h, "lam_avg")], r[col(jR, h, "lam_rel")],
                                  r[col(jA, h, "kap_avg")], r[col(jR, h, "kap_rel")])
                return ka - F.theory_kappa(la, lr)[0]

            def r2(r, h=h):
                la, lr, kr = r[col(jA, h, "lam_avg")], r[col(jR, h, "lam_rel")], r[col(jR, h, "kap_rel")]
                return kr - F.theory_kappa(la, lr)[1]
            Fs, p, G = F.jk_wald(rep, [r1, r2])
            out.append(dict(variant=variant, source=src, test="theory retaliation restrictions (2)", h=h, F=Fs, p=p, G=G))
    if "B_joint|0|del_avg" in rep.columns:
        for h in hs:
            for nm, fns in (("del_avg=0", [lambda r, h=h: r[col("B_joint", h, "del_avg")]]),
                            ("del_rel=0", [lambda r, h=h: r[col("B_joint", h, "del_rel")]]),
                            ("del_avg=del_rel=0", [lambda r, h=h: r[col("B_joint", h, "del_avg")],
                                                   lambda r, h=h: r[col("B_joint", h, "del_rel")]])):
                Fs, p, G = F.jk_wald(rep, fns)
                out.append(dict(variant=variant, source="binary", test=nm, h=h, F=Fs, p=p, G=G))
    return out


def binary_stats(rep, variant):
    out = []
    hs = sorted({int(c.split("|")[1]) for c in rep.columns if c.startswith("B_joint|")})
    for h in hs:
        for nm, fn in (("lam_avg(R=0)", lambda r, h=h: r[col("B_joint", h, "lam_avg")]),
                       ("del_avg", lambda r, h=h: r[col("B_joint", h, "del_avg")]),
                       ("lam_avg(R=1)", lambda r, h=h: r[col("B_joint", h, "lam_avg")] + r[col("B_joint", h, "del_avg")]),
                       ("lam_rel(R=0)", lambda r, h=h: r[col("B_joint", h, "lam_rel")]),
                       ("del_rel", lambda r, h=h: r[col("B_joint", h, "del_rel")]),
                       ("lam_rel(R=1)", lambda r, h=h: r[col("B_joint", h, "lam_rel")] + r[col("B_joint", h, "del_rel")]),
                       ("d_R", lambda r, h=h: r[col("B_joint", h, "d_R")])):
            est, se, G, _ = F.jk(rep, fn)
            t, p = F.tstats(est, se, G)
            lo, hi = F.ci(est, se, G)
            out.append(dict(variant=variant, source="binary", group="binary", stat=nm, h=h, est=est, se_jk=se, G=G,
                            alt="two", t=t, p=p, lo90=lo, hi90=hi))
    return out


def theory_model_stats(rep, variant):
    out = []
    hs = sorted({int(c.split("|")[1]) for c in rep.columns if c.startswith("T_joint|")})
    for h in hs:
        for nm in ("lam_avg", "lam_rel"):
            est, se, G, _ = F.jk(rep, lambda r, h=h, nm=nm: r[col("T_joint", h, nm)])
            t, p = F.tstats(est, se, G)
            lo, hi = F.ci(est, se, G)
            out.append(dict(variant=variant, source="theory", group="theory", stat=nm, h=h, est=est, se_jk=se, G=G,
                            alt="two", t=t, p=p, lo90=lo, hi90=hi))
    return out


def dynamics_influence(variant="baseline"):
    """Drop the 1, 2, 3 most influential events for the dynamics DiD (by delete-one influence) and
    re-estimate with the jackknife."""
    name, w = VARIANTS[variant]
    rep = pd.read_csv(F.os.path.join(F.RESULTS, "est2018_replicates_%s.csv" % variant), index_col=0)

    def did(r):
        la = lambda h: r[col("Q_avg", h, "lam_avg")]  # noqa: E731
        lr = lambda h: r[col("Q_rel", h, "lam_rel")]  # noqa: E731
        return (np.mean([lr(h) for h in F.LATE]) - lr(0)) - (np.mean([la(h) for h in F.LATE]) - la(0))
    est, se, G, v = F.jk(rep, did)
    infl = pd.Series(est - v, index=rep.index[1:])  # change in the statistic when the event is dropped... sign: est - rep
    order = infl.abs().sort_values(ascending=False).index
    out = [dict(dropped="none", est=est, se_jk=se, G=G, p=F.tstats(est, se, G)[1])]
    for k in (1, 2, 3):
        drop = list(order[:k])
        D = F.data(name, w, drop_dates=drop)
        r2, _ = F.replicate_table(D, ["Q_avg", "Q_rel"], [0] + F.LATE)
        e2, s2, G2, _ = F.jk(r2, did)
        out.append(dict(dropped=";".join(drop), est=e2, se_jk=s2, G=G2, p=F.tstats(e2, s2, G2)[1]))
    top = pd.DataFrame(dict(event=order[:8], influence=infl[order[:8]].values))
    return pd.DataFrame(out), top


def main():
    t0 = time.time()
    allstats, rtests = [], []
    for v, (name, w) in VARIANTS.items():
        D = F.data(name, w)
        specs = SPECS_BASE if v == "baseline" else SPECS_ROB
        rep, dk = F.replicate_table(D, specs, F.H)
        rep.to_csv(F.os.path.join(F.RESULTS, "est2018_replicates_%s.csv" % v))
        dk.to_csv(F.os.path.join(F.RESULTS, "est2018_dkse_%s.csv" % v), header=["se_dk"])
        allstats += statistics(rep, dk, v, "sep") + statistics(rep, dk, v, "joint")
        allstats += binary_stats(rep, v) + theory_model_stats(rep, v)
        rtests += restriction_tests(rep, v)
        if v == "baseline":
            # attributed retaliation (s_att) as a check on the dating convention
            sub = rep[[c for c in rep.columns if c.startswith("Qa_joint|")]].rename(
                columns=lambda c: c.replace("Qa_joint", "Q_joint"))
            st = statistics(sub, dk.rename(index=lambda c: c.replace("Qa_joint", "Q_joint")), "s_att", "joint")
            allstats += st
            rtests += restriction_tests(sub, "s_att", sources=("joint",))
        print("  %s done (%.0fs)" % (v, time.time() - t0))
    pd.DataFrame(allstats).to_csv(F.os.path.join(F.RESULTS, "est2018_stats.csv"), index=False)
    pd.DataFrame(rtests).to_csv(F.os.path.join(F.RESULTS, "est2018_restriction_tests.csv"), index=False)
    dyn, top = dynamics_influence()
    dyn.to_csv(F.os.path.join(F.RESULTS, "est2018_dynamics_influence.csv"), index=False)
    top.to_csv(F.os.path.join(F.RESULTS, "est2018_dynamics_top_events.csv"), index=False)
    print("est_2018 done (%.0fs)" % (time.time() - t0))


if __name__ == "__main__":
    main()
