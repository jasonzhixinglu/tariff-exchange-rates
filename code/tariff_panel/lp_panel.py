"""Panel local projections of bilateral USD exchange rates on bilateral tariff shocks.

    e_{j,t+h} - e_{j,t-1} = a_{j,ep} [+ mu_t] + sum_k b_{k,h} x_{k,j,t} + controls + u_{j,t+h}

e = 100 log(foreign currency per USD) (increase = USD appreciation). The sample is business days of
2018-01-02..2020-12-31 and/or 2025-01-02..2025-04-11; shocks are zero on non-event days.

Fixed effects: currency x episode ('unit') or additionally date ('twoway', which absorbs everything
common across currencies on a date: the common dollar move, tau_bar, R_t, VIX, ...).
Weights: a currency weight w_j per episode (equal 1/J, or U.S. import shares); regressions are WLS
with these weights, so weighted cross-sectional demeaning (two-way FE) matches the weighted
decomposition tau = tau_bar + tau_tilde.
Controls: four lags of the currency's own daily change; lagged VIX and the lagged U.S.-euro-area
10y yield spread (dropped under two-way FE).

Inference
  Driscoll-Kraay: scores summed across currencies by date, Bartlett kernel with lag h + 4 within
  episode: robust to arbitrary cross-currency dependence and to the serial correlation created by
  overlapping horizons.
  Event jackknife: delete-one-event replicates (all currencies of an event date removed); variance
  (G-1)/G sum (b_g - b_bar)^2. This reflects the small number of independent tariff events.
"""
import numpy as np
import pandas as pd

NLAGS = 4


class Data:
    """Aligned arrays for one panel (dates x currencies)."""

    def __init__(self, P, fx, samples=("2018-2020", "2025"), weights="equal", ccy=None, drop_dates=()):
        day = P["day"]
        ccy = list(ccy or P["tau"].columns)
        keep = day["sample"].isin(samples) & ~day.index.isin(pd.to_datetime(list(drop_dates)))
        self.dates = day.index[keep]
        self.ccy = ccy
        self.ep = day.loc[self.dates, "sample"].values
        cal = fx.index
        self.pos = cal.get_indexer(self.dates)
        if (self.pos < NLAGS + 1).any() or (self.pos < 0).any():
            raise RuntimeError("dates outside the FX calendar")
        self.L = fx[["e_" + c for c in ccy]].values
        self.vix, self.yd = fx["vix"].values, fx["yd"].values
        T, J = len(self.dates), len(ccy)
        self.tau = P["tau"].loc[self.dates, ccy].values
        self.s_con = P["s_con"].loc[self.dates, ccy].values
        self.s_att = P["s_att"].loc[self.dates, ccy].values
        d = day.loc[self.dates]
        self.R = d["R"].values.astype(float)
        self.eps, self.eps_ret, self.ret = d["eps"].values, d["eps_ret"].values, d["ret"].values
        self.us_event = d["us_event"].values
        self.row_event = d["row_event"].values
        self.w = np.ones((T, J)) / J
        if weights != "equal":
            for e in np.unique(self.ep):
                self.w[self.ep == e] = weights[e][ccy].values / weights[e][ccy].values.sum()
        self.ok = ~np.isnan(self.tau).any(axis=1) & ~np.isnan(self.eps)

    def avg(self, x):
        return (self.w * x).sum(axis=1)

    def dev(self, x):
        return x - self.avg(x)[:, None]

    def y(self, h):
        p = self.pos
        return self.L[p + h] - self.L[p - 1]

    def own_lags(self, h=0):
        """Delta e_{t-k}, k = 1..NLAGS. For a placebo horizon h < 0 the lags are shifted to end at
        t+h, so they do not overlap the placebo window (t+h, t-1] (otherwise the outcome is
        an exact linear combination of the controls and the placebo is mechanically zero)."""
        de = np.diff(self.L, axis=0, prepend=np.nan)
        sh = min(h + 1, 0)
        return [de[self.pos + sh - k] for k in range(1, NLAGS + 1)]


def _demean(X, ep, w, fe):
    """X: (T, J, K). Currency x episode means; with two-way FE also weighted date means."""
    out = np.empty_like(X)
    for e in np.unique(ep):
        m = ep == e
        x = X[m]
        xu = x - x.mean(axis=0, keepdims=True)
        if fe == "twoway":
            we = w[m][0][None, :, None]
            xu = xu - (xu * we).sum(axis=1, keepdims=True)
        out[m] = xu
    return out


def fit(D, regs, h, fe="unit", controls=True, rows=None, hac_extra=4):
    """regs: list of (name, T x J array). Returns dict(b, V, names, n, rows, X, y, u)."""
    Y = D.y(h)
    names = [n for n, _ in regs]
    cols = [np.broadcast_to(x, Y.shape) for _, x in regs]
    if controls:
        cols += D.own_lags(h)
        if fe != "twoway":
            cols += [np.broadcast_to(D.vix[D.pos - 1][:, None], Y.shape),
                     np.broadcast_to(D.yd[D.pos - 1][:, None], Y.shape)]
    X = np.stack(cols, axis=2)
    r = D.ok.copy() if rows is None else rows.copy()
    r &= ~np.isnan(Y).any(axis=1) & ~np.isnan(X).any(axis=(1, 2))
    ep, w = D.ep[r], D.w[r]
    Xd = _demean(X[r], ep, w, fe)
    yd = _demean(Y[r][:, :, None], ep, w, fe)[:, :, 0]
    T, J, K = Xd.shape
    sw = np.sqrt(w)
    Xf = (Xd * sw[:, :, None]).reshape(T * J, K)
    yf = (yd * sw).reshape(T * J)
    b, *_ = np.linalg.lstsq(Xf, yf, rcond=None)
    u = yd - Xd @ b
    A = Xf.T @ Xf
    Ainv = np.linalg.pinv(A)
    g = (Xd * (w * u)[:, :, None]).sum(axis=1)          # T x K scores by date
    S = g.T @ g
    lag = h + hac_extra
    for e in np.unique(ep):
        ge = g[ep == e]
        for l in range(1, min(lag, len(ge) - 1) + 1):
            G = ge[l:].T @ ge[:-l]
            S += (1 - l / (lag + 1)) * (G + G.T)
    V = Ainv @ S @ Ainv
    k = len(names)
    return dict(b=b[:k], V=V[:k, :k], names=names, n=int(r.sum()), rows=r, Xd=Xd[:, :, :k], yd=yd,
                b_all=b, Xall=Xd, ep=ep, w=w)


def jackknife(D, regs, h, events, fe="unit", controls=True):
    """Delete-one-event replicates. Returns (replicate matrix G x k, event list, V_jk)."""
    base = D.ok.copy()
    reps, used = [], []
    for g in events:
        rows = base & (D.dates != g)
        if rows.sum() == base.sum():
            continue
        reps.append(fit(D, regs, h, fe, controls, rows=rows)["b"])
        used.append(g)
    B = np.array(reps)
    G = len(B)
    dev = B - B.mean(axis=0)
    V = (G - 1) / G * dev.T @ dev
    return B, used, V


def wald(b, V, Rm, r=None):
    Rm = np.atleast_2d(Rm)
    r = np.zeros(Rm.shape[0]) if r is None else r
    d = Rm @ b - r
    W = float(d @ np.linalg.pinv(Rm @ V @ Rm.T) @ d)
    return W, Rm.shape[0]
