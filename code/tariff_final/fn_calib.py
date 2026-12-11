"""Bloc-level historical coefficients (Figure 1) and their application to three 2025 announcements with N = 4 (U.S., majors,
China, EM/commodity). The announced tariff changes are scaled by a fixed news share per event, motivated by outside sources and
identical across retaliation scenarios. No exchange rate movement enters the calibration.

Inputs, unchanged: replicate tables of fn_bloc.py (within-bloc weights: 2017 U.S. import shares), the announcement-level 2025
tariff vectors and the adjusted noon fixings. Writes data/tariff_final/results/*.csv.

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
REF = {"day 1": [1], "1-5": C.RANGES["1-5"]}
# News share = unexpected / announced change. from_ = rate before, to = announced rate, exp = range of expected rates (percent).
# apr2: J.P. Morgan, 4 April 2025 (effective U.S. tariff rate); may12: ING, 12 May 2025 (U.S. tariff on China);
# apr9: Polymarket newsletter, 8 April 2025: 25% probability of a pause, binary pause/no-pause model -> 1 - 0.25.
NEWS = {"apr2": dict(q=0.50, from_=5.4, to=25.0, exp=(12.6, 22.5)), "apr9": dict(q=0.75, prob=0.25), "may12": dict(q=0.25, from_=145.0, to=30.0, exp=(50.0, 60.0))}
SCEN = {"none": ("No retaliation", (0, 0, 0)), "broad": ("Broad retaliation", (1, 1, 1)), "selective": ("Selective retaliation", (1, 1, 0))}   # M, C, E
MEAS = ["eff", "ME", "MC", "CE"]                            # reported: effective, majors - EM, majors - China, China - EM
OUTC = MEAS + ["M", "C", "E"]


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
REP = S.Rep(*(pd.read_csv(os.path.join(B.INTER, "%s_bloc_trade.csv" % x), index_col=0) for x in ("rep", "boot")))


def part1():
    rows = []
    for h in C.HS:  # every business day 0-60; the paper shows 0-20 and the appendix 0-60
        f = S.stat_fns([h])
        for k in ("M2 lam_avg(0)", "M2 lam_avg(1)", "M2 lam_rel(0)", "M2 lam_rel(1)"):
            rows.append(dict(h=h, stat=k[3:], **S.jkv(REP, f[k])))
    save(pd.DataFrame(rows), "paths_2018.csv")


def lam(ref, table="rep"):
    """(lam_avg(0), lam_rel(0)) on [full sample, jackknife replicates] or on the loading-bootstrap draws."""
    r, f = getattr(REP, table), S.stat_fns(REF[ref])
    return np.column_stack([f["M2 lam_avg(0)"](r), f["M2 lam_rel(0)"](r)])


# ----------------------------------------------------------------------------- 2025
CCY = list(EV.daily_indices("2025", "base")[1].columns)
IC = CCY.index("CNY")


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


def implied(k):
    """(low, midpoint, high) news share implied by the source"""
    z = NEWS[k]
    if "prob" in z:
        return (1 - z["prob"],) * 3
    f = [(z["to"] - x) / (z["to"] - z["from_"]) for x in (z["exp"][0], sum(z["exp"]) / 2, z["exp"][1])]
    return min(f), f[1], max(f)


def infer(rep, boot):
    """rep: [full, replicates], boot: draws (any trailing shape) -> estimate, s.e., 90% interval (as ri/cs jk_vec)"""
    r, G = rep[1:], len(rep) - 1
    se = np.sqrt((G - 1) / G * ((r - r.mean(0)) ** 2).sum(0) + boot.var(0, ddof=1))
    q = stats.t.ppf(0.95, G - 1)
    return rep[0], se, rep[0] - q * se, rep[0] + q * se


def predict(t, g, L):
    """(M, C, E) responses to t with retaliation g * t for every row (lam_avg, lam_rel) of L"""
    g = np.asarray(g, float)
    a, b = nu(t, g * t, 1.0, 0.0), nu(t, g * t, 0.0, 1.0)
    return L[:, :1] * a + L[:, 1:] * b


def apply2025():
    W = B.weights("trade", CCY)[CCY].values
    T, P, Q = [], [], []
    for k, p in EPI.items():
        t, y, raw, q = W @ tariffs(k), W @ observed(k), W @ observed(k, None), NEWS[k]["q"]
        T.append(dict(event=k, **dict(zip(B.BLOCS, t)), mean=t.mean()))
        Q.append(dict(event=k, q=q, **dict(zip(("implied_low", "implied_mid", "implied_high"), implied(k)))))
        L, Lb = lam(p["ref"]), lam(p["ref"], "boot")
        for sc, (_, g) in SCEN.items():
            x, xb = q * predict(t, g, L), q * predict(t, g, Lb)
            for o, m, s, l, u, ob, r in zip(OUTC, *infer(measures(x), measures(xb)), measures(y), measures(raw)):
                P.append(dict(event=k, scenario=sc, outcome=o, observed=ob, observed_unadjusted=r, model=m, se=s, lo90=l, hi90=u))
    save(pd.DataFrame(T), "tariffs_bloc.csv")
    save(pd.DataFrame(P), "predictions.csv")
    save(pd.DataFrame(Q), "news_share.csv")
    rc = []
    for ref in REF:
        (a, r), se, _, _ = infer(lam(ref), lam(ref, "boot"))
        rc.append(dict(ref=ref, lam_avg=a, se_avg=se[0], lam_rel=r, se_rel=se[1]))
    save(pd.DataFrame(rc), "reference_coefficients.csv")


def main():
    os.makedirs(RES, exist_ok=True)
    os.makedirs(FIG, exist_ok=True)
    print("mapping verified, max error %.1e" % verify())
    part1()
    apply2025()


if __name__ == "__main__":
    main()
