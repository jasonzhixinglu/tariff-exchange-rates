"""Robustness of the bloc-level results (online supplement) and pooled fit measures for 2025 (main text).

Variants, each changing one element of the baseline and nothing else:
  base     trade-weighted blocs, financially adjusted, announcement-day dating (the paper's baseline)
  equal    equal weights within blocs (historical estimates, 2025 tariffs and 2025 exchange rates)
  unadj    no financial adjustment (historical outcomes and 2025 exchange rates); no loading bootstrap
  fix      news dated to the first noon fixing after the announcement (code/tariff_consolidated set 'fix'); h = 0 is then
           the first fixing after the news, so the reference horizons shift back by one day: h = 0 for the one-fixing
           windows and h = 0-4 for April 2
  ref1     baseline, but April 2 uses the day-1 instead of the days 1-5 coefficients
The 2025 news shares, scenarios and event windows are the baseline ones throughout.

Fit: 1 - sum of squared prediction errors / sum of squared observed movements, i.e. relative to predicting no movement.
  aggregate   effective dollar, three events
  cross       bloc deviations from the effective dollar (equal to the fit of the three pairwise differentials, so the
              differentials are not counted twice)
  bilateral   the nine bloc rates; its error sum is 3 x aggregate + cross
Writes data/tariff_final/results/{fit,robust_coef,robust_2025,robust_fit}.csv and, for the new variants,
data/tariff_final/intermediate/{rep,boot}_bloc_trade_{unadj,fix}.csv.
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fn_bloc as B  # noqa: E402
import fn_calib as K  # noqa: E402
import cs_common as C  # noqa: E402
import cs_estimate as E  # noqa: E402
import cs_results as S  # noqa: E402
import ri_models as M  # noqa: E402

NEWSETS = {"unadj": "unadj", "fix": "fix"}          # variant -> set of code/tariff_consolidated
_S = {}


def setup(name):
    if name not in _S:
        o = E.context(name)
        W = B.weights("trade", list(o["D"].ccy))
        X = B.aggregate(o["D"], W)
        P = E.ADJ.phi(o["variant"]) if o["variant"] else 0.0
        _S[name] = (o, W, B.Ctx(X, o["ctx"].rows, o["ctx"].events), B.outcome(o, X, W, P))
    return _S[name]


def task(a):
    name, h = a
    _, _, c, Dy = setup(name)
    return pd.concat([M.replicates(c, m, (k,), [h], Dy, "event") for m, k in E.FULL], axis=1)


def task_boot(b):
    o, W, c, _ = setup("fix")
    Dy, v = B.outcome(o, c.D, W, E.ADJ.phi(o["variant"], boot=b)), {}
    for m, k in E.FULL:
        for h in C.HS:
            f, n = M.fit(c, m, k, h, c.rows, Dy)
            v.update({"%s_%s|%d|%s" % (m, k, h, x): f["b"][i] for i, x in enumerate(f["names"][:n])})
    return pd.Series(v, name="b%d" % b)


def estimate():
    t0 = time.time()
    with mp.Pool(min(30, os.cpu_count() or 4)) as p:
        for v, name in NEWSETS.items():
            pd.concat(p.map(task, [(name, h) for h in C.HS], chunksize=1), axis=1).to_csv(os.path.join(B.INTER, "rep_bloc_trade_%s.csv" % v))
        pd.DataFrame(p.map(task_boot, range(E.B_DRAWS), chunksize=1)).to_csv(os.path.join(B.INTER, "boot_bloc_trade_fix.csv"))
    print("robustness estimation done in %.0fs" % (time.time() - t0))


# ----------------------------------------------------------------------------- results
def rep(v):
    f = {"base": "trade", "ref1": "trade", "equal": "equal", "unadj": "trade_unadj", "fix": "trade_fix"}[v]
    b = os.path.join(B.INTER, "boot_bloc_%s.csv" % f)
    return S.Rep(pd.read_csv(os.path.join(B.INTER, "rep_bloc_%s.csv" % f), index_col=0), pd.read_csv(b, index_col=0) if os.path.exists(b) else None)


SHIFT = {"day 1": [0], "1-5": [0, 1, 2, 3, 4]}


def lam(R, ref, shift=False):
    f = S.stat_fns((SHIFT if shift else K.REF)[ref])
    L = lambda t: np.column_stack([f["M2 lam_avg(0)"](t), f["M2 lam_rel(0)"](t)])  # noqa: E731
    return L(R.rep), (L(R.boot) if R.boot is not None else None)


def infer(x, xb):
    if xb is None:                                     # no loading bootstrap: jackknife only
        xb = np.repeat(x[:1], 3, axis=0)
    return K.infer(x, xb)


def fit(O, P):
    """O, P: events x (M, C, E)"""
    f = lambda o, q: 1 - ((o - q) ** 2).sum() / (o ** 2).sum()  # noqa: E731
    oe, pe = O.mean(1), P.mean(1)
    od, pd_ = O - oe[:, None], P - pe[:, None]
    pairs = [(0, 2), (0, 1), (1, 2)]
    po, pp = (np.stack([X[:, a] - X[:, b] for a, b in pairs], 1) for X in (O, P))
    assert abs(f(od, pd_) - f(po, pp)) < 1e-12
    assert abs(((O - P) ** 2).sum() - 3 * ((oe - pe) ** 2).sum() - ((od - pd_) ** 2).sum()) < 1e-10
    return dict(aggregate=f(oe, pe), cross=f(od, pd_), bilateral=f(O, P))


def results():
    CO, PR, FT = [], [], []
    for v in ("base", "equal", "unadj", "fix", "ref1"):
        R = rep(v)
        if v != "ref1":
            for ref, hs in (SHIFT if v == "fix" else K.REF).items():
                fs = S.stat_fns(hs)
                for st in ("lam_avg(0)", "lam_avg(1)", "del_avg", "lam_rel(0)", "lam_rel(1)", "del_rel"):
                    j = S.jkv(R, fs["M2 " + st])
                    CO.append(dict(variant=v, ref=ref, stat=st, est=j["est"], se=j["se"], p=j["p"]))
        W = B.weights("equal" if v == "equal" else "trade", K.CCY)[K.CCY].values
        Os, Ps = {}, {sc: [] for sc in K.SCEN}
        for k, p in K.EPI.items():
            t, y, q = W @ K.tariffs(k), W @ K.observed(k, None if v == "unadj" else "base"), K.NEWS[k]["q"]
            Os[k] = y
            L, Lb = lam(R, "day 1" if v == "ref1" else p["ref"], shift=v == "fix")
            for sc, (_, g) in K.SCEN.items():
                x = q * K.predict(t, g, L)
                xb = q * K.predict(t, g, Lb) if Lb is not None else None
                Ps[sc].append(x[0])
                for o, m, s, lo, hi, ob in zip(K.OUTC, *infer(K.measures(x), K.measures(xb) if xb is not None else None), K.measures(y)):
                    PR.append(dict(variant=v, event=k, scenario=sc, outcome=o, observed=ob, model=m, se=s, lo90=lo, hi90=hi))
        O = np.array([Os[k] for k in K.EPI])
        for sc in K.SCEN:
            FT.append(dict(variant=v, scenario=sc, **fit(O, np.array(Ps[sc]))))
    CO, PR, FT = pd.DataFrame(CO), pd.DataFrame(PR), pd.DataFrame(FT)
    base = pd.read_csv(os.path.join(K.RES, "predictions.csv"))
    b = PR[PR["variant"] == "base"].drop(columns="variant").merge(base, on=["event", "scenario", "outcome"], suffixes=("", "_b"))
    assert len(b) == len(base) and all(np.abs(b[c] - b[c + "_b"]).max() < 1e-12 for c in ("observed", "model", "se", "lo90", "hi90"))
    K.save(CO, "robust_coef.csv")
    K.save(PR, "robust_2025.csv")
    K.save(FT, "robust_fit.csv")
    K.save(FT[FT["variant"] == "base"].drop(columns="variant"), "fit.csv")
    print(FT.round(3).to_string())


if __name__ == "__main__":
    if not all(os.path.exists(os.path.join(B.INTER, "rep_bloc_trade_%s.csv" % v)) for v in NEWSETS) or "estimate" in sys.argv:
        estimate()
    results()
