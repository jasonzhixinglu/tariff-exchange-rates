"""Bloc-level 2018-20 local projections: the 14 partners aggregated into majors, China and EM/commodity (N = 4 with the U.S.).

Same regressions, sample, events, financial adjustment, announcement-day dating, horizons and inference as set 'base' of
code/tariff_consolidated (estimator ri_models, unchanged); only the cross-section differs. Within a bloc tariffs and 100 x log
exchange rates are averaged with fixed weights; across blocs the weights are equal.
  trade   within-bloc weights = shares in U.S. goods imports, calendar year 2017 (EUR: EU27). Imports only: the project data
          contain no U.S. exports for all partners, and tariff changes are measured relative to imports.
  equal   equal weights within blocs (robustness)
Financial adjustment: each currency is adjusted with its own loadings and then aggregated; own-lag controls use unadjusted
bloc rates, as in the country-level panel.
check() runs the same code path with 14 one-country blocs and compares it with the stored country-level replicates.
Outputs (data/tariff_final/intermediate/): rep_bloc_<w>.csv (full sample + delete-one-event), boot_bloc_<w>.csv (loadings).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_consolidated"))
import cs_common as C  # noqa: E402
import cs_estimate as E  # noqa: E402
import ri_models as M  # noqa: E402
from cs_common import A, F  # noqa: E402

INTER = os.path.join(ROOT, "data", "tariff_final", "intermediate")
BLOCS = ["M", "C", "E"]
MEMBERS = {"M": C.MAJORS, "C": ["CNY"], "E": C.EMCOM}


def weights(kind, ccy):
    """blocs x currencies, rows sum to one"""
    if kind == "single":
        return pd.DataFrame(np.eye(len(ccy)), index=ccy, columns=ccy)
    v = A.trade_weights(ccy)["2018-2020"] if kind == "trade" else pd.Series(1.0, index=ccy)      # 12 months to December 2017
    W = pd.DataFrame(0.0, index=BLOCS, columns=ccy)
    for b, m in MEMBERS.items():
        W.loc[b, m] = v[m] / v[m].sum()
    assert np.allclose(W.sum(axis=1), 1) and np.allclose((W > 0).sum(axis=0), 1)
    return W


class Ctx:
    """What ri_models.fit needs, for the aggregated panel."""

    def __init__(self, D, rows, events):
        self.D, self.rows, self.events, self.n1 = D, rows, events, len(D.ccy)
        self.tb, self.tt, self.R = D.avg(D.tau)[:, None], D.dev(D.tau), D.R[:, None]
        self.g = np.zeros_like(self.tb)


def aggregate(D, W):
    X = copy.copy(D)
    w = W[list(D.ccy)].values
    X.ccy = list(W.index)
    X.L, X.tau, X.s_con, X.s_att = (getattr(D, k) @ w.T for k in ("L", "tau", "s_con", "s_att"))
    X.w = np.full((len(D.dates), len(W)), 1.0 / len(W))
    return X


def outcome(o, X, W, P):
    """adjusted outcome, unadjusted own lags"""
    return E.ADJ.AD.outcome_data(X, (o["D"].L - P) @ W[list(o["D"].ccy)].values.T)


_S = {}


def setup(kind):
    if kind not in _S:
        o = E.context("base")
        W = weights(kind, list(o["D"].ccy))
        X = aggregate(o["D"], W)
        _S[kind] = (o, W, Ctx(X, o["ctx"].rows, o["ctx"].events), outcome(o, X, W, E.ADJ.phi("base")))
    return _S[kind]


def task(a):
    kind, h = a
    _, _, c, Dy = setup(kind)
    return pd.concat([M.replicates(c, m, (k,), [h], Dy, "event") for m, k in E.FULL], axis=1)


def task_boot(a):
    b, kinds = a
    P, out = E.ADJ.phi("base", boot=b), {}
    for kind in kinds:
        o, W, c, _ = setup(kind)
        Dy, v = outcome(o, c.D, W, P), {}
        for m, k in E.FULL:
            for h in C.HS:
                f, n = M.fit(c, m, k, h, c.rows, Dy)
                v.update({"%s_%s|%d|%s" % (m, k, h, x): f["b"][i] for i, x in enumerate(f["names"][:n])})
        out[kind] = pd.Series(v, name="b%d" % b)
    return out


def check():
    ref = pd.read_csv(C.p_int("rep_base_event.csv"), index_col=0)
    d = max(float((task(("single", h)) - ref[task(("single", h)).columns]).abs().values.max()) for h in (0, 1, 5))
    assert d < 1e-8, d
    return d


def main():
    os.makedirs(INTER, exist_ok=True)
    print("14 one-country blocs vs stored country-level replicates: max difference %.1e" % check())
    kinds, t0 = ("trade", "equal"), time.time()
    with mp.Pool(min(30, os.cpu_count() or 4)) as p:
        for k in kinds:
            pd.concat(p.map(task, [(k, h) for h in C.HS], chunksize=1), axis=1).to_csv(os.path.join(INTER, "rep_bloc_%s.csv" % k))
        bs = p.map(task_boot, [(b, kinds) for b in range(E.B_DRAWS)], chunksize=1)
    for k in kinds:
        pd.DataFrame([b[k] for b in bs]).to_csv(os.path.join(INTER, "boot_bloc_%s.csv" % k))
        setup(k)[1].rename_axis("bloc").to_csv(os.path.join(INTER, "weights_%s.csv" % k))
    print("bloc estimation done in %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
