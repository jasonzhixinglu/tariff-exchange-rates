"""Shared paths, data loaders and the jackknife replicate machinery for the follow-up analysis.

Reuses the panel exercise (code/tariff_panel) and the replication databases (code/tariff_shocks)
without modifying either. All outputs go to data/tariff_followup/.
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_panel"))
import panel_paths  # noqa: E402,F401  (puts code/tariff_shocks on sys.path)
import analysis as A  # noqa: E402
import build_shocks as B  # noqa: E402
import fetch_fx  # noqa: E402
import lp_panel as LP  # noqa: E402
import panel_data as PD  # noqa: E402

DATA = os.path.join(ROOT, "data", "tariff_followup")
INPUTS = os.path.join(DATA, "inputs")
RAW = os.path.join(DATA, "raw")
INTER = os.path.join(DATA, "intermediate")
RESULTS = os.path.join(DATA, "results")
FIGURES = os.path.join(DATA, "figures")
for _d in (INPUTS, RAW, INTER, RESULTS, FIGURES):
    os.makedirs(_d, exist_ok=True)

N1 = 14            # number of partner currencies (N - 1 in the theory)
H = list(range(0, 11)) + [15, 20]
H_MAIN = list(range(0, 11))
LATE = list(range(5, 11))  # "late" window for the dynamics contrast

PANELS = {
    "corrected": (B.CONFIGS["corrected"], {}),
    "author": (B.CONFIGS["author"], {}),
    "corrected_news": (B.CONFIGS["corrected"], dict(news=True)),
}

_cache = {}


def panel(name):
    if name not in _cache:
        cfg, kw = PANELS[name]
        _cache[name] = PD.build(cfg, **kw)
    return _cache[name]


def fx():
    if "fx" not in _cache:
        _cache["fx"] = fetch_fx.load()
    return _cache["fx"]


def data(name="corrected", weights="equal", sample="2018-2020", drop_dates=()):
    P = panel(name)
    w = "equal"
    if weights == "trade":
        w = A.trade_weights(list(P["tau"].columns))
    return LP.Data(P, fx(), samples=(sample,), weights=w, drop_dates=drop_dates)


# ----------------------------------------------------------------------------- specifications
def spec_regs(D, spec):
    """Returns (data object, regressor list, FE) for a follow-up specification.

    Q_*: quantitative retaliation dated on its own announcement day (s_con), the baseline.
    Qa_*: the same with retaliation attributed to the U.S. event it answers (s_att).
    B_*: binary retaliation indicator R (previous report's joint model).
    T_joint: theory-restricted two-parameter model with s_con.
    *_joint: currency x episode FE panel; *_avg: panel NEER regression; *_rel: date FE panel.
    """
    s = "s_att" if spec.startswith("Qa_") else "s_con"
    tb, tt, sb, st, S, R = A.parts(D, s)
    if spec in ("Q_joint", "Qa_joint"):
        return D, [("lam_avg", tb), ("lam_rel", tt), ("kap_avg", sb), ("kap_rel", st)], "unit"
    if spec in ("Q_avg", "Qa_avg"):
        return A.AvgData(D), [("lam_avg", tb), ("kap_avg", sb)], "unit"
    if spec in ("Q_rel", "Qa_rel"):
        return D, [("lam_rel", tt), ("kap_rel", st)], "twoway"
    if spec == "B_joint":
        return D, A.regs(D, "joint", s), "unit"
    if spec == "B_avg":
        return A.AvgData(D), [(n, x[:, :1]) for n, x in A.regs(D, "avg", s)], "unit"
    if spec == "B_rel":
        return D, A.regs(D, "rel", s), "twoway"
    if spec == "N_joint":  # no retaliation control
        return D, [("lam_avg", tb), ("lam_rel", tt)], "unit"
    if spec == "T_joint":
        return D, [("lam_avg", tb - S / N1), ("lam_rel", tt + S / N1 - N1 * sb)], "unit"
    raise ValueError(spec)


def events(D, s="s_con"):
    """Jackknife clusters: U.S. event days plus days with a foreign tariff announcement."""
    return A.events_of(D, s)


def replicate_table(D, specs, hs, s="s_con"):
    """Wide table of full-sample estimates (row 'none') and delete-one-event replicates.
    Columns are 'spec|h|coef'. Also returns Driscoll-Kraay s.e. for the full sample."""
    ev = events(D, s)
    cols, dk = {}, {}
    for spec in specs:
        for h in hs:
            Dx, regs, fe = spec_regs(D, spec)
            f = LP.fit(Dx, regs, h, fe)
            se = np.sqrt(np.diag(f["V"]))
            vals = [f["b"]]
            for g in ev:
                r = D.ok & (D.dates != g)
                vals.append(LP.fit(Dx, regs, h, fe, rows=r)["b"])
            vals = np.array(vals)
            for i, n in enumerate(f["names"]):
                key = "%s|%d|%s" % (spec, h, n)
                cols[key] = vals[:, i]
                dk[key] = se[i]
    idx = ["none"] + [g.date().isoformat() for g in ev]
    return pd.DataFrame(cols, index=pd.Index(idx, name="dropped")), pd.Series(dk)


def jk(rep, fn):
    """Apply a statistic fn(row) -> float to the full-sample row and every replicate.
    Returns (estimate, jackknife s.e., G, replicate values)."""
    full = float(fn(rep.loc["none"]))
    r = rep.drop(index="none")
    v = np.array([fn(row) for _, row in r.iterrows()], dtype=float)
    G = len(v)
    se = float(np.sqrt((G - 1) / G * ((v - v.mean()) ** 2).sum()))
    return full, se, G, v


def tstats(est, se, G, alt="two"):
    t = est / se if se > 0 else np.nan
    if alt == "two":
        p = 2 * (1 - stats.t.cdf(abs(t), G - 1))
    elif alt == "greater":
        p = 1 - stats.t.cdf(t, G - 1)
    else:
        p = stats.t.cdf(t, G - 1)
    return t, p


def ci(est, se, G, level=0.90):
    q = stats.t.ppf(0.5 + level / 2, G - 1)
    return est - q * se, est + q * se


def jk_wald(rep, fns):
    """Joint test of several statistics = 0 using the jackknife covariance; F(q, G-1)."""
    full = np.array([fn(rep.loc["none"]) for fn in fns], dtype=float)
    r = rep.drop(index="none")
    M = np.array([[fn(row) for fn in fns] for _, row in r.iterrows()], dtype=float)
    G, q = M.shape[0], len(fns)
    dv = M - M.mean(axis=0)
    V = (G - 1) / G * dv.T @ dv
    W = float(full @ np.linalg.pinv(V) @ full)
    F = W / q
    return F, float(1 - stats.f.cdf(F, q, G - 1)), G


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


# ----------------------------------------------------------------------------- theory
def theory_kappa(lam_avg, lam_rel, n1=N1):
    """Symmetric linear retaliation (paper eqs. retal-bilateral / retal-neer, e-units):
    kappa_rel = (lam_rel - lam_avg)/(N-1); kappa_avg = -(N-1) lam_rel + (lam_rel - lam_avg)/(N-1)."""
    return (-n1 * lam_rel + (lam_rel - lam_avg) / n1, (lam_rel - lam_avg) / n1)


def single_partner(lam_avg, lam_rel, kap_avg=0.0, kap_rel=0.0, tau=0.0, s=0.0, n1=N1):
    """USD responses to a tariff tau on ONE partner k and retaliation s by k (all others zero),
    with equal weights. Returns (vs k, vs each bystander, equal-weighted NEER)."""
    tb, sb = tau / n1, s / n1
    tt_k, tt_o = tau - tb, -tb
    st_k, st_o = s - sb, -sb
    ebar = lam_avg * tb + kap_avg * sb
    e_k = ebar + lam_rel * tt_k + kap_rel * st_k
    e_o = ebar + lam_rel * tt_o + kap_rel * st_o
    return e_k, e_o, ebar
