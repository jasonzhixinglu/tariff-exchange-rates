"""Historical coefficients at country and bloc level (Table 1, Figure 1) and their application to three 2025 announcements
with N = 4 (U.S., majors, China, EM/commodity). The only quantity fitted to 2025 data is the news share q.

Inputs, unchanged: replicate tables of code/tariff_consolidated (country level, set 'base'), of fn_bloc.py (bloc level), the
announcement-level 2025 tariff vectors and the adjusted noon fixings. Writes data/tariff_final/results/*.csv.

Mapping. U.S. tariffs t_j, partner j's tariff on the U.S. s_j, n = N - 1 partners. Superposing the decomposition theorem for
each tariffing country with cross rates gives the USD appreciation against k
    nu_k = lam_avg tbar + lam_rel (t_k - tbar) - lam_rel sum_j s_j + s_k (lam_rel - lam_avg)/(N-1).
verify() compares this with a direct superposition and with eqs. retal-bilateral and retal-neer of paper/sections/tradewars.tex.
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fn_bloc as B  # noqa: E402  (puts the earlier folders on the path)
import cs_common as C  # noqa: E402
import cs_events as EV  # noqa: E402
import cs_results as S  # noqa: E402

DATA = os.path.join(C.ROOT, "data", "tariff_final")
RES, FIG = os.path.join(DATA, "results"), os.path.join(DATA, "figures")
# window = last noon fixing before the announcement -> first fixing after it (one-fixing windows, day-1 coefficients), or
# April 8 for Liberation Day (four fixings, days 1-5). h = 1 is the first horizon that lies after the news for every 2018-20
# announcement, because 21 of the 37 came after that day's noon fixing.
EPI = {"apr2": dict(title="April 2: Liberation Day", a="2025-04-02", b="2025-04-08", unit="U21_apr2_liberation", ref="1-5"),
       "apr9": dict(title="April 9: pause, China increase", a="2025-04-09", b="2025-04-10", unit="U28_apr9_pause", ref="day 1"),
       "may12": dict(title="May 12: US-China reduction", a="2025-05-09", b="2025-05-12", unit="U34_may12_geneva", ref="day 1")}
# Announced rates everywhere. The event database stores the May 12 U.S. cut net of exempted electronics (-89 pp); the announced
# cut is 145 -> 30, matched by China's 125 -> 10.
GENEVA = -115.0
REF = {"impact": [0], "day 1": [1], "1-5": C.RANGES["1-5"]}
SCEN = {"none": ("No retaliation", (0, 0, 0)), "broad": ("Broad retaliation", (1, 1, 1)), "selective": ("Selective retaliation", (1, 1, 0))}   # M, C, E
MEAS = ["eff", "ME", "MC", "CE"]                            # reported: effective, majors - EM, majors - China, China - EM
OUTC = MEAS + ["M", "C", "E"]
LEVELS = {"country": "country level (14 partners)", "bloc": "bloc level (3 blocs, 2017 import weights within)", "bloc_equal": "bloc level, equal weights within"}


def save(d, n):
    d.to_csv(os.path.join(RES, n), index=False)


# ----------------------------------------------------------------------------- mapping
def nu(t, s, la, lr):
    t, s = np.asarray(t, float), np.asarray(s, float)
    n = len(t)
    return la * t.mean() + lr * (t - t.mean()) - lr * s.sum() + s * (lr - la) / n


def verify():
    rng, worst = np.random.default_rng(5), 0.0
    for _ in range(300):
        n = int(rng.integers(2, 20))
        N = n + 1
        la, lr = rng.normal(size=2)
        t, s = rng.normal(size=n), rng.normal(size=n)

        def own(i, x):
            o = np.arange(N) != i
            v = np.zeros(N)
            v[o] = la * x[o].mean() + lr * (x[o] - x[o].mean())
            return v
        x = own(0, np.r_[0.0, t])
        for j in range(n):
            q = np.zeros(N)
            q[0] = s[j]
            v = own(j + 1, q)
            x = x + v - v[0]                               # e_{0k} = e_{jk} / e_{j0}
        worst = max(worst, np.abs(x[1:] - nu(t, s, la, lr)).max())
        g, e1 = rng.uniform(), np.eye(n)[0]                # manuscript: one target, proportional retaliation
        v = nu(e1, g * e1, la, lr)
        worst = max(worst, abs(v[0] - (1 - g) * (la + (N - 2) * lr) / n), abs(v[1] - (la - (1 + n * g) * lr) / n),
                    abs(v.mean() - (la / n - g * (la + N * (N - 2) * lr) / n ** 2)))
        worst = max(worst, np.abs(nu(t, t, la, lr) - (la - N * lr) * (t.mean() - t / n)).max())   # full matching: fixed pattern
    assert worst < 1e-10, worst
    return worst


# ----------------------------------------------------------------------------- 2018-20
_R = {}


def reps(level):
    if level not in _R:
        k = {"bloc": "trade", "bloc_equal": "equal"}.get(level)
        _R[level] = S.load("base") if level == "country" else S.Rep(*(pd.read_csv(os.path.join(B.INTER, "%s_bloc_%s.csv" % (x, k)), index_col=0) for x in ("rep", "boot")))
    return _R[level]


def part1():
    rows, tb = [], []
    for lv in LEVELS:
        R = reps(lv)
        for h in C.SHOW:
            f = S.stat_fns([h])
            for k in ("M2 lam_avg(0)", "M2 lam_avg(1)", "M2 lam_rel(0)", "M2 lam_rel(1)"):
                rows.append(dict(level=lv, h=h, stat=k[3:], **S.jkv(R, f[k])))
        for r, hs in dict(C.RANGES, **{"day 1": [1]}).items():
            f = S.stat_fns(hs)
            for k in ("M2 lam_avg(0)", "M2 lam_avg(1)", "M2 del_avg", "M2 lam_rel(0)", "M2 lam_rel(1)", "M2 del_rel", "M2 lam_avg(0) - lam_rel(0)"):
                tb.append(dict(level=lv, horizon=r, stat=k[3:], **S.jkv(R, f[k])))
    save(pd.DataFrame(rows), "paths_2018.csv")
    save(pd.DataFrame(tb), "table1.csv")


def lam(level, ref, table="rep"):
    """(lam_avg(0), lam_rel(0)) on [full sample, jackknife replicates] or on the loading-bootstrap draws."""
    r, f = getattr(reps(level), table), S.stat_fns(REF[ref])
    return np.column_stack([f["M2 lam_avg(0)"](r), f["M2 lam_rel(0)"](r)])


# ----------------------------------------------------------------------------- 2025
CCY = list(EV.daily_indices("2025", "base")[1].columns)
IC = CCY.index("CNY")
GRP = np.array([next(i for i, b in enumerate(B.BLOCS) if c in B.MEMBERS[b]) for c in CCY])


def tariffs(k):
    con = pd.read_csv(os.path.join(C.FOLLOWUP, "intermediate", "units_2025_content.csv")).set_index("unit_id")
    t = con.loc[EPI[k]["unit"], ["tau_" + c for c in CCY]].values.astype(float)
    if k == "may12":
        assert (np.delete(t, IC) == 0).all() and con.loc[EPI[k]["unit"], "s_CNY"] == GENEVA
        t[IC] = GENEVA
    return t


def observed(k, outcome="base"):
    e = EV.daily_indices("2025", outcome)[1]
    return (e.loc[EPI[k]["b"]] - e.loc[EPI[k]["a"]]).values


def measures(x):
    """(M, C, E) -> effective (equal bloc weights), M - E, M - C, C - E, M, C, E; last axis"""
    x = np.asarray(x, float)
    m, c, e = x[..., 0], x[..., 1], x[..., 2]
    return np.stack([x.mean(-1), m - e, m - c, c - e, m, c, e], -1)


def news_share(x, y):
    """constrained least squares over the three blocs: argmin_{q in [0,1]} sum_g (y_g - q x_g)^2, by row of x"""
    d = (x ** 2).sum(-1)
    return np.clip(np.divide((x * y).sum(-1), d, out=np.zeros_like(d), where=d > 1e-18), 0, 1)


def infer(rep, boot):
    """rep: [full, replicates], boot: draws (any trailing shape) -> estimate, s.e., 90% interval (as ri/cs jk_vec)"""
    r, G = rep[1:], len(rep) - 1
    se = np.sqrt((G - 1) / G * ((r - r.mean(0)) ** 2).sum(0) + boot.var(0, ddof=1))
    q = stats.t.ppf(0.95, G - 1)
    return rep[0], se, rep[0] - q * se, rep[0] + q * se


def draws(level, ref, n=20000):
    """normal draws of (lam_avg, lam_rel) with the jackknife + loadings covariance (check on the delete-one intervals of q)"""
    r, b = lam(level, ref), lam(level, ref, "boot")
    G = len(r) - 1
    d = r[1:] - r[1:].mean(0)
    return np.random.default_rng(7).multivariate_normal(r[0], (G - 1) / G * d.T @ d + np.cov(b, rowvar=False), size=n)


def predict(t, g, L):
    """(M, C, E) responses to t with retaliation g * t for every row (lam_avg, lam_rel) of L"""
    g = np.asarray(g, float)
    a, b = nu(t, g * t, 1.0, 0.0), nu(t, g * t, 0.0, 1.0)
    return L[:, :1] * a + L[:, 1:] * b


def application(level="bloc", outcome="base"):
    W = B.weights("equal" if level == "bloc_equal" else "trade", CCY)[CCY].values
    P, Q = [], []
    for k, p in EPI.items():
        t, y = W @ tariffs(k), W @ observed(k, outcome)
        L, Lb = lam(level, p["ref"]), lam(level, p["ref"], "boot")
        for sc, (_, g) in SCEN.items():
            x, xb = predict(t, g, L), predict(t, g, Lb)
            q, qb = news_share(x, y), news_share(xb, y)
            e, se, lo, hi = infer(q, qb)
            z = q[0] * x[0]
            qs = news_share(predict(t, g, draws(level, p["ref"])), y)
            uncon = float(x[0] @ y / (x[0] @ x[0]))
            Q.append(dict(event=k, scenario=sc, q=e, se=se, lo90=max(lo, 0), hi90=min(hi, 1), q_unconstrained=uncon, corner_replicates=float(np.mean((q[1:] == 0) | (q[1:] == 1))),
                          q_min=q[1:].min(), q_max=q[1:].max(), sim_zero=float((qs == 0).mean()), sim_one=float((qs == 1).mean()), ssr_full=float(((y - x[0]) ** 2).sum()), ssr=float(((y - z) ** 2).sum()), ss_obs=float(y @ y), uniform=float(y.sum() ** 2 / len(y) / (y @ y)),
                          explained=1 - float(((y - z) ** 2).sum() / (y @ y)),
                          explained_cross=1 - float(((y - z - (y - z).mean()) ** 2).sum() / ((y - y.mean()) ** 2).sum())))
            for kind, a, b in (("full news", x, xb), ("fitted q", q[:, None] * x, qb[:, None] * xb)):
                for o, m, s, l, u, ob in zip(OUTC, *infer(measures(a), measures(b)), measures(y)):
                    P.append(dict(event=k, scenario=sc, kind=kind, outcome=o, model=m, se=s, lo90=l, hi90=u, observed=ob))
    return pd.DataFrame(P), pd.DataFrame(Q)


def apply2025():
    W = {w: B.weights(w, CCY)[CCY].values for w in ("trade", "equal")}
    T, O = [], []
    for k in EPI:
        t = tariffs(k)
        for w in W:
            T.append(dict(event=k, weights=w, **dict(zip(B.BLOCS, W[w] @ t)), mean=(W[w] @ t).mean()))
            for oc, lab in (("base", "adjusted"), (None, "unadjusted")):
                O.append(dict(event=k, weights=w, outcome=lab, **dict(zip(OUTC, measures(W[w] @ observed(k, oc))))))
    save(pd.DataFrame(T), "tariffs_bloc.csv")
    save(pd.DataFrame(O), "observed.csv")
    # both weightings, adjusted and unadjusted 2025 movements; q is always fitted to the three bilateral bloc responses
    runs = [((w, lab), application(lv, oc)) for w, lv in (("trade", "bloc"), ("equal", "bloc_equal")) for oc, lab in (("base", "adjusted"), (None, "unadjusted"))]
    for i, n in enumerate(("predictions.csv", "news_share.csv")):
        save(pd.concat([r[i].assign(weights=w, observed_data=lab) for (w, lab), r in runs], ignore_index=True), n)
    # country-level predictions (N = 15, equal weights as in the country-level estimation), averaged within blocs afterwards
    rows = []
    for k, p in EPI.items():
        t, y = tariffs(k), observed(k)
        L, Lb = lam("country", p["ref"]), lam("country", p["ref"], "boot")
        for sc, (_, g) in SCEN.items():
            f = lambda l: predict(t, np.asarray(g)[GRP], l) @ W["equal"].T  # noqa: E731
            for o, m, s, l, u, ob in zip(OUTC[1:], *(z[1:] for z in infer(measures(f(L)), measures(f(Lb)))), measures(W["equal"] @ y)[1:]):
                rows.append(dict(event=k, scenario=sc, outcome=o, model=m, se=s, lo90=l, hi90=u, observed=ob))
    save(pd.DataFrame(rows), "predictions_country.csv")
    rc = []
    for lv in LEVELS:
        for ref in REF:
            (a, r), se, _, _ = infer(lam(lv, ref), lam(lv, ref, "boot"))
            rc.append(dict(level=lv, ref=ref, lam_avg=a, se_avg=se[0], lam_rel=r, se_rel=se[1]))
    save(pd.DataFrame(rc), "reference_coefficients.csv")


def main():
    os.makedirs(RES, exist_ok=True)
    os.makedirs(FIG, exist_ok=True)
    print("mapping verified, max error %.1e" % verify())
    part1()
    apply2025()


if __name__ == "__main__":
    main()
