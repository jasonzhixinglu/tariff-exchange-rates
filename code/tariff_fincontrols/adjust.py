"""Specification D: financially adjusted exchange-rate responses (an accounting decomposition).

Step 1, normal comovement, per currency j on ordinary trading days (tariff-event windows excluded):
    de_{j,t} = a_j + sum_{l=0,1} [ b2_{jl} dx2_{j,t-l} + b10_{jl} dx10_{j,t-l} + f_{jl} dVIX_{t-l} + p_{jl} r^SP_{t-l} ] + e_{j,t}
  de = noon-to-noon change of 100 log(foreign per USD); dx_m = daily change (close to close) of the
  bilateral differential d_j^(m) = y_US^(m) - y_j^(m) when j has a yield source, otherwise of the U.S.
  yield y_US^(m) alone (stated, never imputed). The lag l = 1 term handles the timing mismatch: the noon
  FX window (t-1 12:00, t 12:00] straddles the U.S. close of t-1 (VIX, S&P 500, Treasuries) and
  closes before the U.S. close of t.
  Baseline training sample: business days 2014-02-03..2021-12-31, excluding [g-1, g+10] around every
  2018-20 tariff event g, excluding U.S. holidays (FX carried forward). Tariff-event outcomes are never
  used to choose variables or loadings.
Step 2, cumulate the fitted financial component over the LP window,
    Phi_j(t) = sum_l beta_jl' X_j(t-l)  (levels),   fin_{j,t,h} = Phi_j(t+h) - Phi_j(t-1),
  and split the LP outcome: e_{j,t+h}-e_{j,t-1} = fin_{j,t,h} + adj_{j,t,h}. Both components are
  regressed on the identical regressors and sample as specification A, so the coefficients add up
  exactly.
Step 3, inference: event jackknife for the LP (loadings fixed) plus a moving-block bootstrap (blocks of
  10 days, joint across currencies) of the loadings, propagated through the LP holding the events fixed;
  the two variance components are added (the training days exclude the event windows).

Outputs: results/D_loadings.csv, D_fit.csv (in-sample and out-of-sample R2), rep_D*.csv, boot_D.csv
"""
import copy
import sys

import numpy as np
import pandas as pd

import fc_common as C
import fin_data as FD
import lp_fc as L
from fc_common import F

B_DRAWS = 300
BLOCK = 10
FACT = ["x2", "x10", "vix", "spx"]


def factor_levels(fin, cov):
    """Level series X_j for each currency: dict ccy -> DataFrame (x2, x10, vix, spx) on fin's calendar."""
    out = {}
    for c in C.CCY:
        if c in cov:
            x2, x10 = fin["us2"] - fin["y2_" + c], fin["us10"] - fin["y10_" + c]
        else:
            x2, x10 = fin["us2"], fin["us10"]
        out[c] = pd.DataFrame({"x2": x2, "x10": x10, "vix": fin["vix"], "spx": fin["spx"]})
    return out


def design(Xc, lags=(0, 1)):
    dX = Xc.diff()
    cols = {}
    for l in lags:
        for k in FACT:
            cols["%s_l%d" % (k, l)] = dX[k].shift(l)
    return pd.DataFrame(cols)


def event_mask(index, events, pre=1, post=10):
    """True on days inside [g-pre, g+post] business days of any event."""
    m = np.zeros(len(index), bool)
    pos = index.get_indexer(pd.DatetimeIndex(events))
    for p in pos[pos >= 0]:
        m[max(p - pre, 0):p + post + 1] = True
    return m


def train_days(fin, events, start="2014-02-03", end="2021-12-31", pre=1, post=10, exclude=()):
    idx = fin.index
    ok = (idx >= start) & (idx <= end)
    if post >= 0:
        ok &= ~event_mask(idx, events, pre, post)
    for a, b in exclude:
        ok &= ~((idx >= a) & (idx <= b))
    # U.S. holidays: H.10 carried forward (no fixing)
    raw = pd.read_csv(C.os.path.join(C.RAW, "fred_DEXJPUS.csv"), na_values=".")
    fixed = pd.to_datetime(raw.dropna().iloc[:, 0])
    ok &= idx.isin(fixed)
    return pd.Series(ok, index=idx)


def fit_loadings(fin, cov, days, lags=(0, 1)):
    """OLS per currency. Returns DataFrame (ccy x regressors) of slopes and dict of designs."""
    Xl = factor_levels(fin, cov)
    B, designs = {}, {}
    for c in C.CCY:
        Z = design(Xl[c], lags)
        y = fin["e_" + c].diff()
        m = days.values & Z.notna().all(1).values & y.notna().values
        Zm = np.column_stack([np.ones(m.sum()), Z.values[m]])
        b, *_ = np.linalg.lstsq(Zm, y.values[m], rcond=None)
        B[c] = pd.Series(b[1:], index=Z.columns)
        designs[c] = (Z, y)
    return pd.DataFrame(B).T, designs


def r2_table(fin, cov, Bt, days, label, lags=(0, 1)):
    """R2 of the fitted financial component on `days`, per currency, for the NEER and the relative part."""
    Xl = factor_levels(fin, cov)
    fit, act = {}, {}
    for c in C.CCY:
        Z = design(Xl[c], lags)
        fit[c] = Z.values @ Bt.loc[c, Z.columns].values
        act[c] = fin["e_" + c].diff().values
    fit, act = pd.DataFrame(fit, index=fin.index), pd.DataFrame(act, index=fin.index)
    m = days.values & fit.notna().all(1).values & act.notna().all(1).values
    fit, act = fit[m], act[m]
    rows = []

    def r2(a, f):
        a = a - a.mean()
        f = f - f.mean()
        return float(1 - ((a - f) ** 2).sum() / (a ** 2).sum())
    for c in C.CCY:
        rows.append(dict(sample=label, series=c, r2=r2(act[c].values, fit[c].values), n=int(m.sum())))
    rows.append(dict(sample=label, series="NEER (avg)", r2=r2(act.mean(1).values, fit.mean(1).values), n=int(m.sum())))
    ar, fr = act.sub(act.mean(1), axis=0), fit.sub(fit.mean(1), axis=0)
    rows.append(dict(sample=label, series="relative (pooled)", r2=r2(ar.values.ravel(), fr.values.ravel()), n=int(m.sum())))
    return rows


def phi_matrix(fin, cov, Bt, cal, lags=(0, 1)):
    """Phi_j(t) = sum_l beta_jl' X_j(t-l) on the FX calendar (cal x J, ordered as C.CCY)."""
    Xl = factor_levels(fin, cov)
    out = np.full((len(cal), len(C.CCY)), np.nan)
    for i, c in enumerate(C.CCY):
        X = Xl[c].reindex(cal)
        acc = np.zeros(len(cal))
        for l in lags:
            for k in FACT:
                acc = acc + Bt.loc[c, "%s_l%d" % (k, l)] * X[k].shift(l).values
        out[:, i] = acc
    return out


def outcome_data(D, Lnew):
    """Copy of D whose outcome uses Lnew but whose own-lag controls stay those of the original rates."""
    Dy = copy.copy(D)
    Dy.L = Lnew
    Dy.own_lags = D.own_lags
    return Dy


def block_bootstrap_days(days, rng):
    """Moving-block resample of the training days (indices into the calendar)."""
    idx = np.where(days.values)[0]
    n = len(idx)
    starts = rng.integers(0, n - BLOCK, size=n // BLOCK + 1)
    take = np.concatenate([idx[s:s + BLOCK] for s in starts])[:n]
    return take


def fit_loadings_idx(fin, cov, take, lags=(0, 1)):
    Xl = factor_levels(fin, cov)
    B = {}
    for c in C.CCY:
        Z = design(Xl[c], lags)
        y = fin["e_" + c].diff().values
        Zv = Z.values[take]
        yv = y[take]
        m = ~np.isnan(Zv).any(1) & ~np.isnan(yv)
        Zm = np.column_stack([np.ones(m.sum()), Zv[m]])
        b, *_ = np.linalg.lstsq(Zm, yv[m], rcond=None)
        B[c] = pd.Series(b[1:], index=Z.columns)
    return pd.DataFrame(B).T


VARIANTS = {  # name: training options
    "D": dict(),
    "D_pre": dict(end="2017-12-31"),
    "D_x0": dict(pre=0, post=0),
    "D_x2": dict(pre=1, post=2),
    "D_ex2020": dict(exclude=[("2020-02-15", "2020-06-30")]),
    "D_lag0": dict(lags=(0,)),
}


def main(quick=False):
    fin = FD.load()
    cov = FD.covered_set(fin)
    D = F.data()
    ev = F.events(D)
    fobj = L.Fin(D)
    rows = L.common_rows(D, fobj)
    cal = F.fx().index
    Lorig = D.L
    assert list(D.ccy) == C.CCY

    loads, fits, sums = [], [], []
    for name, opt in VARIANTS.items():
        lags = opt.get("lags", (0, 1))
        topt = {k: v for k, v in opt.items() if k != "lags"}
        days = train_days(fin, ev, **topt)
        Bt, _ = fit_loadings(fin, cov, days, lags)
        b = Bt.copy()
        b.insert(0, "variant", name)
        loads.append(b.reset_index().rename(columns={"index": "ccy"}))
        fits += r2_table(fin, cov, Bt, days, name + ": in-sample (training days)", lags)
        if name == "D":
            ev18 = (fin.index >= "2018-01-01") & (fin.index <= "2020-12-31")
            em = pd.Series(event_mask(fin.index, ev, 0, 0) & ev18, index=fin.index)
            fits += r2_table(fin, cov, Bt, em, "D: event days 2018-20 (diagnostic only)", lags)
        if name == "D_pre":
            test = train_days(fin, ev, start="2018-01-01", end="2020-12-31")
            fits += r2_table(fin, cov, Bt, test, "D_pre: out-of-sample, 2018-20 non-event days", lags)
        Phi = phi_matrix(fin, cov, Bt, cal, lags)
        Dadj, Dfin = outcome_data(D, Lorig - Phi), outcome_data(D, Phi)
        if name == "D" or not quick:
            sks = ("Q", "B") if name == "D" else ("Q",)
            r_adj, d_adj = L.replicates(D, fobj, "A", sks=sks, rows=rows, Dy=Dadj, events=ev, jk=True)
            r_adj.to_csv(C.p_res("rep_%s.csv" % name))
            if name == "D":
                r_fin, d_fin = L.replicates(D, fobj, "A", sks=sks, rows=rows, Dy=Dfin, events=ev, jk=True)
                r_fin.to_csv(C.p_res("rep_Dfin.csv"))
                d_fin["spec"] = "Dfin"
                d_adj["spec"] = "D"
                pd.concat([d_adj, d_fin]).to_csv(C.p_res("diag_D.csv"), index=False)
        print("variant", name, "done", flush=True)
    # leave-one-year-out cross-validation of the normal-comovement regression (baseline design)
    days = train_days(fin, ev)
    for yr in range(2014, 2022):
        tr = days & ~((fin.index.year == yr))
        te = days & (fin.index.year == yr)
        Bt, _ = fit_loadings(fin, cov, tr)
        fits += r2_table(fin, cov, Bt, te, "D: leave-one-year-out, test %d" % yr)
    pd.concat(loads).to_csv(C.p_res("D_loadings.csv"), index=False)
    pd.DataFrame(fits).to_csv(C.p_res("D_fit.csv"), index=False)

    # bootstrap of the loadings (baseline D), propagated through the LP with events fixed
    rng = np.random.default_rng(20180301)
    Bt0, _ = fit_loadings(fin, cov, days)
    boots, bload = [], []
    nb = 40 if quick else B_DRAWS
    for b in range(nb):
        take = block_bootstrap_days(days, rng)
        Bb = fit_loadings_idx(fin, cov, take)
        bload.append(Bb.values.ravel())
        Phi = phi_matrix(fin, cov, Bb, cal)
        r_b, _ = L.replicates(D, fobj, "A", rows=rows, Dy=outcome_data(D, Lorig - Phi), events=ev, jk=False)
        r_b.index = ["b%d" % b]
        boots.append(r_b)
        if b % 50 == 0:
            print("boot", b, flush=True)
    pd.concat(boots).to_csv(C.p_res("boot_D.csv"))
    se = pd.DataFrame(np.array(bload), columns=["%s|%s" % (c, k) for c in Bt0.index for k in Bt0.columns]).std()
    se.to_csv(C.p_res("D_loadings_boot_se.csv"), header=["se_boot"])


if __name__ == "__main__":
    main(quick="--quick" in sys.argv[1:])
