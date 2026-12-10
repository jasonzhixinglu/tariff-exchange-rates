"""Implementation checks for the follow-up (section 7 of the brief). Writes results/validation.md.

  1. Event counts: reconciles the counts reported in the previous report.
  2. Bilateral shock construction: per-action bilateral shocks sum to the daily panel; announcement vs
     implementation coding in 2025.
  3. Sign conventions: e = 100 log(foreign per USD); hourly Yahoo quotes vs Fed H.10 noon rates.
  4. Theory: the linear retaliation mapping reproduces the paper's eqs. (retal-bilateral, retal-neer);
     the expectations extension (Models B, C, C') algebra.
  5. Timing: announcement times vs the H.10 noon fixing (needs inputs/announcement_times.csv).
  6. Foreign-only announcement dates in the quantitative-retaliation regressions.
"""
import os

import numpy as np
import pandas as pd

import actions as AC
import fu_common as F

L = []


def section(t):
    L.extend(["", "## " + t, ""])


def table(df, floatfmt="%.3f"):
    cols = list(df.columns)
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(floatfmt % v if isinstance(v, (float, np.floating)) else str(v) for v in r) + " |")
    L.extend(out + [""])


def check_counts():
    section("1. Event counts (reconciling the previous report)")
    rows = []
    for name in ("corrected", "author"):
        P = F.panel(name)
        day = P["day"]
        for smp in ("2018-2020", "2025"):
            d = day[day["sample"] == smp]
            D = F.data(name, sample=smp)
            us_all = int(d["us_event"].sum())
            unres = int((d["us_event"] & d["unresolved"]).sum())
            row_only = int((d["row_event"] & ~d["us_event"]).sum())
            rows.append(dict(database=name, sample=smp, us_event_days=us_all, unresolved=unres,
                             us_resolved=us_all - unres, foreign_action_days=int(d["row_event"].sum()),
                             foreign_only_days=row_only,
                             jk_clusters_s_con=len(F.events(D, "s_con")), jk_clusters_s_att=len(F.events(D, "s_att"))))
    df = pd.DataFrame(rows)
    table(df, "%d")
    L.append("The previous report's '53 U.S. event days' counts both samples including the four unresolved "
             "days; '37 / 12 U.S. events' in its leverage table are the resolved days by episode (37 + 12 + 4 = 53). "
             "Its jackknife used G = 43 / 12 clusters per episode = resolved U.S. days plus days whose *attributed* "
             "foreign retaliation (s_att) is non-zero. With retaliation on its own date (s_con, the baseline here) "
             "every foreign announcement day is a cluster: G = 49 for 2018-20 (37 U.S. days + 12 foreign-only days).")
    return df


def check_construction():
    section("2. Bilateral shock construction")
    at = AC.action_table("corrected")
    at["date"] = pd.to_datetime(at["event_date"])
    P = F.panel("corrected")
    us = at[at["side"] == "US"].groupby("date")[AC.CCY].sum(min_count=1)
    fo = at[at["side"] != "US"].groupby("date")[AC.CCY].sum(min_count=1)
    tau = P["tau"].loc[P["tau"].index.isin(us.index)]
    dif_t = (us.reindex(tau.index) - tau).abs().max().max()
    s = P["s_con"].loc[P["s_con"].index.isin(fo.index)]
    dif_s = (fo.reindex(s.index).fillna(0) - s).abs().max().max()
    L.append("Max |sum of per-action tau - panel tau| over resolved U.S. days: %.2e; same for s_con: %.2e."
             % (dif_t, dif_s))
    a25 = at[(at["event_date"] >= "2025-01-01")]
    impl = a25[a25["is_implementation"]]
    L.append("")
    L.append("2025 implementation components that repeat an earlier announcement (excluded from the news-only "
             "convention used for the 2025 event analysis): " + ", ".join(
                 "%s (%s)" % (r.action_id, r.event_date) for r in impl.itertuples()) + ".")
    L.append("")
    L.append("Liberation Day (U250402) is coded at the full Annex I rate on all imports from each partner "
             "(Annex II and Section 232 exclusions are not netted), e.g. tau_EUR = %.0fpp, tau_JPY = %.0fpp, "
             "tau_CNY = %.0fpp. This overstates the effective shock; the counterfactuals in section 5 report "
             "a 0.7 coverage scaling as a sensitivity." % tuple(
                 a25.set_index("action_id").loc["U250402", ["EUR", "JPY", "CNY"]]))
    return at


def check_signs():
    section("3. Sign conventions and hourly vs H.10 alignment")
    import fx_hourly as FH
    h = FH.load()
    fx = F.fx()
    rows = []
    for c in AC.CCY:
        # Yahoo quote at the noon ET fixing time (16:00/17:00 UTC depending on DST) vs H.10 noon
        d = fx["e_" + c].loc["2025-01-02":"2025-09-30"].dropna()
        idx = [pd.Timestamp(x.date().isoformat() + " 12:00", tz="America/New_York").tz_convert("UTC") for x in d.index]
        yq = h["e_" + c].reindex(h.index.union(idx)).ffill().reindex(idx).values
        lev = np.nanmedian(yq - d.values)
        dch = np.diff(d.values)
        ych = np.diff(yq)
        ok = ~np.isnan(dch) & ~np.isnan(ych)
        rows.append(dict(currency=c, median_level_gap=lev, corr_daily_changes=np.corrcoef(dch[ok], ych[ok])[0, 1],
                         n=int(ok.sum())))
    df = pd.DataFrame(rows)
    table(df)
    L.append("Both sources use e = 100 log(foreign currency per USD); a level gap near 0 and a correlation of daily "
             "changes near 1 confirm the sign and units. Increase = USD appreciation throughout; the paper's nu has "
             "the opposite sign (lambda_e = -lambda_paper).")


def check_theory():
    section("4. Theory: retaliation mapping and the expectations extension")
    rng = np.random.default_rng(0)
    errs = []
    for _ in range(200):
        n1 = int(rng.integers(2, 30))
        la, lr = rng.normal(size=2)
        g = rng.uniform(0, 1)
        ka, kr = F.theory_kappa(la, lr, n1)
        tau = 1.0
        e_k, e_o, ebar = F.single_partner(la, lr, ka, kr, tau=tau, s=g * tau, n1=n1)
        N = n1 + 1
        paper_k = (1 - g) * (la + (N - 2) * lr) / (N - 1)
        paper_o = (la - (1 + (N - 1) * g) * lr) / (N - 1)
        paper_neer = la / (N - 1) - g * (la + N * (N - 2) * lr) / (N - 1) ** 2
        errs.append(max(abs(e_k - paper_k), abs(e_o - paper_o), abs(ebar - paper_neer)))
    L.append("Linear symmetric retaliation map (e_k = lam_avg tau_bar + lam_rel tau_tilde_k + kap_avg s_bar + "
             "kap_rel s_tilde_k, with kap_rel = (lam_rel - lam_avg)/(N-1), kap_avg = -(N-1) lam_rel + "
             "(lam_rel - lam_avg)/(N-1)) vs the paper's target, bystander and NEER formulas (sec. 4.1, converted to "
             "e-units): max abs error over 200 random (N, lambdas, gamma) draws = %.1e. The map is the unique "
             "symmetric linear extension: symmetry leaves four coefficients (own/other tariff, own/other "
             "retaliation) and the paper's single-target formulas pin all four." % max(errs))
    # expectations extension
    errs_b, errs_c, errs_c2 = [], [], []
    for _ in range(200):
        n1 = 14
        la, lr, ka, kr = rng.normal(size=4)
        g, th = rng.uniform(0, 1, 2)
        tau = rng.normal(size=n1) * (rng.uniform(size=n1) < 0.4)
        s = rng.normal(size=n1) * (rng.uniform(size=n1) < 0.3)
        w = np.ones(n1) / n1

        def emap(t, x):
            tb, xb = w @ t, w @ x
            return la * tb + lr * (t - tb) + ka * xb + kr * (x - xb)
        Es = s + g * tau + th * (w @ s)                          # Model C
        e = emap(tau, Es)
        ebar, etil = w @ e, e - w @ e
        tb, sb = w @ tau, w @ s
        cf_bar = (la + g * ka) * tb + (1 + th) * ka * sb
        cf_til = (lr + g * kr) * (tau - tb) + kr * (s - sb)
        errs_c.append(max(abs(ebar - cf_bar), np.abs(etil - cf_til).max()))
        # C': additional retaliation phi * s_bar only by partners that have not retaliated (D_k = 1)
        D = (s == 0).astype(float)
        Es2 = s + g * tau + th * (w @ s) * D
        e2 = emap(tau, Es2)
        dbar = w @ D
        cf2_bar = (la + g * ka) * tb + (1 + th * dbar) * ka * sb
        cf2_til = (lr + g * kr) * (tau - tb) + kr * (s - sb) + th * kr * sb * (D - dbar)
        errs_c2.append(max(abs(w @ e2 - cf2_bar), np.abs(e2 - w @ e2 - cf2_til).max()))
    L.append("")
    L.append("Expectations extension, Delta E[s] = s + gamma tau + theta s_bar 1: closed forms "
             "Delta e_bar = (lam_avg + gamma kap_avg) tau_bar + (1 + theta) kap_avg s_bar and "
             "Delta e_tilde = (lam_rel + gamma kap_rel) tau_tilde + kap_rel s_tilde, max abs error %.1e. "
             "Model C' (additional retaliation theta s_bar only by the partners that have not retaliated, "
             "D_k = 1): Delta e_bar = (lam_avg + gamma kap_avg) tau_bar + (1 + theta d_bar) kap_avg s_bar and "
             "Delta e_tilde = (lam_rel + gamma kap_rel) tau_tilde + kap_rel [s_tilde + theta s_bar (D - d_bar)], "
             "max abs error %.1e." % (max(errs_c), max(errs_c2)))
    L.append("")
    L.append("Consistency with the paper: the extension only changes which tariff vector enters the paper's "
             "comparative statics (expected rather than announced); with the restricted kappas, "
             "kap_avg = -(N-1) lam_rel + (lam_rel - lam_avg)/(N-1), so expected broad retaliation depreciates the "
             "dollar iff lam_rel > -(lam_rel - lam_avg)/(N-1)^2, i.e. essentially iff lam_rel > 0 (paper: "
             "lam_rel < 0 in nu units under MML). The uniform theta term has no relative component, so it cannot "
             "move bilateral rates relative to the dollar's average (exact).")


def check_foreign_only():
    section("6. Foreign-only announcement dates in the quantitative retaliation regressions")
    D = F.data("corrected")
    S = np.nan_to_num(D.s_con)
    fo = D.ok & ~D.us_event & (np.abs(S).sum(axis=1) > 0)
    us_with_s = D.ok & D.us_event & (np.abs(S).sum(axis=1) > 0)
    L.append("2018-20, corrected, s_con: the estimation sample is every business day (%d days; shocks are zero "
             "on non-event days). Foreign-only announcement days in the sample: %d (all are jackknife clusters); "
             "U.S. event days that also carry a foreign announcement: %d. Under s_att, %d foreign actions are moved "
             "to the U.S. event they answer, so the foreign-only days drop to %d." % (
                 int(D.ok.sum()), int(fo.sum()), int(us_with_s.sum()),
                 int(F.panel("corrected")["diag"]["n_attributed"]),
                 int((D.ok & ~D.us_event & (np.abs(np.nan_to_num(D.s_att)).sum(axis=1) > 0)).sum())))


def check_timing():
    section("5. Announcement times vs the H.10 noon fixing")
    p = os.path.join(F.INTER, "events_2025.csv")
    if not os.path.exists(p):
        L.append("(events_2025.csv not yet built)")
        return
    ev = pd.read_csv(p)
    L.append("For each 2025 announcement the H.10 observation that first reflects it is the noon ET fixing on or "
             "after the announcement time. The previous analysis assigned each action to its calendar date, so "
             "announcements after noon ET (or on weekends) were credited to a fixing taken before they occurred:")
    L.append("")
    x = ev[ev["window"] == "h10"][["unit_id", "time_et", "pre_time_et", "time_basis", "calendar_date",
                                    "h10_from", "h10_to"]].copy()
    x["pre_time_et"] = x["pre_time_et"].fillna("")
    x["calendar_date_fixing_precedes_news"] = x["calendar_date"] != x["h10_to"]
    x["sourced_time"] = ~x["time_basis"].isin(["provisional", "approx"])
    table(x)
    L.append("")
    L.append("%d of %d units: the calendar-date fixing precedes the news (after noon ET or on a weekend). "
             "%d units have a sourced time, %d an approximate or unsourced time; %d use a separate pre-quote time "
             "(release time known only as an upper bound, or staged news)."
             % (x["calendar_date_fixing_precedes_news"].sum(), len(x), x["sourced_time"].sum(),
                (~x["sourced_time"]).sum(), (x["pre_time_et"] != "").sum()))
    w = ev[ev["window"] != "h10"].groupby("window")["contaminated_by_next_unit"].sum()
    L.append("")
    L.append("Hourly windows truncated at the next unit's start: " + ", ".join("%s %d" % kv for kv in w.items()) + ".")


def main():
    L.extend(["# Validation of the follow-up inputs (generated by validate.py)"])
    check_counts()
    check_construction()
    check_signs()
    check_theory()
    check_timing()
    check_foreign_only()
    open(os.path.join(F.RESULTS, "validation.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
