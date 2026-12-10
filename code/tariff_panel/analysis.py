"""Average protection and relative treatment: estimation, restriction tests, model comparison.

Run: python code/tariff_panel/build.py   (or this file after fetch_fx.py)

Specifications (h = -5..-2 placebo, 0..10, 15, 20, 30, 40, 50, 60)
  joint     e_{j,t+h}-e_{j,t-1} = a_j + (l_avg + d_avg R) tau_bar + (l_rel + d_rel R) tau_tilde_j + d R
            + controls  [currency x episode FE]
  avg       the weighted average of the same outcome (the panel NEER) on tau_bar, R tau_bar, R
  rel       two-way FE (date FE absorb the common dollar move): (l_rel + d_rel R) tau_tilde_j
  quant     tau_bar, tau_tilde, s_bar, s_tilde (quantitative foreign retaliation on the U.S.)
            [unrestricted linear-retaliation model]
  theory    the restricted two-parameter model implied by the symmetric framework
            e_k = l_avg [tau_bar - s_k/(N-1)] + l_rel [tau_tilde_k + s_k/(N-1) - (N-1) s_bar]
            (nests lambda_avg(1) = -(N-2) lambda_rel(1) and
             lambda_rel(1) = lambda_rel(0) + (lambda_rel(0)-lambda_avg(0))/(N-1) for gamma = 1, one target)
  Model comparison: M1 aggregate shock, currency-specific coefficients (Ostry et al. eq. 3);
  M2 own bilateral tariff; M3 tau_bar/tau_tilde with R interactions; M3q quant; M4 theory.

Outputs: data/tariff_panel/{panel,results,figures}/ and results/tables.md.
"""
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panel_paths as PP  # noqa: E402
import build_shocks as B  # noqa: E402
import fetch_fx  # noqa: E402
import lp_panel as LP  # noqa: E402
import panel_data as PD  # noqa: E402

H_ALL = [-5, -4, -3, -2] + list(range(0, 11)) + [15, 20, 30, 40, 50, 60]
H_JK = list(range(0, 11)) + [20, 40, 60]
SAMPLES = {"pooled": ("2018-2020", "2025"), "2018-2020": ("2018-2020",), "2025": ("2025",)}
C, A = B.CONFIGS["corrected"], B.CONFIGS["author"]
PANELS = {
    "corrected": (C, {}),
    "author": (A, {}),
    "corrected+mx_tr": (dict(C, mx_tr=True), {}),
    "corrected_news": (C, dict(news=True)),
    "corrected|window_rule": (dict(C, retaliation="window"), {}),
    "corrected|author_markers": (dict(C, retaliation="author_markers"), {}),
    "corrected+TRY": (C, dict(extra=True)),
}
MAIN = ["corrected", "author"]


# ----------------------------------------------------------------------------- regressors
def parts(D, s="s_att"):
    tb = D.avg(D.tau)[:, None]
    tt = D.dev(D.tau)
    S = getattr(D, s)
    sb = D.avg(S)[:, None]
    st = D.dev(S)
    R = D.R[:, None]
    return tb, tt, sb, st, S, R


def regs(D, spec, s="s_att"):
    tb, tt, sb, st, S, R = parts(D, s)
    N1 = D.tau.shape[1]
    if spec == "joint":
        return [("lam_avg", tb), ("del_avg", R * tb), ("lam_rel", tt), ("del_rel", R * tt), ("d_R", R)]
    if spec == "avg":
        return [("lam_avg", tb), ("del_avg", R * tb), ("d_R", R)]
    if spec == "rel":
        return [("lam_rel", tt), ("del_rel", R * tt)]
    if spec == "quant":
        return [("lam_avg", tb), ("lam_rel", tt), ("kap_avg", sb), ("kap_rel", st)]
    if spec == "theory":
        return [("lam_avg", tb - S / N1), ("lam_rel", tt + S / N1 - N1 * sb)]
    if spec == "own":
        return [("beta", D.tau), ("del", R * D.tau), ("d_R", R)]
    if spec == "ostry":
        J = D.tau.shape[1]
        I = np.eye(J)[None, :, :]
        out = []
        for nm, x in (("b1", D.eps), ("b2", D.eps_ret), ("dR", D.ret)):
            out += [("%s_%s" % (nm, c), x[:, None] * I[:, :, j]) for j, c in enumerate(D.ccy)]
        return out
    raise ValueError(spec)


FE = {"joint": "unit", "avg": "unit", "rel": "twoway", "quant": "unit", "theory": "unit", "own": "unit",
      "ostry": "unit"}


class AvgData:
    """The weighted cross-currency average (panel NEER) as a one-unit panel."""

    def __init__(self, D):
        self.D, self.pos, self.vix, self.yd, self.ep, self.ok = D, D.pos, D.vix, D.yd, D.ep, D.ok
        self.dates = D.dates
        self.w = np.ones((len(D.dates), 1))
        self.R = D.R

    def y(self, h):
        return self.D.avg(self.D.y(h))[:, None]

    def own_lags(self, h=0):
        return [self.D.avg(x)[:, None] for x in self.D.own_lags(h)]


def fit_spec(D, spec, h, rows=None, s="s_att"):
    if spec == "avg":
        return LP.fit(AvgData(D), [(n, x[:, :1]) for n, x in regs(D, "avg", s)], h, "unit", rows=rows)
    return LP.fit(D, regs(D, spec, s), h, FE[spec], rows=rows)


def events_of(D, s="s_att"):
    S = getattr(D, s)
    m = D.ok & (D.us_event | (np.abs(np.nan_to_num(S)).sum(axis=1) > 0))
    return list(D.dates[m])


# ----------------------------------------------------------------------------- weights
def trade_weights(ccy):
    groups = PD.ccy_groups(extra=True)
    out = {}
    for ep, d in (("2018-2020", "2018-01-15"), ("2025", "2025-01-15")):
        out[ep] = pd.Series({c: PD.us_imports(groups[c], d) for c in ccy})
    return out


# ----------------------------------------------------------------------------- estimation
def estimate(D, label, specs, hs, jk_specs=(), jk_h=(), s="s_att"):
    rows, reps = [], []
    events = events_of(D, s)
    for spec in specs:
        for h in hs:
            f = fit_spec(D, spec, h, s=s)
            se = np.sqrt(np.diag(f["V"]))
            jk = None
            if spec in jk_specs and h in jk_h:
                Bm, used, Vj = jk_fit(D, spec, h, events, s)
                jk = np.sqrt(np.diag(Vj))
                reps.append(dict(label, spec=spec, h=h, dropped="none", **dict(zip(f["names"], f["b"]))))
                for g, b in zip(used, Bm):
                    reps.append(dict(label, spec=spec, h=h, dropped=g.date().isoformat(),
                                     **{n: v for n, v in zip(f["names"], b)}))
            for i, n in enumerate(f["names"]):
                rows.append(dict(label, spec=spec, h=h, coef=n, b=f["b"][i], se_dk=se[i],
                                 se_jk=jk[i] if jk is not None else np.nan, n_obs=f["n"],
                                 n_events=len(events)))
            rows += derived(f, label, spec, h)
    return rows, reps


def jk_fit(D, spec, h, events, s):
    base = D.ok.copy()
    reps, used = [], []
    for g in events:
        r = base & (D.dates != g)
        reps.append(fit_spec(D, spec, h, rows=r, s=s)["b"])
        used.append(g)
    Bm = np.array(reps)
    G = len(Bm)
    dv = Bm - Bm.mean(axis=0)
    return Bm, used, (G - 1) / G * dv.T @ dv


def derived(f, label, spec, h):
    """lambda(1) = lambda + delta for the joint model (DK standard errors)."""
    out = []
    if spec == "joint":
        b, V, nm = f["b"], f["V"], f["names"]
        for k, (a, d) in {"lam_avg_R1": ("lam_avg", "del_avg"), "lam_rel_R1": ("lam_rel", "del_rel")}.items():
            w = np.zeros(len(b))
            w[nm.index(a)] = w[nm.index(d)] = 1
            out.append(dict(label, spec=spec, h=h, coef=k, b=float(w @ b), se_dk=float(np.sqrt(w @ V @ w)),
                            se_jk=np.nan, n_obs=f["n"], n_events=np.nan))
    return out


# ----------------------------------------------------------------------------- tests
def tests(D, label, hs, s="s_att", jk_reps=None):
    """Restriction tests at each h with DK covariance (chi2) and, where replicates exist, the event
    jackknife (F with G-1 denominator df)."""
    out = []
    N1 = D.tau.shape[1]
    for h in hs:
        fj = fit_spec(D, "joint", h, s=s)
        fq = fit_spec(D, "quant", h, s=s)
        fr = fit_spec(D, "rel", h, s=s)
        nm = fj["names"]
        e = lambda n: np.eye(len(nm))[nm.index(n)]  # noqa: E731
        T = {
            "lam_rel=0": (fj, [e("lam_rel")]),
            "lam_avg=lam_rel": (fj, [e("lam_avg") - e("lam_rel")]),
            "del_rel=0": (fj, [e("del_rel")]),
            "del_avg=del_rel=0": (fj, [e("del_avg"), e("del_rel")]),
            "rel spec: lam_rel=0": (fr, [np.eye(2)[0]]),
            "rel spec: del_rel=0": (fr, [np.eye(2)[1]]),
            "theory retaliation restrictions (2)": (fq, [np.array([1 / N1, -1 / N1, 0, 1]),
                                                        np.array([1 / N1, N1 - 1 / N1, 1, 0])]),
        }
        for name, (f, Rm) in T.items():
            Rm = np.array(Rm)
            W, q = LP.wald(f["b"], f["V"], Rm)
            row = dict(label, h=h, test=name, stat_dk=W, df=q, p_dk=1 - stats.chi2.cdf(W, q))
            out.append(row)
        # one-sided sign predictions (DK)
        b, V = fj["b"], fj["V"]
        for name, w in (("lam_avg>0", e("lam_avg")), ("lam_rel>0", e("lam_rel")),
                        ("lam_rel>lam_avg", e("lam_rel") - e("lam_avg"))):
            t = float(w @ b / np.sqrt(w @ V @ w))
            out.append(dict(label, h=h, test=name, stat_dk=t, df=1, p_dk=1 - stats.norm.cdf(t)))
    return out


def jk_tests(reps, label, N1):
    """Event-jackknife tests at h = 0 and on the 0..10 average (replicates averaged across h, so the
    dependence across horizons is kept). One-sided t tests for sign predictions, two-sided for
    zero restrictions; t distribution with G-1 df. Point estimate = full-sample estimate."""
    out = []
    CAND = {"joint": [("lam_avg>0", {"lam_avg": 1}), ("lam_rel>0", {"lam_rel": 1}),
                      ("lam_rel>lam_avg", {"lam_rel": 1, "lam_avg": -1}), ("lam_rel=0", {"lam_rel": 1}),
                      ("lam_avg=lam_rel", {"lam_avg": 1, "lam_rel": -1}), ("del_rel=0", {"del_rel": 1}),
                      ("lam_avg(R=1)>0", {"lam_avg": 1, "del_avg": 1}), ("lam_rel(R=1)>0", {"lam_rel": 1, "del_rel": 1})],
            "theory": [("theory lam_avg>0", {"lam_avg": 1}), ("theory lam_rel>0", {"lam_rel": 1}),
                       ("theory lam_rel>lam_avg", {"lam_rel": 1, "lam_avg": -1})],
            "rel": [("rel spec: lam_rel>0", {"lam_rel": 1}), ("rel spec: del_rel=0", {"del_rel": 1})]}
    for spec, cand in CAND.items():
        r = reps[reps["spec"] == spec]
        if r.empty:
            continue
        coefs = sorted({c for _, wd in cand for c in wd})
        for hl, sub in (("h0", r[r["h"] == 0]),
                        ("avg h0-10", r[r["h"].between(0, 10)].groupby("dropped")[coefs].mean().reset_index())):
            full = sub[sub["dropped"] == "none"][coefs].values[0]
            M = sub[sub["dropped"] != "none"][coefs].values
            G = len(M)
            if G < 3:
                continue
            mean = M.mean(axis=0)
            V = (G - 1) / G * (M - mean).T @ (M - mean)
            for name, wd in cand:
                w = np.array([wd.get(c, 0.0) for c in coefs])
                est, se = float(w @ full), float(np.sqrt(w @ V @ w))
                t = est / se if se > 0 else np.nan
                p = 1 - stats.t.cdf(t, G - 1) if ">" in name else 2 * (1 - stats.t.cdf(abs(t), G - 1))
                out.append(dict(label, horizon=hl, test=name, G=G, value=est, se_jk=se, t_jk=t, p_jk=p))
    return out


# ----------------------------------------------------------------------------- model comparison
MODELS = {"M1 aggregate, currency-specific (Ostry)": "ostry", "M2 own bilateral tariff": "own",
          "M3 avg + rel, binary R": "joint", "M3q avg + rel + quantitative retaliation": "quant",
          "M4 theory restricted (2 parameters)": "theory"}


def compare(D, label, hs, s="s_att"):
    """FWL: outcome and each model's regressors residualized on the same nuisance (FE + controls).
    In-sample and leave-one-event-out predictions on event days; total, average and deviation fit."""
    events = events_of(D, s)
    ev_mask = np.isin(D.dates, events)
    out, preds = [], []
    for h in hs:
        f0 = LP.fit(D, [("zero", np.zeros_like(D.tau))], h, "unit")
        r = f0["rows"]
        Xc = f0["Xall"][:, :, 1:]                       # nuisance regressors (demeaned)
        w = f0["w"]
        sw = np.sqrt(w)
        T, J, Kc = Xc.shape
        Xcf = (Xc * sw[:, :, None]).reshape(T * J, Kc)
        yd = f0["yd"]
        yf = (yd * sw).reshape(-1)
        gam = np.linalg.lstsq(Xcf, yf, rcond=None)[0]
        y0 = yd - Xc @ gam                               # residualized outcome
        dates_r = D.dates[r]
        evr = ev_mask[r]
        for mname, spec in MODELS.items():
            rg = regs(D, spec, s)
            X = np.stack([np.broadcast_to(x, D.tau.shape) for _, x in rg], axis=2)[r]
            Xd = LP._demean(X, f0["ep"], w, "unit")
            K = Xd.shape[2]
            Xr = Xd - Xc @ np.linalg.lstsq(Xcf, (Xd * sw[:, :, None]).reshape(T * J, K), rcond=None)[0]
            Xrf = (Xr * sw[:, :, None]).reshape(T * J, K)
            y0f = (y0 * sw).reshape(-1)
            b = np.linalg.lstsq(Xrf, y0f, rcond=None)[0]
            p_in = Xr @ b
            p_oos = np.zeros_like(p_in)
            for g in np.where(evr)[0]:
                keep = np.ones(T, bool)
                keep[g] = False
                kk = np.repeat(keep, J)
                bg = np.linalg.lstsq(Xrf[kk], y0f[kk], rcond=None)[0]
                p_oos[g] = Xr[g] @ bg
            for kind, p in (("in-sample", p_in), ("leave-one-event-out", p_oos)):
                yy, pp, ww = y0[evr], p[evr], w[evr]
                ya, pa = (ww * yy).sum(1), (ww * pp).sum(1)
                yv, pv = yy - ya[:, None], pp - pa[:, None]
                out.append(dict(label, h=h, model=mname, fit=kind, k=K,
                                r2_total=1 - (ww * (yy - pp) ** 2).sum() / (ww * yy ** 2).sum(),
                                r2_avg=1 - ((ya - pa) ** 2).sum() / (ya ** 2).sum(),
                                r2_dev=1 - (ww * (yv - pv) ** 2).sum() / (ww * yv ** 2).sum(),
                                sse_avg=((ya - pa) ** 2).sum(), sse_dev=(ww * (yv - pv) ** 2).sum(),
                                sst_avg=(ya ** 2).sum(), sst_dev=(ww * yv ** 2).sum(), n_events=int(evr.sum())))
    return out


# ----------------------------------------------------------------------------- diagnostics
def diagnostics(D, label, s="s_att"):
    tb, tt, sb, st, S, R = parts(D, s)
    ok = D.ok
    out = []
    for ep in np.unique(D.ep):
        m = ok & (D.ep == ep)
        out.append(dict(label, episode=ep, n_dates=int(m.sum()), n_us_events=int((m & D.us_event).sum()),
                        n_events_cross_section=int((m & D.us_event & (np.abs(tt).max(1) > 0.05)).sum()),
                        n_retaliated=int((m & D.us_event & (D.R > 0)).sum()),
                        sum_tau_bar_sq=float((tb[m, 0] ** 2).sum()),
                        sum_tau_tilde_sq=float((D.w[m] * tt[m] ** 2).sum()),
                        sum_s_sq=float((D.w[m] * np.nan_to_num(S[m]) ** 2).sum())))
    df = pd.DataFrame(out)
    for c in ("sum_tau_bar_sq", "sum_tau_tilde_sq", "sum_s_sq"):
        df[c.replace("sum_", "share_")] = df[c] / df[c].sum()
    return df


def intensity(D, label, s="s_att"):
    """Retaliation intensity gamma_j = s_j / tau_j for targeted partners on U.S. event days."""
    S = getattr(D, s)
    out = []
    for i in np.where(D.ok & D.us_event)[0]:
        for j, c in enumerate(D.ccy):
            if abs(D.tau[i, j]) > 0.05 and (abs(S[i, j]) > 0 or D.R[i] > 0):
                out.append(dict(label, date=D.dates[i].date().isoformat(), currency=c, tau=D.tau[i, j],
                                s=S[i, j], gamma=S[i, j] / D.tau[i, j], R=D.R[i]))
    return out


def profile_N(D, label, hs=(0, 1, 5, 10), s="s_att"):
    """Fit of the restricted model as a function of N-1 (the theory's number of partners)."""
    out = []
    for N1 in (2, 3, 5, 8, 14, 20, 30, 50, 100):
        for h in hs:
            tb, tt, sb, st, S, R = parts(D, s)
            f = LP.fit(D, [("lam_avg", tb - S / N1), ("lam_rel", tt + S / N1 - N1 * sb)], h, "unit")
            u = f["yd"] - f["Xall"] @ f["b_all"]
            out.append(dict(label, N_minus_1=N1, h=h, ssr=float((f["w"] * u ** 2).sum()),
                            lam_avg=f["b"][0], lam_rel=f["b"][1]))
    return out


def implied(est, label, N1):
    """Single-target responses (per 1pp bilateral tariff on one partner) implied by the estimates."""
    out = []
    e = est.set_index(["spec", "h", "coef"])
    for h in sorted(est["h"].unique()):
        if h < 0:
            continue
        def g(spec, c):
            try:
                return float(e.loc[(spec, h, c), "b"])
            except KeyError:
                return np.nan
        N = N1 + 1
        for src, la, lr in (("joint, R=0", g("joint", "lam_avg"), g("joint", "lam_rel")),
                            ("joint, R=1 (binary)", g("joint", "lam_avg_R1"), g("joint", "lam_rel_R1")),
                            ("separate (avg / rel FE)", g("avg", "lam_avg"), g("rel", "lam_rel")),
                            ("theory restricted", g("theory", "lam_avg"), g("theory", "lam_rel"))):
            gammas = (0.0, 0.5, 1.0) if src == "theory restricted" else (0.0,)
            for gm in gammas:
                out.append(dict(label, h=h, source=src, gamma=gm,
                                target=(1 - gm) * (la + (N - 2) * lr) / (N - 1),
                                bystander=(la - (1 + (N - 1) * gm) * lr) / (N - 1),
                                neer=la / (N - 1) - gm * (la + N * (N - 2) * lr) / (N - 1) ** 2,
                                lam_avg=la, lam_rel=lr))
    return out


# ----------------------------------------------------------------------------- figures
def fig_irf(est, path, label):
    specs = [("joint", "lam_avg", "lambda_avg, R=0"), ("joint", "lam_avg_R1", "lambda_avg, R=1"),
             ("joint", "lam_rel", "lambda_rel, R=0"), ("joint", "lam_rel_R1", "lambda_rel, R=1"),
             ("theory", "lam_avg", "lambda_avg, theory model"), ("theory", "lam_rel", "lambda_rel, theory model")]
    samples = ["pooled", "2018-2020", "2025"]
    fig, axes = plt.subplots(len(specs) // 2, 2, figsize=(11, 9), sharex=True)
    cols = {"pooled": "#1F3FD1", "2018-2020": "#D62728", "2025": "#2CA02C"}
    for ax, (spec, coef, title) in zip(axes.ravel(), specs):
        for smp in samples:
            g = est[(est["sample"] == smp) & (est["spec"] == spec) & (est["coef"] == coef)].sort_values("h")
            g = g[g["h"] >= 0]
            ax.plot(g["h"], g["b"], color=cols[smp], lw=1.5, marker="o", ms=2.5, label=smp)
            ax.fill_between(g["h"], g["b"] - 1.645 * g["se_dk"], g["b"] + 1.645 * g["se_dk"], color=cols[smp], alpha=0.1, lw=0)
        ax.axhline(0, color="#777777", lw=0.8)
        ax.set_title(title, fontsize=9, loc="left")
        ax.set_xscale("symlog", linthresh=10)
        ax.set_xticks([0, 2, 4, 6, 8, 10, 20, 40, 60])
        ax.set_xticklabels([0, 2, 4, 6, 8, 10, 20, 40, 60])
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    axes[0, 0].legend(fontsize=8, frameon=False)
    for ax in axes[-1]:
        ax.set_xlabel("business days after the event (log scale beyond 10)")
    fig.suptitle("%s: %% change in USD per 1pp tariff (increase = USD appreciation); bands = 90%% Driscoll-Kraay"
                 % label, fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_compare(cmp, path):
    """Leave-one-event-out R2 by horizon: rows = average / deviations, columns = samples."""
    c = cmp[(cmp["fit"] == "leave-one-event-out") & cmp["h"].between(0, 10)]
    short = dict(zip(MODELS, ["M1 aggregate shock, currency-specific (Ostry et al.)",
                              "M2 own bilateral tariff", "M3 avg + rel, binary R",
                              "M3q avg + rel, quantitative retaliation",
                              "M4 theory-restricted (2 parameters)"]))
    cols = dict(zip(MODELS, ["#7F7F7F", "#B8860B", "#1F4FD1", "#2CA02C", "#D62728"]))
    fig, axes = plt.subplots(2, 3, figsize=(13, 6.6), sharex=True)
    lo, hi = -1.0, 0.6
    for j, smp in enumerate(["pooled", "2018-2020", "2025"]):
        g = c[c["sample"] == smp]
        for i, (part, lab) in enumerate((("avg", "cross-currency average"), ("dev", "deviations from the average"))):
            ax = axes[i, j]
            for m in MODELS:
                x = g[g["model"] == m].groupby("h")[["sse_" + part, "sst_" + part]].sum()
                r2 = 1 - x["sse_" + part] / x["sst_" + part]
                ax.plot(r2.index, r2.clip(lower=lo), color=cols[m], lw=2 if m == list(MODELS)[-1] else 1.4,
                        marker="o", ms=3, label=short[m])
            ax.axhline(0, color="#555555", lw=0.8)
            ax.set_ylim(lo, hi)
            ax.grid(axis="y", color="#e6e6e6", lw=0.6)
            ax.set_title("%s: %s" % (smp, lab), fontsize=11, loc="left")
            ax.tick_params(labelsize=9.5)
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
            if j == 0:
                ax.set_ylabel("out-of-sample R²", fontsize=10)
            if i == 1:
                ax.set_xlabel("h (business days after the event)", fontsize=10)
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=3, fontsize=10, frameon=False)
    fig.text(0.995, 0.005, "values below −1 are drawn at −1", ha="right", fontsize=8.5, color="#555555")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(path, dpi=170)
    plt.close(fig)


# ----------------------------------------------------------------------------- main
def main():
    t0 = time.time()
    for d in (PP.PANEL, PP.RESULTS, PP.FIGURES):
        os.makedirs(d, exist_ok=True)
    fx = fetch_fx.load(extra=True)
    est_all, rep_all, test_all, jkt_all, cmp_all, diag_all, int_all, prof_all, imp_all, pdiag = [], [], [], [], [], [], [], [], [], []
    for pname, (cfg, kw) in PANELS.items():
        P = PD.build(cfg, **kw)
        PD.export(P, os.path.join(PP.PANEL, "%s.csv" % pname.replace("|", "_")))
        pdiag.append(dict(panel=pname, **P["diag"]))
        ccy = list(P["tau"].columns)
        variants = [("equal", "equal", "s_att")]
        if pname in MAIN:
            variants += [("trade", trade_weights(ccy), "s_att"), ("equal, s_con", "equal", "s_con")]
        for wname, wts, s in variants:
            for smp, ss in SAMPLES.items():
                D = LP.Data(P, fx, samples=ss, weights=wts)
                lab = dict(panel=pname, weights=wname, sample=smp)
                main_run = pname in MAIN and wname == "equal"
                specs = ["joint", "avg", "rel", "quant", "theory"] if wname != "trade" else ["joint", "avg", "rel"]
                hs = H_ALL if (main_run or wname == "trade") else [h for h in H_ALL if h >= 0]
                r, reps = estimate(D, lab, specs, hs, jk_specs=("joint", "rel", "theory") if main_run else (),
                                   jk_h=H_JK, s=s)
                est_all += r
                rep_all += reps
                if wname != "trade":
                    test_all += tests(D, lab, [h for h in hs if h >= 0], s=s)
                    if reps:
                        jkt_all += jk_tests(pd.DataFrame(reps), lab, D.tau.shape[1])
                    imp_all += implied(pd.DataFrame(r), lab, D.tau.shape[1])
                if main_run or (pname in MAIN and wname == "equal, s_con"):
                    cmp_all += compare(D, lab, list(range(0, 11)) + [20, 40, 60], s=s)
                if wname == "equal":
                    diag_all.append(diagnostics(D, lab, s))
                    int_all += intensity(D, lab, s)
                    if main_run:
                        prof_all += profile_N(D, lab, s=s)
            print("%-28s done (%.0fs)" % (pname, time.time() - t0))
    # pooled without the largest 2025 events (corrected)
    P = PD.build(C)
    for drop_n, drop in (("excl. 2 Apr, 9 Apr, 10 Apr 2025", ["2025-04-02", "2025-04-09", "2025-04-10"]),
                         ("excl. 2025-04-02..04-11", list(pd.bdate_range("2025-04-02", "2025-04-11").date.astype(str)))):
        D = LP.Data(P, fx, samples=SAMPLES["pooled"], drop_dates=drop)
        lab = dict(panel="corrected", weights="equal", sample="pooled " + drop_n)
        r, _ = estimate(D, lab, ["joint", "avg", "rel", "quant", "theory"], [h for h in H_ALL if h >= 0])
        est_all += r
        test_all += tests(D, lab, [h for h in H_ALL if h >= 0])
    # episode heterogeneity: pooled joint model with 2025 interactions (corrected and author)
    het = []
    for pname in MAIN:
        P = PD.build(PANELS[pname][0])
        D = LP.Data(P, fx, samples=SAMPLES["pooled"])
        d25 = (D.ep == "2025").astype(float)[:, None]
        for h in list(range(0, 11)) + [20, 40, 60]:
            rg = regs(D, "joint")
            rg2 = rg + [(n + "_x2025", x * d25) for n, x in rg]
            f = LP.fit(D, rg2, h, "unit")
            k = len(rg)
            Rm = np.hstack([np.zeros((k, k)), np.eye(k)])
            W, q = LP.wald(f["b"], f["V"], Rm)
            Rm2 = Rm[[0, 2]]
            W2, q2 = LP.wald(f["b"], f["V"], Rm2)
            het.append(dict(panel=pname, h=h, test_all_equal=W, df=q, p_all=1 - stats.chi2.cdf(W, q),
                            test_lambdas_equal=W2, p_lambdas=1 - stats.chi2.cdf(W2, q2),
                            **{n: b for n, b in zip(f["names"], f["b"])}))
    out = PP.RESULTS
    est = pd.DataFrame(est_all)
    est.to_csv(os.path.join(out, "estimates.csv"), index=False)
    pd.DataFrame(rep_all).to_csv(os.path.join(out, "jackknife_replicates.csv"), index=False)
    pd.DataFrame(test_all).to_csv(os.path.join(out, "tests.csv"), index=False)
    pd.DataFrame(jkt_all).to_csv(os.path.join(out, "tests_jackknife.csv"), index=False)
    cmp = pd.DataFrame(cmp_all)
    cmp.to_csv(os.path.join(out, "model_comparison.csv"), index=False)
    pd.concat(diag_all).to_csv(os.path.join(out, "leverage_by_episode.csv"), index=False)
    pd.DataFrame(int_all).to_csv(os.path.join(out, "retaliation_intensity.csv"), index=False)
    pd.DataFrame(prof_all).to_csv(os.path.join(out, "profile_N.csv"), index=False)
    pd.DataFrame(imp_all).to_csv(os.path.join(out, "implied_responses.csv"), index=False)
    pd.DataFrame(het).to_csv(os.path.join(out, "episode_heterogeneity.csv"), index=False)
    pd.DataFrame(pdiag).to_csv(os.path.join(PP.PANEL, "panel_diagnostics.csv"), index=False)
    for pname in MAIN:
        fig_irf(est[(est["panel"] == pname) & (est["weights"] == "equal")],
                os.path.join(PP.FIGURES, "irf_%s.png" % pname), pname + " database, equal weights")
    fig_compare(cmp[(cmp["panel"] == "corrected") & (cmp["weights"] == "equal")],
                os.path.join(PP.FIGURES, "model_comparison_corrected.png"))
    import report_tables
    report_tables.main()
    print("analysis done in %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
