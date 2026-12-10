"""Section 5: interpret 2025 with 2018-20 coefficients (Models A, B, C, C').

For every 2025 announcement unit and every (coefficient set, h, gamma, theta, variant):
  predicted e_bar, predicted deviation of directly affected currencies and of bystanders,
  with 90% intervals from the 2018-20 event-jackknife replicates (the prediction is recomputed with each
  replicate's coefficients; jackknife variance).
Observed responses: the short hourly window (baseline; compared with h = 0 coefficients) and the H.10 daily
window (robustness). Cumulative April escalation (2 Apr 16:00 ET -> 11 Apr): sum over units of predicted vs
observed short-window responses (observed sum = the announcement-window moves only, not the whole period).

theta*: for each foreign retaliation unit, the theta that equates the predicted and observed e_bar
(gamma fixed), and the implied extra retaliation per partner, theta* x s_bar (pp of each partner's
imports from the U.S.).
"""
import os

import numpy as np
import pandas as pd
from scipy import optimize

import counterfactual as CF
import fu_common as F

HS = [0, 1, 5]
CCY = None


def load():
    global CCY
    import actions as AC
    CCY = AC.CCY
    units = pd.read_csv(os.path.join(F.INPUTS, "units_2025.csv")).sort_values("time_et").reset_index(drop=True)
    content = pd.read_csv(os.path.join(F.INTER, "units_2025_content.csv")).set_index("unit_id").loc[units["unit_id"]]
    ev = pd.read_csv(os.path.join(F.INTER, "events_2025.csv"))
    bil = pd.read_csv(os.path.join(F.INTER, "events_2025_bilateral.csv"))
    U = [dict(unit_id=u, tau=content.loc[u, ["tau_" + c for c in CCY]].values.astype(float),
              s=content.loc[u, ["s_" + c for c in CCY]].values.astype(float)) for u in units["unit_id"]]
    return units, U, ev, bil


def jk_interval(vals):
    full, reps = vals[0], vals[1:]
    G = len(reps)
    se = np.sqrt((G - 1) / G * ((reps - reps.mean(axis=0)) ** 2).sum(axis=0))
    from scipy import stats
    q = stats.t.ppf(0.95, G - 1)
    return full, se, full - q * se, full + q * se


def run(variant_rep="baseline", scale_tau=1.0, label="baseline", weights="equal"):
    units, U, ev, bil = load()
    rep = pd.read_csv(os.path.join(F.RESULTS, "est2018_replicates_%s.csv" % variant_rep), index_col=0)
    affected = [(np.abs(u["tau"]) > 0.05) | (np.abs(u["s"]) > 0.05) for u in U]
    w = None
    if weights == "trade":
        tw = F.A.trade_weights(CCY)["2025"]
        w = (tw / tw.sum()).values
    rows, cum = [], []
    apr_mask = ((units["time_et"] >= "2025-04-02") & (units["time_et"] < "2025-04-11 17:00")).values
    for h in HS:
        sets = CF.coef_sets(rep, h)
        for cname, M in sets.items():
            grid = [("A", 0.0, 0.0, "C")] + [("B", g, 0.0, "C") for g in CF.GAMMAS if g > 0] + \
                   [("C", g, t, "C") for g in (0.0, 0.5) for t in CF.THETAS if t > 0] + \
                   [("C'", g, t, "C'") for g in (0.0, 0.5) for t in CF.THETAS if t > 0]
            for model, g, t, var in grid:
                preds = np.array([[(p[0], p[1]) for p in CF.predict(U, M[k], g, t, var, scale_tau, w)]
                                  for k in range(len(M))], dtype=object)
                ebar = np.array([[p[0] for p in row] for row in preds], dtype=float)       # (1+G) x units
                etil = np.array([[p[1] for p in row] for row in preds], dtype=object)
                tgt = np.array([[np.mean(etil[k][i][affected[i]]) if affected[i].any() else np.nan
                                 for i in range(len(U))] for k in range(len(M))], dtype=float)
                bys = np.array([[np.mean(etil[k][i][~affected[i]]) if (~affected[i]).any() else np.nan
                                 for i in range(len(U))] for k in range(len(M))], dtype=float)
                fe, se, lo, hi = jk_interval(ebar)
                cf_, cse, clo, chi = jk_interval(ebar[:, apr_mask].sum(axis=1))
                cum.append(dict(label=label, coefs=cname, h=h, model=model, gamma=g, theta=t, pred=cf_, pred_lo=clo,
                                pred_hi=chi, kap_avg=M[0][2], lam_avg=M[0][0], lam_rel=M[0][1]))
                ft, set_, lot, hit = jk_interval(tgt)
                fb, seb, lob, hib = jk_interval(bys)
                for i, u in enumerate(U):
                    rows.append(dict(label=label, coefs=cname, h=h, model=model, gamma=g, theta=t, unit_id=u["unit_id"],
                                     pred_e_bar=fe[i], pred_e_bar_lo=lo[i], pred_e_bar_hi=hi[i],
                                     pred_dev_targets=ft[i], pred_dev_targets_lo=lot[i], pred_dev_targets_hi=hit[i],
                                     pred_dev_bystanders=fb[i]))
    pr = pd.DataFrame(rows)
    # observed
    ob = ev[["unit_id", "window", "e_bar", "e_targets", "e_bystanders", "diff_targets_minus_bystanders"]].copy()
    if w is not None:  # trade-weighted average move
        b = bil.pivot_table(index=["unit_id", "window"], columns="currency", values="e")[CCY]
        W = np.broadcast_to(w, b.shape)
        okm = ~np.isnan(b.values)
        tw_bar = np.nansum(b.values * W, axis=1) / (W * okm).sum(axis=1)
        tb = pd.Series(tw_bar, index=b.index)
        ob["e_bar"] = [tb.get((u, wn), np.nan) for u, wn in zip(ob["unit_id"], ob["window"])]
    obs = ob.pivot(index="unit_id", columns="window")
    obs.columns = ["obs_%s_%s" % (a, b) for a, b in obs.columns]
    pr = pr.merge(obs, left_on="unit_id", right_index=True, how="left")
    pr["obs_dev_targets_short"] = pr["obs_e_targets_short"] - pr["obs_e_bar_short"]
    pr["obs_dev_targets_h10"] = pr["obs_e_targets_h10"] - pr["obs_e_bar_h10"]
    cum = pd.DataFrame(cum)
    aw = pr[pr["unit_id"].isin(units.loc[apr_mask, "unit_id"])].drop_duplicates("unit_id")
    cum["obs_windows_short"] = aw["obs_e_bar_short"].sum()
    cum["obs_windows_24h"] = aw["obs_e_bar_24h"].sum()
    cum["obs_total_apr2_to_apr11"] = total_move("2025-04-02 16:04", "2025-04-11 17:00", w)[0]
    return pr, units, U, ev, rep, cum


def theta_star(units, U, ev, rep, h=0, window="short", gamma=0.0, variant="C"):
    out = []
    obs = ev[ev["window"] == window].set_index("unit_id")
    for cname, M in CF.coef_sets(rep, h).items():
        for i, u in enumerate(units.itertuples()):
            if not u.retaliation:
                continue
            y = obs.loc[u.unit_id, "e_bar"]

            def f(t, k=0):
                return CF.predict(U, M[k], gamma, t, variant)[i][0] - y
            vals = []
            for k in range(len(M)):
                try:
                    vals.append(optimize.brentq(lambda t: f(t, k), -50, 200))
                except ValueError:
                    vals.append(np.nan)
            vals = np.array(vals)
            sbar = U[i]["s"][U[i]["s"] > 0].sum() / len(U[i]["s"])
            p0 = CF.predict(U, M[0], gamma, 0.0, variant)[i][0]
            out.append(dict(coefs=cname, h=h, window=window, gamma=gamma, variant=variant, unit_id=u.unit_id,
                            obs_e_bar=y, pred_A_e_bar=p0, s_bar=sbar, theta_star=vals[0],
                            theta_star_jk_median=np.nanmedian(vals[1:]),
                            theta_star_jk_p05=np.nanpercentile(vals[1:], 5), theta_star_jk_p95=np.nanpercentile(vals[1:], 95),
                            share_replicates_solvable=np.mean(~np.isnan(vals[1:])),
                            implied_extra_pp_per_partner=vals[0] * sbar if pd.notna(vals[0]) else np.nan,
                            kap_avg=M[0][2], rationalizable_theta_ge_0=bool(pd.notna(vals[0]) and vals[0] >= 0)))
    return pd.DataFrame(out)


def gamma_star(units, U, ev, rep, h=0, window="short"):
    """Model B at U.S. tariff announcements: the gamma (expected matching retaliation per pp of the U.S.
    tariff, by the targeted partner) that equates the predicted and observed e_bar of one unit, with the
    replicate distribution. Implied expected retaliation by partner j = gamma* x tau_j (pp of j's imports
    from the U.S.)."""
    out = []
    obs = ev[ev["window"] == window].set_index("unit_id")
    for cname, M in CF.coef_sets(rep, h).items():
        for i, u in enumerate(units.itertuples()):
            tb = U[i]["tau"].mean()
            if abs(tb) < 0.3 or u.retaliation:
                continue
            y = obs.loc[u.unit_id, "e_bar"]
            vals = []
            for k in range(len(M)):
                try:
                    vals.append(optimize.brentq(lambda g: CF.predict(U, M[k], g, 0.0, "C")[i][0] - y, 0.0, 20))
                except ValueError:
                    vals.append(np.nan)
            vals = np.array(vals)
            j = int(np.argmax(np.abs(U[i]["tau"])))
            out.append(dict(coefs=cname, h=h, window=window, unit_id=u.unit_id, tau_bar=tb, obs_e_bar=y,
                            pred_A_e_bar=CF.predict(U, M[0], 0.0, 0.0, "C")[i][0], lam_avg=M[0][0], kap_avg=M[0][2],
                            gamma_star=vals[0], gamma_star_jk_p05=np.nanpercentile(vals[1:], 5) if np.isfinite(vals[1:]).any() else np.nan,
                            gamma_star_jk_p95=np.nanpercentile(vals[1:], 95) if np.isfinite(vals[1:]).any() else np.nan,
                            share_replicates_solvable=np.mean(~np.isnan(vals[1:])),
                            largest_target=CCY[j], tau_largest=U[i]["tau"][j],
                            implied_expected_retaliation_largest_pp=vals[0] * U[i]["tau"][j] if pd.notna(vals[0]) else np.nan,
                            implied_CNY_pp=vals[0] * U[i]["tau"][CCY.index("CNY")] if pd.notna(vals[0]) else np.nan,
                            implied_EUR_pp=vals[0] * U[i]["tau"][CCY.index("EUR")] if pd.notna(vals[0]) else np.nan,
                            rationalizable_gamma_ge_0=bool(pd.notna(vals[0]))))
    return pd.DataFrame(out)


def cumulative_star(units, U, rep, h, targets):
    """The gamma (theta = 0, Model B) or theta (gamma = 0, Model C) in [0, 20] at which the summed predicted
    e_bar over the April escalation units equals an observed target; first root on a grid, refined by brentq.
    Also each replicate's root (share solvable, 5-95%). NaN = no value in [0, 20] fits."""
    apr = ((units["time_et"] >= "2025-04-02") & (units["time_et"] < "2025-04-11 17:00")).values
    grid = np.r_[np.arange(0, 2, 0.02), np.arange(2, 20.01, 0.25)]
    out = []
    for cname, M in CF.coef_sets(rep, h).items():
        for par in ("gamma", "theta"):
            def tot(x, k):
                g, t = (x, 0.0) if par == "gamma" else (0.0, x)
                return sum(p[0] for p, m in zip(CF.predict(U, M[k], g, t, "C"), apr) if m)
            for tname, y in targets.items():
                roots = []
                for k in range(len(M)):
                    v = np.array([tot(x, k) - y for x in grid])
                    sc = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
                    roots.append(optimize.brentq(lambda x: tot(x, k) - y, grid[sc[0]], grid[sc[0] + 1]) if len(sc) else np.nan)
                    if k == 0:
                        p0 = v[0] + y
                r = np.array(roots)
                ok = np.isfinite(r[1:])
                out.append(dict(coefs=cname, h=h, parameter=par, target=tname, observed=y, pred_at_0=p0,
                                star=r[0], share_replicates_solvable=ok.mean(),
                                jk_p05=np.percentile(r[1:][ok], 5) if ok.any() else np.nan,
                                jk_p95=np.percentile(r[1:][ok], 95) if ok.any() else np.nan))
    return pd.DataFrame(out)


def total_move(t0_et, t1_et, w=None):
    """Observed change in the (equal- or trade-) weighted average USD between two ET times (hourly, CNH for CNY)."""
    import events_2025 as EV
    import fx_hourly as FH
    h = FH.load()
    t0 = pd.Timestamp(t0_et).tz_localize("America/New_York").tz_convert("UTC")
    t1 = pd.Timestamp(t1_et).tz_localize("America/New_York").tz_convert("UTC")
    e = np.array([EV.asof(h["e_" + ("CNH" if c == "CNY" else c)], t1)[0] - EV.asof(h["e_" + ("CNH" if c == "CNY" else c)], t0)[0]
                  for c in CCY])
    w = np.ones(len(CCY)) / len(CCY) if w is None else w
    return float(np.nansum(w * e) / w[~np.isnan(e)].sum()), dict(zip(CCY, e))


def cumulative(pr, units, window="short", w=None):
    """Sum over the April escalation units (2 Apr 16:00 ET .. 11 Apr) of predicted and observed e_bar, and
    the observed total move over the whole period (including drift between announcements)."""
    apr = units[(units["time_et"] >= "2025-04-02") & (units["time_et"] < "2025-04-11 17:00")]["unit_id"]
    x = pr[pr["unit_id"].isin(apr)]
    g = x.groupby(["label", "coefs", "h", "model", "gamma", "theta"]).agg(
        pred=("pred_e_bar", "sum"), pred_lo=("pred_e_bar_lo", "sum"), pred_hi=("pred_e_bar_hi", "sum"),
        obs_windows=("obs_e_bar_%s" % window, "sum"), n_units=("unit_id", "count")).reset_index()
    g["obs_total_apr2_16h_to_apr11_17h"] = total_move("2025-04-02 16:04", "2025-04-11 17:00", w)[0]
    return g


def _tw():
    tw = F.A.trade_weights(CCY)["2025"]
    return (tw / tw.sum()).values


def main():
    allp, ths, cums, gs, cs = [], [], [], [], []
    for lab, var, sc in (("baseline", "baseline", 1.0), ("coverage 0.7", "baseline", 0.7), ("trade weights", "trade", 1.0),
                         ("author db coefs", "author", 1.0)):
        pr, units, U, ev, rep, cum = run(var, sc, lab, "trade" if var == "trade" else "equal")
        allp.append(pr)
        cums.append(cum)
        if lab == "baseline":
            for h in HS:
                for g in (0.0, 0.5):
                    for v in ("C", "C'"):
                        ths.append(theta_star(units, U, ev, rep, h, "short", g, v))
            ths.append(theta_star(units, U, ev, rep, 0, "h10", 0.0, "C"))
            for h in HS:
                gs.append(gamma_star(units, U, ev, rep, h, "short"))
                cs.append(cumulative_star(units, U, rep, h, {"total Apr 2 16:04 -> Apr 11 17:00": cum["obs_total_apr2_to_apr11"].iloc[0],
                                                             "sum of short windows": cum["obs_windows_short"].iloc[0]}))
            gs.append(gamma_star(units, U, ev, rep, 0, "h10"))
    pd.concat(allp).to_csv(os.path.join(F.RESULTS, "cf_predictions.csv"), index=False)
    pd.concat(ths).to_csv(os.path.join(F.RESULTS, "cf_theta_star.csv"), index=False)
    pd.concat(cums).to_csv(os.path.join(F.RESULTS, "cf_cumulative_april.csv"), index=False)
    pd.concat(gs).to_csv(os.path.join(F.RESULTS, "cf_gamma_star.csv"), index=False)
    pd.concat(cs).to_csv(os.path.join(F.RESULTS, "cf_cumulative_star.csv"), index=False)


if __name__ == "__main__":
    main()
