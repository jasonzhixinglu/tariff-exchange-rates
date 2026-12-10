"""Section 5.1: subsequent tariff announcements inside the response window.

1. Frequency and magnitude of subsequent U.S. tariff and foreign retaliation shocks after each of the
   49 events, h = 1..10 business days; and the 'policy IRF': LP of the cumulative future shocks
   sum_{k=1..h} x_{t+k} on today's shocks (same regressors/controls as A, outcome replaced).
2. LP holding subsequent shocks fixed ('S'): A + sum_{k=1..h} tau_bar_{t+k}, sum s_bar_{t+k} (aggregate)
   or sum tau~_{j,t+k}, sum s~_{j,t+k} (relative). Also for the financially adjusted outcome ('DS').
   The future shocks may themselves respond to today's shock and to the exchange rate: this is a
   different object (response holding later policy fixed), not a preferred causal estimate.
3. Joint distributed lag ('DL'): daily change de_t on tau_{t-k}, s_{t-k}, k = 0..10 (+ A's controls,
   with h = 0); IRF(h) = sum_{k<=h} beta_k. Jackknife: delete rows [g, g+10] of event g.
4. Isolated events ('ISO'): shocks split by whether another event occurs in (t-3, t+10]; LP with both
   parts (same controls as A); the isolated coefficients are reported where enough events remain.

Outputs: results/sub_events.csv, sub_policy_irf.csv, rep_S.csv, rep_DS.csv, rep_DL.csv, rep_ISO.csv
"""
import numpy as np
import pandas as pd

import adjust as AD
import fc_common as C
import fin_data as FD
import lp_fc as L
from fc_common import F, LP, A

KMAX = 10


def fut_sum(x, h):
    """sum_{k=1..h} x_{t+k} within the sample (T x ...); zero beyond the sample end is never reached
    for 2018-20 because the panel's dates are contiguous business days and h <= 10 only needs
    shocks up to 2021-01-15, which are zero (no events after 2020-12-31 in the 2018-20 panel)."""
    out = np.zeros_like(x)
    T = x.shape[0]
    for k in range(1, h + 1):
        out[:T - k] += np.nan_to_num(x[k:])
    return out


def lag(x, k):
    out = np.zeros_like(x)
    if k == 0:
        return x.copy()
    out[k:] = x[:-k]
    return out


def custom_reps(D, build, hs, rows, events, sks=("Q",), drop_rows=None):
    cols = {}
    for sk in sks:
        for kind in ("avg", "rel"):
            for h in hs:
                Dx, regs, fe, keep = build(sk, kind, h)
                vals = []
                for g in [None] + list(events):
                    if g is None:
                        r = rows
                    elif drop_rows is not None:
                        r = rows & ~drop_rows(g)
                    else:
                        r = rows & (D.dates != g)
                    f = LP.fit(Dx, regs, h if drop_rows is None else 0, fe, rows=r)
                    vals.append(f["b"][:keep])
                vals = np.array(vals)
                for i, n in enumerate(f["names"][:keep]):
                    cols["%s_%s|%d|%s" % (sk, kind, h, n)] = vals[:, i]
    return pd.DataFrame(cols, index=pd.Index(["none"] + [g.date().isoformat() for g in events], name="dropped"))


def subsequent_table(D):
    ev = F.events(D)
    tb, tt, sb, st, S, R = A.parts(D, "s_con")
    tb, sb = tb[:, 0], sb[:, 0]
    isev = np.isin(D.dates, ev)
    rows = []
    for g in ev:
        i = int(np.where(D.dates == g)[0][0])
        for h in range(1, 11):
            w = slice(i + 1, i + 1 + h)
            rows.append(dict(event=g.date().isoformat(), h=h, n_events=int(isev[w].sum()),
                             tau_bar_own=np.nan_to_num(tb[i]), s_bar_own=np.nan_to_num(sb[i]),
                             sum_abs_tau_bar=float(np.abs(np.nan_to_num(tb[w])).sum()),
                             sum_abs_s_bar=float(np.abs(np.nan_to_num(sb[w])).sum()),
                             sum_tau_bar=float(np.nan_to_num(tb[w]).sum()), sum_s_bar=float(np.nan_to_num(sb[w]).sum())))
    return pd.DataFrame(rows)


def main():
    D = F.data()
    fin = L.Fin(D)
    rows = L.common_rows(D, fin)
    ev = F.events(D)
    tb, tt, sb, st, S, R = A.parts(D, "s_con")
    sub = subsequent_table(D)
    sub.to_csv(C.p_res("sub_events.csv"), index=False)
    agg = sub.groupby("h").agg(share_with_other=("n_events", lambda x: (x > 0).mean()), mean_n=("n_events", "mean"),
                               mean_abs_tau=("sum_abs_tau_bar", "mean"), mean_abs_s=("sum_abs_s_bar", "mean")).reset_index()
    agg["mean_abs_tau_own"] = np.abs(sub.groupby("h")["tau_bar_own"].apply(lambda x: x.abs().mean())).values
    agg["mean_abs_s_own"] = sub.groupby("h")["s_bar_own"].apply(lambda x: x.abs().mean()).values
    agg.to_csv(C.p_res("sub_summary.csv"), index=False)

    # policy IRF: cumulative future shocks on today's shocks (aggregate regression structure)
    cols = {}
    for nm, x in (("fut_tau_bar", tb), ("fut_s_bar", sb)):
        for h in range(1, 11):
            Y = fut_sum(np.nan_to_num(x), h)
            Dy = AD.outcome_data(D, D.L)
            Dy.y = (lambda hh, Y=Y: Y.repeat(len(D.ccy), axis=1))  # outcome replaced by future shocks
            vals = []
            for g in [None] + list(ev):
                r = rows if g is None else rows & (D.dates != g)
                Dx, regs, fe = F.spec_regs(D, "Q_avg")
                f = LP.fit(A.AvgData(Dy), regs, h, "unit", rows=r)
                vals.append(f["b"][:2])
            vals = np.array(vals)
            for i, n in enumerate(("on_tau_bar", "on_s_bar")):
                cols["%s|%d|%s" % (nm, h, n)] = vals[:, i]
    prep = pd.DataFrame(cols, index=["none"] + [g.date().isoformat() for g in ev])
    out = []
    for c in prep.columns:
        nm, h, n = c.split("|")
        out.append(dict(outcome=nm, h=int(h), coef=n, **C.jk_stat(prep, lambda r, c=c: r[c])))
    pd.DataFrame(out).to_csv(C.p_res("sub_policy_irf.csv"), index=False)
    print("policy irf done", flush=True)

    # 2. LP holding subsequent shocks fixed (original and financially adjusted outcome)
    fobj = fin
    days = AD.train_days(FD.load(), ev)
    finraw = FD.load()
    Bt, _ = AD.fit_loadings(finraw, FD.covered_set(finraw), days)
    Phi = AD.phi_matrix(finraw, FD.covered_set(finraw), Bt, F.fx().index)
    Dadj = AD.outcome_data(D, D.L - Phi)

    def build_S(Dy):
        def b(sk, kind, h):
            Dx, regs, fe = F.spec_regs(D, "%s_%s" % (sk, kind))
            k = len(regs)
            if kind == "avg":
                extra = [("fut_tau_bar", fut_sum(tb, h)), ("fut_s_bar", fut_sum(sb, h))]
                Dx = A.AvgData(Dy)
            else:
                extra = [("fut_tau_til", fut_sum(np.nan_to_num(tt), h)), ("fut_s_til", fut_sum(np.nan_to_num(st), h))]
                Dx = Dy
            return Dx, regs + extra, fe, k
        return b
    for name, Dy in (("S", D), ("DS", Dadj)):
        rep = custom_reps(D, build_S(Dy), C.HS, rows, ev, sks=("Q", "B"))
        rep.to_csv(C.p_res("rep_%s.csv" % name))
        print(name, "done", flush=True)

    # 3. joint distributed lag
    pos = {g: int(np.where(D.dates == g)[0][0]) for g in ev}

    def drop_rows(g):
        m = np.zeros(len(D.dates), bool)
        m[pos[g]:pos[g] + KMAX + 1] = True
        return m

    def build_DL(Dy):
        def b(sk, kind, h):
            Dx, regs, fe = F.spec_regs(D, "%s_%s" % (sk, kind))
            if kind == "avg":
                Dx = A.AvgData(Dy)
            else:
                Dx = Dy
            out = []
            for k in range(0, KMAX + 1):
                for n, x in regs:
                    out.append(("%s_L%d" % (n, k), lag(x, k)))
            return Dx, out, fe, len(out)
        return b
    for name, Dy in (("DL", D), ("DDL", Dadj)):
        raw = custom_reps(D, build_DL(Dy), [0], rows, ev, sks=("Q", "B"), drop_rows=drop_rows)
        # cumulate to IRFs in the standard column format
        cols = {}
        for c in raw.columns:
            key, _, nm = c.split("|")
            base_nm, k = nm.rsplit("_L", 1)
            for h in range(int(k), KMAX + 1):
                cc = "%s|%d|%s" % (key, h, base_nm)
                cols[cc] = cols.get(cc, 0) + raw[c].values
        rep = pd.DataFrame(cols, index=raw.index)
        rep.to_csv(C.p_res("rep_%s.csv" % name))
        print(name, "done", flush=True)

    # 4. isolated events
    isev = np.isin(D.dates, ev)
    iso = np.zeros(len(D.dates), bool)
    for g in ev:
        i = pos[g]
        others = isev[max(i - 3, 0):i].sum() + isev[i + 1:i + 1 + KMAX].sum()
        iso[i] = others == 0
    pd.DataFrame(dict(event=[g.date().isoformat() for g in ev], isolated=[bool(iso[pos[g]]) for g in ev])).to_csv(
        C.p_res("iso_events.csv"), index=False)
    m = iso[:, None].astype(float)

    def build_ISO(sk, kind, h):
        Dx, regs, fe = F.spec_regs(D, "%s_%s" % (sk, kind))
        out = [(n + "_iso", x * m) for n, x in regs] + [(n + "_non", x * (1 - m)) for n, x in regs]
        if kind == "avg":
            Dx = A.AvgData(D)
        return Dx, out, fe, len(out)
    rep = custom_reps(D, build_ISO, C.HS, rows, ev, sks=("Q",))
    rep.to_csv(C.p_res("rep_ISO.csv"))
    print("ISO done; isolated events:", int(iso.sum()), flush=True)


if __name__ == "__main__":
    main()
