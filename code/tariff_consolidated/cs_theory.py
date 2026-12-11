"""Qualitative comparison of the retaliation interactions with the paper's symmetric benchmark (no restriction is imposed).

Manuscript: paper/sections/tradewars.tex, eqs. retal-bilateral and retal-neer. A taxes B by dtau, B answers with gamma*dtau:
    target     dnu_B = (1-gamma)[lam_avg + (N-2) lam_rel] / (N-1)
    bystander  dnu_c = {lam_avg - [1 + (N-1) gamma] lam_rel} / (N-1)
In terms of average protection tbar = dtau/(N-1) and relative treatment (t~_B - t~_c = dtau) this gives
    lam_rel(gamma) - lam_rel = gamma (lam_rel - lam_avg) / (N-1)                       = -gamma * unilateral bystander response
    lam_avg(gamma) - lam_avg = -gamma [lam_avg + N(N-2) lam_rel] / (N-1)
    gamma = 1:  lam_avg(1) + (N-2) lam_rel(1) = 0
The formulas are linear and homogeneous in (lam_avg, lam_rel), so they hold under the report's sign convention (+ = USD
appreciation) as well as under the paper's (+ = depreciation of A). With several partners and retaliation s_j = gamma_j t_j the
relative response to retaliation is (lam_rel - lam_avg)/(N-1) * s~_j; verify() checks all of this from the decomposition theorem.

Outputs (results/): th_signs.csv (signs by horizon, dating and set), th_timing.csv (del_rel across horizons),
th_events.csv and th_events_mean.csv (relative response around the foreign announcement net of the unretaliated path),
th_targets.csv (is the retaliating partner the relatively targeted one?)
"""
import numpy as np
import pandas as pd

import cs_adjust as ADJ
import cs_common as C
import cs_results as S
import cs_timing as T
from cs_common import F

SETS = {"fix": "Dated at first fixing", "base": "Dated by announcement day", "fix_ver": "Re-dated only where the time is verified",
        "t_same": "Retaliated events: same-fixing responses only", "t_genuine": "Retaliated events: new foreign measures only",
        "t_noautos": "Without 23 May 2018", "t_no1908": "Without August–September 2019", "trade": "Trade weights (announcement day)",
        "author": "Author database (announcement day)", "r_targeted": "R: targeted rule (announcement day)",
        "r_window": "R: 7-day window (announcement day)", "r_narrative": "R: narrative link (announcement day)"}
SHORT = ["impact", "1-5", "6-10", "11-20"]


def verify(seed=3):
    """Superpose A's tariffs and each partner's retaliation using only the decomposition theorem and cross rates, and
    compare with the manuscript's equations and the interaction formulas above."""
    rng = np.random.default_rng(seed)
    worst = 0.0
    for _ in range(300):
        N = int(rng.integers(3, 20))
        la, lr = rng.normal(size=2)

        def own(i, t):
            """log e_{ij} responses (j = 0..N-1, zero at j = i) to tariffs t_j imposed by i."""
            o = np.arange(N) != i
            b = t[o].mean()
            x = np.zeros(N)
            x[o] = la * b + lr * (t[o] - b)
            return x

        def in_a(x):                                   # e_{Aj} = e_{ij} / e_{iA}
            return x - x[0]
        g = rng.uniform()
        t = np.zeros(N)
        t[1] = 1.0
        s = np.zeros(N)
        s[0] = g
        nu = own(0, t) + in_a(own(1, s))
        B, c = nu[1], nu[2]
        e = [B - (1 - g) * (la + (N - 2) * lr) / (N - 1), c - (la - (1 + (N - 1) * g) * lr) / (N - 1),
             nu[1:].mean() - (la / (N - 1) - g * (la + N * (N - 2) * lr) / (N - 1) ** 2),
             (B - c) - (lr + g * (lr - la) / (N - 1)), nu[1:].mean() * (N - 1) - (la - g * (la + N * (N - 2) * lr) / (N - 1))]
        # several partners with partner-specific retaliation
        t = np.r_[0.0, rng.uniform(size=N - 1)]
        gj = np.r_[0.0, rng.uniform(size=N - 1)]
        nu = own(0, t)
        for j in range(1, N):
            s = np.zeros(N)
            s[0] = gj[j] * t[j]
            nu = nu + in_a(own(j, s))
        sj = (gj * t)[1:]
        pred = lr * (t[1:] - t[1:].mean()) + (lr - la) / (N - 1) * (sj - sj.mean())
        e.append(np.abs((nu[1:] - nu[1:].mean()) - pred).max())
        worst = max(worst, np.abs(e).max())
    assert worst < 1e-10, worst
    return worst


def one(p2, est, positive):
    """one-sided p-value for sign > 0 (or < 0) from a two-sided one."""
    return p2 / 2 if (est > 0) == positive else 1 - p2 / 2


def signs():
    """gap = lam_rel(0) - lam_avg(0). p_same: evidence that gap and del_rel share a sign (larger of the two one-sided p-values,
    the two-group qualitative-interaction test of Gail and Simon); p_opp: evidence that the signs differ."""
    rows = []
    for s in SETS:
        R = S.load(s)
        for h, hs in [("h%d" % k, [k]) for k in range(21)] + list(C.RANGES.items()):
            f = S.stat_fns(hs)
            x = {k: S.jkv(R, f[n]) for k, n in (("la0", "M2 lam_avg(0)"), ("lr0", "M2 lam_rel(0)"), ("la1", "M2 lam_avg(1)"),
                                                ("lr1", "M2 lam_rel(1)"), ("dr", "M2 del_rel"), ("da", "M2 del_avg"))}
            x["gap"] = S.jkv(R, lambda r: f["M2 lam_rel(0)"](r) - f["M2 lam_avg(0)"](r))
            g, d = x["gap"], x["dr"]
            p = {(a, b): max(one(g["p"], g["est"], a), one(d["p"], d["est"], b)) for a in (True, False) for b in (True, False)}
            row = dict(set=s, label=SETS[s], horizon=h)
            for k, v in x.items():
                row.update({k: v["est"], k + "_se": v["se"], k + "_p": v["p"], k + "_lo": v["lo90"], k + "_hi": v["hi90"]})
            row.update(same=bool(g["est"] * d["est"] > 0), p_same=min(p[True, True], p[False, False]),
                       p_opp=min(p[True, False], p[False, True]), size14=g["est"] / 14, size4=g["est"] / 4)
            rows.append(row)
    d = pd.DataFrame(rows)
    d.to_csv(C.p_res("th_signs.csv"), index=False)
    return d


def timing():
    """Does del_rel move between horizons, and does the movement coincide with the arrival of retaliation (fixings 0-5)?"""
    rows = []
    for s in ("fix", "base", "t_same", "t_genuine"):
        R = S.load(s)
        f = {k: S.avg_fn("M2", "rel", "del_rel", hs) for k, hs in C.RANGES.items()}
        for k in SHORT:
            rows.append(dict(set=s, label=SETS[s], test=k, **S.jkv(R, f[k])))
        for a, b in (("1-5", "impact"), ("6-10", "impact"), ("11-20", "6-10")):
            rows.append(dict(set=s, label=SETS[s], test="%s minus %s" % (a, b), **S.jkv(R, lambda r, a=a, b=b: f[a](r) - f[b](r))))
        W, p, G = S.jk_wald(R, [lambda r, a=a, b=b: f[a](r) - f[b](r) for a, b in (("1-5", "impact"), ("6-10", "1-5"), ("11-20", "6-10"))])
        rows.append(dict(set=s, label=SETS[s], test="constant", est=W, p=p, G=G))
    pd.DataFrame(rows).to_csv(C.p_res("th_timing.csv"), index=False)


def events(ndraw=4000):
    """Relative response after the foreign announcement minus what the unretaliated path lam_rel(0) implies over the same
    fixings. Averages: equal-weighted over announcements, and pooled (one slope over all announcements, weights = tariff
    dispersion). Placebo: the same tariff vectors on random non-announcement dates."""
    ph = pd.read_csv(C.p_res("tm_phases.csv"))
    ph = ph[ph["outcome"] == "adjusted"].sort_values("us").groupby("foreign").last().reset_index()
    P = pd.read_csv(C.p_res("tm_paths.csv"))
    l0 = P[(P["set"] == "fix") & (P["stat"] == "M2 lam_rel(0)")].set_index("h")["est"]
    tau = T._tau()
    rows = []
    for r in ph.itertuples():
        t = tau.loc[pd.Timestamp(r.us)]
        row = dict(us=r.us, foreign=r.foreign, who=r.who, boe=r.boe, lag=r.lag, disp=float(((t - t.mean()) ** 2).sum()), before=r.rel_pre)
        for nm, k in (("day", 1), ("post5", 5), ("post10", 10)):
            row[nm] = getattr(r, "rel_" + nm)
            row["bench_" + nm] = float(l0[r.lag - 1 + k] - l0[r.lag - 1])
            row["excess_" + nm] = row[nm] - row["bench_" + nm]
        rows.append(row)
    E = pd.DataFrame(rows)
    E.to_csv(C.p_res("th_events.csv"), index=False)
    L = T.levels(True)
    Lf = L[L.index.isin(T._fixing_days())].loc["2017-07-01":"2021-03-31"]
    bad = ADJ.AD.event_mask(Lf.index, [e for e in F.events(F.data()) if e in Lf.index], 1, 10)
    ok = np.where(~bad)[0]
    V = Lf.values
    rng = np.random.default_rng(11)
    out = []
    for grp, z in (("retaliated (3 dates)", E[E["boe"] == 1]), ("all separable (5 dates)", E)):
        tt = np.array([(tau.loc[pd.Timestamp(u)] - tau.loc[pd.Timestamp(u)].mean()).values for u in z["us"]])
        w = z["disp"].values
        for nm, k in (("day", 1), ("post5", 5), ("post10", 10)):
            cand = ok[ok + k < len(V)]
            dr = np.array([[tt[i] @ (V[s + k] - V[s]) / w[i] for i, s in enumerate(rng.choice(cand, len(z)))] for _ in range(ndraw)])
            for how, ww in (("equal", np.ones(len(z))), ("pooled", w)):
                m, x = np.average(z["excess_" + nm], weights=ww), np.average(dr, axis=1, weights=ww)
                out.append(dict(group=grp, weighting=how, segment=nm, n=len(z), raw=np.average(z[nm], weights=ww), excess=m,
                                placebo_sd=x.std(), p=float((np.abs(x - x.mean()) >= abs(m)).mean()),
                                n_positive=int((z["excess_" + nm] > 0).sum())))
    pd.DataFrame(out).to_csv(C.p_res("th_events_mean.csv"), index=False)


CCY = {"China": "CNY", "EU": "EUR", "Canada": "CAD", "Mexico": "MXN"}


def targets():
    """The sign of del_rel maps into lam_rel - lam_avg only if the retaliating partner is the relatively targeted one."""
    lg = pd.read_csv(C.p_res("tm_lags.csv"))
    tau = T._tau()
    who = "responder"
    rows = []
    for r in lg.itertuples():
        t = tau.loc[pd.Timestamp(r.date)]
        c = CCY[str(getattr(r, who)).split("/")[0].split(",")[0].strip()]
        rows.append(dict(date=r.date, who=getattr(r, who), tau_own=t[c], tau_bar=t.mean(), tau_rel=t[c] - t.mean(),
                         response=r.response_to_event, share_targeted=float((t.abs() > 1e-9).mean()),
                         aligned=bool((t[c] - t.mean()) * np.sign(t[c]) > 1e-9)))
    pd.DataFrame(rows).to_csv(C.p_res("th_targets.csv"), index=False)


def main():
    print("restrictions verified against the manuscript, max error %.1e" % verify())
    signs()
    timing()
    events()
    targets()


if __name__ == "__main__":
    main()
