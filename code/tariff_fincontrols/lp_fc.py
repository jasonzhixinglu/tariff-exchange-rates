"""Local projections with financial controls: specification builders, event-jackknife replicates,
statistics and theory tests. The estimator is code/tariff_panel/lp_panel.fit, unchanged; extra
controls are passed as additional regressors after the tariff regressors.

Regressions (2018-20, equal weights, s = s_con, quantitative 'Q' or binary 'B' retaliation)
  aggregate ('avg'):  ebar_{t+h}-ebar_{t-1} = a + lam_avg tau_bar_t + kap_avg s_bar_t + 4 NEER lags
                      + VIX_{t-1} + (US-EA 10y)_{t-1} + [spec controls]
  relative  ('rel'):  e_{j,t+h}-e_{j,t-1} = a_j + mu_t + lam_rel tau~_{jt} + kap_rel s~_{jt} + 4 own lags
                      + [spec controls]
  binary:             avg: lam_avg tau_bar + del_avg R tau_bar + d_R R ; rel: lam_rel tau~ + del_rel R tau~

Financial variables (all closes, see fin_data.TIMING): d_j^(m) = y_US^(m) - y_j^(m) on the yield-covered
set Y (EUR, CAD, JPY, GBP, CHF + any extra sources); dbar^(m) = mean over Y; d~_j = d_j - dbar for j in Y
and 0 for j not in Y (the pooled relative-yield coefficient is identified from covered currencies only;
no yield is imputed). VIX (level), spx = 100 log S&P 500, us2/us10 U.S. yields.

Spec controls
  B  predetermined (close of t-1, before the calendar day of the announcement):
     B1 d2: level_{t-1}, change_{t-1};  B2 d10: same;  B3 = B1+B2;
     B4 global: dVIX_{t-1}, r^SP_{t-1} (avg; VIX level already in A) / currency-specific loadings on
        VIX_{t-1}, dVIX_{t-1}, r^SP_{t-1} (rel);  B5 = B3+B4
  C  contemporaneous, cumulated over the response window: Delta_h x = x_{t+h} - x_{t-1} (closes)
     C1 d2; C2 d10; C3 both; C4 global (Delta_h VIX, Delta_h spx; currency-specific loadings in rel);
     C5 = C3+C4; C6 = C5 + U.S. yields (avg) / currency-specific loadings on Delta_h us2, us10 (rel)
     C5t = C5 with the window also lagged one day (x_{t+h-1} - x_{t-2}) for the timing mismatch
"""
import copy

import numpy as np
import pandas as pd

import fc_common as C
import fin_data as FD
from fc_common import F, LP, A

SPECS = {
    "A": [],
    "B1": ["pre:d2"], "B2": ["pre:d10"], "B3": ["pre:d2", "pre:d10"], "B4": ["pre:glob"],
    "B5": ["pre:d2", "pre:d10", "pre:glob"],
    "C1": ["con:d2"], "C2": ["con:d10"], "C3": ["con:d2", "con:d10"], "C4": ["con:glob"],
    "C5": ["con:d2", "con:d10", "con:glob"], "C6": ["con:d2", "con:d10", "con:glob", "con:us"],
    "C5t": ["con:d2", "con:d10", "con:glob", "lag:d2", "lag:d10", "lag:glob"],
}
LABEL = {"A": "A baseline", "B1": "B1 pre 2y", "B2": "B2 pre 10y", "B3": "B3 pre yields", "B4": "B4 pre global",
         "B5": "B5 pre all", "C1": "C1 con 2y", "C2": "C2 con 10y", "C3": "C3 con yields", "C4": "C4 con global",
         "C5": "C5 con all", "C6": "C6 con all + hetero", "C5t": "C5t con all, timing", "D": "D fin-adjusted",
         "Dfin": "D fin component"}
COEFS = {("Q", "avg"): ["lam_avg", "kap_avg"], ("Q", "rel"): ["lam_rel", "kap_rel"],
         ("B", "avg"): ["lam_avg", "del_avg", "d_R"], ("B", "rel"): ["lam_rel", "del_rel"]}


class Fin:
    """Financial variables on the FX calendar used by the tariff panel (index positions = D.pos)."""

    def __init__(self, D, fin=None, covered=None):
        fin = FD.load() if fin is None else fin
        cal = F.fx().index
        fin = fin.reindex(cal)
        self.cov = covered or FD.covered_set(fin)
        self.ccy = list(D.ccy)
        self.v = {k: fin[k].values for k in ("us2", "us10", "vix", "spx")}
        for m in (2, 10):
            dbar, dt = FD.components(fin, self.cov, m)
            self.v["dbar%d" % m] = dbar.values
            M = np.zeros((len(cal), len(self.ccy)))
            for i, c in enumerate(self.ccy):
                if c in dt:
                    M[:, i] = dt[c].values
            M[np.isnan(dbar.values)] = np.nan
            self.v["dtil%d" % m] = M
            # bilateral differentials (NaN for uncovered currencies)
            self.v["d%d" % m] = np.column_stack([fin["us%d" % m].values - fin["y%d_%s" % (m, c)].values
                                                 if ("y%d_%s" % (m, c)) in fin else np.full(len(cal), np.nan)
                                                 for c in self.ccy])
        self.pos = D.pos
        self.fin = fin

    def lev(self, k, lag=1):
        return self.v[k][self.pos - lag]

    def dlag(self, k):
        return self.v[k][self.pos - 1] - self.v[k][self.pos - 2]

    def win(self, k, h, shift=0):
        return self.v[k][self.pos + h - shift] - self.v[k][self.pos - 1 - shift]


def _col(x, J, kind):
    """Common series (T,) -> (T,1) for avg, broadcast (T,J) for rel."""
    x = np.asarray(x)
    if x.ndim == 2:
        return x
    return x[:, None] if kind == "avg" else np.repeat(x[:, None], J, axis=1)


def _het(x, J, name):
    """Currency-specific loadings on a common series under date FE (last currency is the reference)."""
    out = []
    for j in range(J - 1):
        z = np.zeros((len(x), J))
        z[:, j] = x
        out.append(("%s@%d" % (name, j), z))
    return out


def controls(fin, spec, kind, h, J):
    out = []
    for blk in SPECS[spec]:
        typ, var = blk.split(":")
        if var in ("d2", "d10"):
            m = var[1:]
            k = ("dbar" if kind == "avg" else "dtil") + m
            if typ == "pre":
                out += [("pre_lev_" + var, _col(fin.lev(k), J, kind)), ("pre_chg_" + var, _col(fin.dlag(k), J, kind))]
            elif typ == "con":
                out += [("con_" + var, _col(fin.win(k, h), J, kind))]
            else:
                out += [("lag_" + var, _col(fin.win(k, h, 1), J, kind))]
        elif var == "glob":
            if typ == "pre":
                if kind == "avg":
                    out += [("pre_dvix", _col(fin.dlag("vix"), J, kind)), ("pre_rsp", _col(fin.dlag("spx"), J, kind))]
                else:
                    out += _het(fin.lev("vix"), J, "pre_vix") + _het(fin.dlag("vix"), J, "pre_dvix") + \
                        _het(fin.dlag("spx"), J, "pre_rsp")
            else:
                sh = 0 if typ == "con" else 1
                if kind == "avg":
                    out += [(typ + "_vix", _col(fin.win("vix", h, sh), J, kind)), (typ + "_spx", _col(fin.win("spx", h, sh), J, kind))]
                else:
                    out += _het(fin.win("vix", h, sh), J, typ + "_vix") + _het(fin.win("spx", h, sh), J, typ + "_spx")
        elif var == "us":
            if kind == "avg":
                out += [("con_us2", _col(fin.win("us2", h), J, kind)), ("con_us10", _col(fin.win("us10", h), J, kind))]
            else:
                out += _het(fin.win("us2", h), J, "con_us2") + _het(fin.win("us10", h), J, "con_us10")
    return out


def base(D, sk, kind):
    return F.spec_regs(D, "%s_%s" % (sk, kind))


def common_rows(D, fin, hmax=10):
    """Dates with every financial variable available on [t-2, t+hmax] (identical for all specs)."""
    ok = D.ok.copy()
    for k in ("us2", "us10", "vix", "spx", "dbar2", "dbar10"):
        x = fin.v[k]
        for s in range(-2, hmax + 1):
            ok &= ~np.isnan(x[D.pos + s])
    return ok


def fit_one(D, fin, spec, sk, kind, h, rows, Dy=None):
    """Dy: optional data object for the outcome (financially adjusted / financial component);
    regressors and controls always come from D."""
    Dx, regs, fe = base(D, sk, kind)
    J = len(D.ccy)
    ctrl = controls(fin, spec, kind, h, J) if spec in SPECS else []
    if Dy is not None:
        Dx = A.AvgData(Dy) if kind == "avg" else Dy
    f = LP.fit(Dx, regs + ctrl, h, fe, rows=rows)
    k = len(regs)
    u = f["yd"] - f["Xall"] @ f["b_all"]
    w = f["w"]
    rsd = float(np.sqrt((w * u ** 2).sum() / w.sum()))
    r2 = float(1 - (w * u ** 2).sum() / (w * f["yd"] ** 2).sum())
    return dict(b=f["b"][:k], names=f["names"][:k], se_dk=np.sqrt(np.diag(f["V"]))[:k], n=f["n"], rsd=rsd, r2=r2)


def replicates(D, fin, spec, hs=C.HS, sks=("Q", "B"), rows=None, Dy=None, events=None, jk=True):
    """Full-sample row 'none' + delete-one-event replicates; columns 'SK_KIND|h|coef'.
    Also returns a diagnostics table (residual s.d., R2, DK s.e., n) for the full sample."""
    rows = common_rows(D, fin) if rows is None else rows
    ev = F.events(D) if events is None else events
    cols, diag = {}, []
    for sk in sks:
        for kind in ("avg", "rel"):
            for h in hs:
                f = fit_one(D, fin, spec, sk, kind, h, rows, Dy)
                vals = [f["b"]]
                if jk:
                    for g in ev:
                        vals.append(fit_one(D, fin, spec, sk, kind, h, rows & (D.dates != g), Dy)["b"])
                vals = np.array(vals)
                for i, n in enumerate(f["names"]):
                    cols["%s_%s|%d|%s" % (sk, kind, h, n)] = vals[:, i]
                    diag.append(dict(spec=spec, sk=sk, kind=kind, h=h, coef=n, est=f["b"][i], se_dk=f["se_dk"][i],
                                     rsd=f["rsd"], r2=f["r2"], n=f["n"]))
    idx = ["none"] + ([g.date().isoformat() for g in ev] if jk else [])
    return pd.DataFrame(cols, index=pd.Index(idx, name="dropped")), pd.DataFrame(diag)


# ----------------------------------------------------------------------------- statistics
def _g(r, key, h, c):
    return r["%s|%d|%s" % (key, h, c)]


def fns(sk="Q"):
    la = lambda h: (lambda r: _g(r, sk + "_avg", h, "lam_avg"))  # noqa: E731
    lr = lambda h: (lambda r: _g(r, sk + "_rel", h, "lam_rel"))  # noqa: E731
    return la, lr


def mean_h(fn, H):
    return lambda r: float(np.mean([fn(h)(r) for h in H]))


def stat(rep, fn, alt="two", boot=None):
    ev = None
    if boot is not None and len(boot):
        v = np.array([fn(row) for _, row in boot.iterrows()], dtype=float)
        ev = float(np.var(v, ddof=1))
    return C.jk_stat(rep, fn, alt, ev)


def wald(rep, fs, boot=None, hotelling=True):
    """Joint test that several statistics are zero; jackknife covariance (+ bootstrap covariance).
    hotelling: F = (G-q)/(q(G-1)) W ~ F(q, G-q) (small-G correction for q > 2)."""
    from scipy import stats as st
    full = np.array([f(rep.loc["none"]) for f in fs], dtype=float)
    r = rep.drop(index="none")
    M = np.array([[f(row) for f in fs] for _, row in r.iterrows()], dtype=float)
    G, q = M.shape
    dv = M - M.mean(0)
    V = (G - 1) / G * dv.T @ dv
    if boot is not None and len(boot):
        Bm = np.array([[f(row) for f in fs] for _, row in boot.iterrows()], dtype=float)
        V = V + np.cov(Bm.T, ddof=1).reshape(q, q)
    W = float(full @ np.linalg.pinv(V) @ full)
    if hotelling and q > 2:
        Fs = (G - q) / (q * (G - 1)) * W
        return Fs, float(1 - st.f.cdf(Fs, q, G - q)), G
    return W / q, float(1 - st.f.cdf(W / q, q, G - 1)), G


def supt(rep, fs, boot=None, ndraw=200000, seed=1):
    """Sup-t test of a whole path (Montiel Olea and Plagborg-Moller 2019): max_h |t_h| against the
    distribution of max |Z_h|, Z ~ N(0, R) with R the jackknife (+ bootstrap) correlation matrix.
    Returns (max |t|, p-value, 90% simultaneous critical value)."""
    full = np.array([f(rep.loc["none"]) for f in fs], dtype=float)
    r = rep.drop(index="none")
    M = np.array([[f(row) for f in fs] for _, row in r.iterrows()], dtype=float)
    G = M.shape[0]
    dv = M - M.mean(0)
    V = (G - 1) / G * dv.T @ dv
    if boot is not None and len(boot):
        Bm = np.array([[f(row) for f in fs] for _, row in boot.iterrows()], dtype=float)
        V = V + np.cov(Bm.T, ddof=1)
    sd = np.sqrt(np.diag(V))
    Rm = V / np.outer(sd, sd)
    rng = np.random.default_rng(seed)
    w, U = np.linalg.eigh(Rm)
    Z = rng.standard_normal((ndraw, len(fs))) @ (U * np.sqrt(np.clip(w, 0, None))).T
    mx = np.abs(Z).max(1)
    tmax = float(np.abs(full / sd).max())
    return tmax, float((mx >= tmax).mean()), float(np.quantile(mx, 0.90))


def summarize(rep, spec, boot=None, hs=C.HS):
    """All statistics reported for one specification (quantitative and, if present, binary)."""
    out, tests = [], []

    def add(sk, name, h, fn, alt="two", group="coef"):
        d = stat(rep, fn, alt, boot)
        out.append(dict(spec=spec, sk=sk, group=group, stat=name, h=h, alt=alt, **d))

    for sk in ("Q", "B"):
        if "%s_avg|0|lam_avg" % sk not in rep.columns:
            continue
        la, lr = fns(sk)
        coefs = [("lam_avg", la), ("lam_rel", lr)]
        if sk == "Q":
            ka = lambda h: (lambda r: _g(r, "Q_avg", h, "kap_avg"))  # noqa: E731
            kr = lambda h: (lambda r: _g(r, "Q_rel", h, "kap_rel"))  # noqa: E731
            coefs += [("kap_avg", ka), ("kap_rel", kr)]
        else:
            da = lambda h: (lambda r: _g(r, "B_avg", h, "del_avg"))  # noqa: E731
            dr = lambda h: (lambda r: _g(r, "B_rel", h, "del_rel"))  # noqa: E731
            la1 = lambda h: (lambda r: la(h)(r) + da(h)(r))  # noqa: E731
            coefs += [("del_avg", da), ("del_rel", dr), ("lam_avg(R=1)", la1)]
        for h in hs:
            for nm, fn in coefs:
                add(sk, nm, h, fn(h))
            add(sk, "lam_avg>0", h, la(h), "greater", "test")
            add(sk, "lam_rel>0", h, lr(h), "greater", "test")
            add(sk, "lam_avg-lam_rel", h, lambda r, h=h: la(h)(r) - lr(h)(r), "two", "test")
            add(sk, "lam_rel-lam_avg>0", h, lambda r, h=h: lr(h)(r) - la(h)(r), "greater", "test")
            for k, nm in enumerate(("target", "bystander", "neer")):
                add(sk, "tariff10_" + nm, h, lambda r, h=h, k=k: F.single_partner(la(h)(r), lr(h)(r), tau=C.TAU10)[k],
                    "two", "implied")
            if sk == "Q":
                for k, nm in enumerate(("retaliator", "bystander", "neer")):
                    add(sk, "retal10_" + nm, h,
                        lambda r, h=h, k=k: F.single_partner(0, 0, ka(h)(r), kr(h)(r), s=C.TAU10)[k], "two", "implied")
                add(sk, "kap_avg<0", h, ka(h), "less", "test")
                add(sk, "kap_avg-theory", h, lambda r, h=h: ka(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[0], "two", "restr")
                add(sk, "kap_rel-theory", h, lambda r, h=h: kr(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[1], "two", "restr")
                Fs, p, G = wald(rep, [lambda r, h=h: ka(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[0],
                                      lambda r, h=h: kr(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[1]], boot, False)
                tests.append(dict(spec=spec, sk=sk, test="retaliation restrictions (2)", h=h, F=Fs, p=p, G=G))
            else:
                add(sk, "del_avg<0", h, da(h), "less", "test")
                for nm, fl in (("del_avg=del_rel=0", [da(h), dr(h)]),):
                    Fs, p, G = wald(rep, fl, boot, False)
                    tests.append(dict(spec=spec, sk=sk, test=nm, h=h, F=Fs, p=p, G=G))
        H0, L = list(hs), C.LATE
        for nm, fn in coefs:
            add(sk, nm + " mean h0-10", -1, mean_h(fn, H0))
            add(sk, nm + " mean h5-10", -2, mean_h(fn, L))
        add(sk, "lam_avg>0 mean h0-10", -1, mean_h(la, H0), "greater", "test")
        add(sk, "lam_avg>0 mean h5-10", -2, mean_h(la, L), "greater", "test")
        add(sk, "lam_rel>0 mean h0-10", -1, mean_h(lr, H0), "greater", "test")
        add(sk, "lam_rel>0 mean h5-10", -2, mean_h(lr, L), "greater", "test")
        add(sk, "lam_avg-lam_rel mean h0-10", -1, lambda r: mean_h(la, H0)(r) - mean_h(lr, H0)(r), "two", "test")
        add(sk, "lam_rel-lam_avg>0 mean h5-10", -2, lambda r: mean_h(lr, L)(r) - mean_h(la, L)(r), "greater", "test")
        add(sk, "dissipation: lam_avg(0) - lam_avg(5-10)", -3, lambda r: la(0)(r) - mean_h(la, L)(r), "two", "dyn")
        add(sk, "build-up: lam_rel(5-10) - lam_rel(0)", -3, lambda r: mean_h(lr, L)(r) - lr(0)(r), "two", "dyn")
        add(sk, "DiD: rel build-up - avg build-up", -3,
            lambda r: (mean_h(lr, L)(r) - lr(0)(r)) - (mean_h(la, L)(r) - la(0)(r)), "two", "dyn")
        for k, nm in enumerate(("target", "bystander", "neer")):
            add(sk, "tariff10_%s mean h5-10" % nm, -2,
                lambda r, k=k: F.single_partner(mean_h(la, L)(r), mean_h(lr, L)(r), tau=C.TAU10)[k], "two", "implied")
            add(sk, "tariff10_%s mean h0-10" % nm, -1,
                lambda r, k=k: F.single_partner(mean_h(la, H0)(r), mean_h(lr, H0)(r), tau=C.TAU10)[k], "two", "implied")
        add(sk, "bystander<0 mean h5-10", -2,
            lambda r: F.single_partner(mean_h(la, L)(r), mean_h(lr, L)(r), tau=C.TAU10)[1], "less", "test")
        # whole-path tests
        for nm, fl in (("lam_avg(h)=0 all h", [la(h) for h in hs]),
                       ("lam_rel(h)=0 all h", [lr(h) for h in hs]),
                       ("lam_avg(h)=lam_rel(h) all h", [lambda r, h=h: la(h)(r) - lr(h)(r) for h in hs]),
                       ("bystander(h)=0 all h", [lambda r, h=h: F.single_partner(la(h)(r), lr(h)(r), tau=C.TAU10)[1] for h in hs])):
            Fs, p, G = wald(rep, fl, boot)
            tests.append(dict(spec=spec, sk=sk, test=nm, h=-1, F=Fs, p=p, G=G))
            tm, p2, c90 = supt(rep, fl, boot)
            tests.append(dict(spec=spec, sk=sk, test="sup-t: " + nm, h=-1, F=tm, p=p2, G=c90))
        if sk == "Q":
            for nm, fl in (("kap_avg(h)=0 all h", [ka(h) for h in hs]),):
                tm, p2, c90 = supt(rep, fl, boot)
                tests.append(dict(spec=spec, sk=sk, test="sup-t: " + nm, h=-1, F=tm, p=p2, G=c90))
                Fs, p, G = wald(rep, fl, boot)
                tests.append(dict(spec=spec, sk=sk, test=nm, h=-1, F=Fs, p=p, G=G))
            for nm, fn in (("kap_avg<0 mean h0-10", mean_h(ka, H0)),):
                add(sk, nm, -1, fn, "less", "test")
            Fs, p, G = wald(rep, [lambda r, h=h: ka(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[0] for h in hs] +
                            [lambda r, h=h: kr(h)(r) - F.theory_kappa(la(h)(r), lr(h)(r))[1] for h in hs], boot)
            tests.append(dict(spec=spec, sk=sk, test="retaliation restrictions, all h (22)", h=-1, F=Fs, p=p, G=G))
            Fs, p, G = wald(rep, [lambda r: mean_h(ka, H0)(r) - mean_h(lambda h: (lambda rr: F.theory_kappa(la(h)(rr), lr(h)(rr))[0]), H0)(r),
                                  lambda r: mean_h(kr, H0)(r) - mean_h(lambda h: (lambda rr: F.theory_kappa(la(h)(rr), lr(h)(rr))[1]), H0)(r)],
                            boot, False)
            tests.append(dict(spec=spec, sk=sk, test="retaliation restrictions, mean h0-10 (2)", h=-1, F=Fs, p=p, G=G))
    return pd.DataFrame(out), pd.DataFrame(tests)
