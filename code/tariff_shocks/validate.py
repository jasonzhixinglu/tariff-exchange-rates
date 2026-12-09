"""Validation report for both databases -> data/tariff_shocks/validation_report.md."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figures import plotted_markers  # noqa: E402
from paths import OUT, OUT_DIGITIZED, VARIANTS, variant_dirs  # noqa: E402

TOL = 0.005
NAME = {"author": "Author-matched database (`author/`)", "corrected": "Corrected database (`corrected/`)"}


def md(df, floatfmt="%.4f"):
    df = df.copy()
    for c in df.columns:
        if df[c].dtype.kind == "f":
            df[c] = df[c].map(lambda v: "" if pd.isna(v) else floatfmt % v)
    out = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    out += ["| " + " | ".join(str(r[c]).replace("|", "/") for c in df.columns) + " |" for _, r in df.iterrows()]
    return "\n".join(out)


def load(variant):
    out, _, _ = variant_dirs(variant)
    return {k: pd.read_csv(os.path.join(out, k + ".csv")) for k in
            ["event_actions", "event_tariff_shocks", "daily_tariff_shocks", "bilateral_tariff_shocks",
             "bilateral_tariff_coverage", "retaliation_links"]}


def shared_section(tab, dig, R):
    R += ["## 1. Event counts (Table A.1 and Figure 2)", ""]
    rows = []
    for panel, lab, claims in [("A", "2018-20", "BoE text: 46 days, 35 U.S., 19 RoW; 21 China / 14 world"),
                               ("B", "2025", "BoE text: 17 / 14 / 11; BoE intro: 13 U.S. / 10 RoW; CEPR v2: 16 / 13 / 11")]:
        t = tab[tab["panel"] == panel]
        rows.append(dict(sample=lab, days=len(t), us=int(t["has_us_action"].sum()), row=int(t["has_row_action"].sum()),
                         both=int(t["has_both"].sum()), weekend=int((~t["is_business_day"]).sum()), published_claims=claims))
    R += [md(pd.DataFrame(rows)), "",
          "Figure 2 markers: panel a %d (%d China, %d world), b %d, c %d, d %d." % (
              (dig.panel == "a").sum(), ((dig.panel == "a") & (dig.series == "US_vs_China")).sum(),
              ((dig.panel == "a") & (dig.series == "US_vs_World")).sum(), (dig.panel == "b").sum(),
              (dig.panel == "c").sum(), (dig.panel == "d").sum()), "",
          "* Table A.1 lists 19 RoW days for 2018-20; Figure 2b shows 18. China's increase on Saturday 1 Jun 2019 is "
          "in the table but not the figure.",
          "* For 2025 the table has 16 days (13 U.S., 11 RoW) while the BoE text says 17 / 14 / 11. The gap is probably "
          "one of the weekend actions (1 Feb, 5 Apr, 12 Apr 2025).", ""]


def variant_section(variant, d, dig, R, checks):
    ev, acts, dd = d["event_tariff_shocks"], d["event_actions"], d["daily_tariff_shocks"]
    bil, cov, lk = d["bilateral_tariff_shocks"], d["bilateral_tariff_coverage"], d["retaliation_links"]
    ins = ev[ev["in_sample"]]
    R += ["## %s" % NAME[variant], ""]
    us = ins[ins["side"] == "US"]
    cnt = []
    for s in ["2018-2020", "2025"]:
        u, r = us[us["sample"] == s], ins[(ins["side"] == "RoW") & (ins["sample"] == s)]
        cnt.append(dict(sample=s, us_event_days=u["event_date"].nunique(), us_event_rows=len(u),
                        china=int((u["us_scope"] == "China").sum()), world=int((u["us_scope"] == "World").sum()),
                        row_event_days=r["event_date"].nunique(),
                        not_in_table=int((ins[ins["sample"] == s]["in_table"] == 0).sum())))
    R += ["**Counts in the sample.**", "", md(pd.DataFrame(cnt)), ""]
    if variant == "author":
        c0 = cnt[0]
        ok = (c0["us_event_days"], c0["china"], c0["world"], c0["row_event_days"]) == (35, 21, 14, 18)
        checks.append((variant, "2018-20 sample: 35 U.S. days (21 China / 14 world), 18 RoW days as in Figure 2", ok))
    bd = bool(ins["is_business_day"].all()) and bool(pd.to_datetime(dd["date"]).dt.dayofweek.lt(5).all())
    checks.append((variant, "events and daily rows all on business days", bd))
    s = bil.groupby("action_id")["contribution_to_aggregate_pp"].sum(min_count=1)
    j = pd.DataFrame({"s": s, "a": acts.set_index("action_id")["shock_pp"].reindex(s.index)}).dropna()
    err = (j["s"] - j["a"]).abs().max()
    checks.append((variant, "partner contributions sum to the aggregate, no rescaling (max err %.1e)" % err, err < 1e-9))
    R += ["**Bilateral aggregation.** Max |sum of partner contributions − component shock| = %.1e pp over %d "
          "components. Coverage rows: %s." % (err, len(j), ", ".join("%s %d" % kv for kv in
                                                                    cov["coverage_status"].value_counts().items())), ""]
    R += ["**Denominators.**", "", md(acts.groupby(["imposing", "denominator_source"]).size()
                                      .rename("components").reset_index()), ""]

    usa = us[us["author_marker_filled"].notna()].copy()
    usa["author_filled"] = usa["author_marker_filled"].astype(str).str.lower().eq("true").astype(int)
    agree = int((usa["author_filled"] == usa["retaliation_baseline"]).sum())
    R += ["**Retaliation.** `retaliation_baseline` (%s) agrees with the authors' filled markers on %d of %d U.S. "
          "event rows that carry a marker." % (usa["retaliation_baseline_source"].iloc[0], agree, len(usa)), ""]
    dis = usa[usa["author_filled"] != usa["retaliation_baseline"]]
    if len(dis):
        R += [md(dis[["event_id", "us_scope", "author_filled", "retaliation_baseline", "retaliation_window",
                      "retaliation_targeted", "targeted_responders"]]), ""]
    m = lk[(lk["us_event_date"] == "2018-03-01") & (lk["foreign_event_date"] == "2018-03-07")]
    ok = len(m) == 1 and bool(m["in_7day_window"].iloc[0]) and bool(m["qualifies_targeted"].iloc[0])
    checks.append((variant, "1 Mar 2018 U.S. steel/aluminium linked to the 7 Mar 2018 EU response", ok))
    if len(m):
        R += ["Check, 1 Mar 2018 → 7 Mar 2018 EU: gap %s days, in window %s, EU targeted %s, narrative %s." % (
            m["day_gap"].iloc[0], m["in_7day_window"].iloc[0], m["responder_targeted"].iloc[0],
            m["narrative_link"].iloc[0]), ""]

    def v(date):
        return ins[(ins["event_date"] == date) & (ins["side"] == "US")]["shock_pp"].sum(min_count=1)
    b1, b2 = v("2018-03-01"), v("2025-04-02")
    checks.append((variant, "1 Mar 2018 ~ 0.3pp (%.3f)" % b1, abs(b1 - 0.3) < 0.02))
    checks.append((variant, "2 Apr 2025 ~ 14pp (%.2f)" % b2, abs(b2 - 14) < 0.5))

    pm = plotted_markers(variant)
    pid = {("US", "2018-2020"): "a", ("RoW", "2018-2020"): "b", ("US", "2025"): "c", ("RoW", "2025"): "d"}
    pm["panel"] = [pid[(a, b)] for a, b in zip(pm["side"], pm["sample"])]
    pm = pm.groupby(["panel", "date"]).agg(value_pp=("value_pp", lambda x: x.sum(min_count=len(x))),
                                           series=("series", lambda x: ";".join(x))).reset_index()
    c = pm.merge(dig[["panel", "date", "series", "value_pp"]], on=["panel", "date"], how="outer",
                 suffixes=("", "_author"))
    c["diff_pp"] = c["value_pp"] - c["value_pp_author"]
    c["match"] = np.select([c["value_pp_author"].isna(), c["value_pp"].isna(), c["diff_pp"].abs() <= TOL],
                           ["not in Figure 2", "missing here", "yes"], "no")
    _, audit, _ = variant_dirs(variant)
    c.sort_values(["panel", "date"]).to_csv(os.path.join(audit, "figure2_comparison.csv"), index=False)
    summ = c.groupby("panel")["match"].value_counts().unstack(fill_value=0).reset_index()
    R += ["**Against the authors' published values** (marker by marker, tolerance %.3f pp; U.S. legs of a split day "
          "are summed). Details: `%s/audit/figure2_comparison.csv`." % (TOL, variant), "", md(summ), ""]
    if variant == "author":
        n_ok = int((c["match"] == "yes").sum())
        checks.append((variant, "all 77 Figure 2 markers reproduced (%d)" % n_ok, n_ok == 77))
        cal = pd.read_csv(os.path.join(audit, "author_calibration.csv"))
        cal = cal[cal["treatment"] != "within tolerance: unchanged"]
        R += ["%d markers are reproduced by the rebuild as coded; the other %d are calibrated to the published value "
              "(`author/audit/author_calibration.csv`). The factor shows how far the rebuild is from the authors:"
              % (77 - len(cal), len(cal)), "",
              md(cal[["date", "side", "author_value_pp", "rebuilt_pp", "factor", "treatment"]], "%.3f"), ""]


def cross_section(A, C, R):
    R += ["## Differences between the two databases", "",
          "Every in-sample event whose value or retaliation flag differs. The corrected database's U.S. legs are "
          "shown summed and separately.", ""]
    ea, ec = A["event_tariff_shocks"], C["event_tariff_shocks"]
    ea, ec = ea[ea["in_sample"]], ec[ec["in_sample"]]
    ga = ea.groupby(["event_date", "imposing"]).agg(author_pp=("shock_pp", lambda x: x.sum(min_count=1)),
                                                     author_ret=("retaliation_baseline", "max")).reset_index()
    gc = ec.groupby(["event_date", "imposing"]).agg(
        corrected_pp=("shock_pp", lambda x: x.sum(min_count=1)),
        corrected_news_pp=("shock_news_pp", lambda x: x.sum(min_count=1)),
        corrected_ret=("retaliation_baseline", "max")).reset_index()
    for leg in ["China", "World"]:
        s = ec[ec["leg"] == leg].set_index(["event_date", "imposing"])["shock_pp"].rename("corrected_%s_pp" % leg.lower())
        gc = gc.merge(s.reset_index(), on=["event_date", "imposing"], how="left")
    m = ga.merge(gc, on=["event_date", "imposing"], how="outer")
    diff = (m["author_pp"] - m["corrected_pp"]).abs() > TOL
    rdiff = m["author_ret"].fillna(-1) != m["corrected_ret"].fillna(-1)
    m = m[diff | m["author_pp"].isna() | m["corrected_pp"].isna() | rdiff].sort_values(["event_date", "imposing"])
    R += [md(m[["event_date", "imposing", "author_pp", "corrected_pp", "corrected_china_pp", "corrected_world_pp",
                "corrected_news_pp", "author_ret", "corrected_ret"]], "%.3f"), "",
          "`author_ret` / `corrected_ret` = `retaliation_baseline` on U.S. rows. Reasons for each change are in the "
          "`variant_change` and `coding_note` columns of `*/event_actions.csv` and in DECISION_LOG.md §4.", ""]


def main():
    tab = pd.read_csv(os.path.join(OUT, "events_as_published.csv"))
    dig = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    R = ["# Validation report: Trading Blows databases", "",
         "Generated by `code/tariff_shocks/validate.py`. Two databases are built from the same base coding:", "",
         "* **author/**: matches the published sequence. It uses the authors' event list, China/world labels, "
         "retaliation markers and denominator conventions, and calibrates magnitudes to the digitized Figure 2 values "
         "where the rebuild differs.",
         "* **corrected/**: our preferred construction. It applies the authors' rules consistently, with weekend "
         "actions rolled forward, missed actions added, mixed U.S. days split into China and world legs, a US$ "
         "euro-area denominator, target-specific and direction-matched retaliation, and a news-only shock alongside.", "",
         "The authors' values are digitized from the vector graphics of Figure 2 (BoE SWP 1139). They appear only in "
         "`author_*` columns, in the author database's calibrated values (labelled `author-calibrated` / "
         "`author-digitized`), and in the comparison tables.", ""]
    shared_section(tab, dig, R)
    checks = []
    data = {v: load(v) for v in VARIANTS}
    for v in VARIANTS:
        variant_section(v, data[v], dig, R, checks)
    cross_section(data["author"], data["corrected"], R)
    R += ["## Check summary", "", md(pd.DataFrame(checks, columns=["database", "check", "passed"])), ""]
    R += ["## Remaining inputs needed", "",
          "1. **The authors' event file and code** (not public). It would replace the calibration factors in `author/` "
          "and explain the 2025 values, Canada's denominator, 5 Apr 2018 and 17 Sep 2018.",
          "2. **Affected-trade lists at HTS-8 level** (USTR Section 301 lists, Section 232 annexes, exclusions) with "
          "Census product-level imports, to replace the HS-4 Comtrade proxies.",
          "3. **Chinese retaliation lists by rate tier** for 23 Aug 2019, 11 Sep 2019 and 1 Jun 2019.",
          "4. **Canadian 2025 counter-tariff lists** (3 Apr autos, 9 Apr) and a Statistics Canada import denominator.",
          "5. **USMCA preference shares** (CBP) for the 6 Mar 2025 exemption.",
          "6. **EU 2025 rebalancing regulations** (12 Mar, 9 Apr).",
          "7. **A Census API key**, to rebuild partner imports from Census rather than IMF IMTS.", ""]
    path = os.path.join(OUT, "validation_report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(R))
    print("validation report:", path)
    for v, k, ok in checks:
        print(("PASS " if ok else "FAIL ") + "[%s] %s" % (v, k))


if __name__ == "__main__":
    main()
