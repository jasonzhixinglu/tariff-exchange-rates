"""Build component-, event-, daily- and partner-level tariff shocks (equation 1).

    shock_{i,t} = sum_k  rate_k (pp) * affected_imports_k / total_imports_i

Inputs (hand-coded, data/tariff_shocks/inputs/):
    action_coding.csv          one row per identifiable action / tariff component
    retaliation_narrative.csv  narrative links from foreign actions to U.S. actions
    sources.csv                source registry
plus the cached raw data read through data_loaders.py and the outputs of
extract_table_a1.py and digitize_figure2.py.

Outputs (data/tariff_shocks/): event_actions.csv, event_tariff_shocks.csv,
daily_tariff_shocks.csv, bilateral_tariff_shocks.csv,
daily_bilateral_tariff_shocks.csv, bilateral_tariff_coverage.csv,
retaliation_links.csv, and audit/*.csv.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_loaders as L  # noqa: E402
from paths import INPUTS, OUT, OUT_AUDIT, OUT_DIGITIZED  # noqa: E402

ECON = {"US": "US", "CN": "CN", "EU": "EA", "CA": "CA"}  # imposing -> eq. (1) economy
STATUS_RANK = {"author-provided": 0, "reconstructed": 1, "approximate": 2, "unresolved": 3}
WINDOW_DAYS = 7
SAMPLES = [("2018-2020", "2018-01-01", "2020-12-31"), ("2025", "2025-01-01", "2025-04-11")]
CORE_PARTNERS = ["CHN", "CAN", "MEX", "EU", "JPN", "KOR", "TWN", "VNM", "IND", "GBR", "CHE",
                 "TUR", "BRA", "ARG", "AUS", "THA", "MYS", "RUS"]


def _codes(spec):
    return [c for c in spec.split(";") if c]


def _parse_alloc(s):
    parts = s.split(":")
    kind = parts[0]
    opts = {}
    for p in parts[1:]:
        if "=" in p:
            k, v = p.split("=", 1)
            opts[k] = _codes(v)
    return kind, parts, opts


def allocate(row):
    """Return (list of (partner, affected_usd_bn, rate_pp), aggregate_affected_bn, notes)."""
    ts = pd.Timestamp(row["event_date"])
    kind, parts, opts = _parse_alloc(row["allocation"])
    share = float(row["coverage_share"]) if pd.notna(row["coverage_share"]) else 1.0
    rate = row["rate_signed_pp"]
    val_usd, fx = L.to_usd(row["affected_value"], row["affected_currency"], ts)
    note = "" if fx is None else "converted at %.4f %s/USD (%s avg)" % (fx, row["affected_currency"], ts.strftime("%Y-%m"))
    out = []
    if kind == "single":
        out = [(parts[1], val_usd * share if pd.notna(val_usd) else np.nan, rate)]
    elif kind == "imports":
        out = [(parts[1], L.us_imports_ttm(parts[1], ts) * share, rate)]
    elif kind == "row_imports":
        out = [("USA", L.row_imports_from_us_ttm(parts[1], ts) * share, rate)]
    elif kind == "imports_less":
        p, groups, year = parts[1], _codes(parts[2]), int(parts[3])
        less, _ = L.proxy_values(groups, year, only=[p])
        out = [(p, (L.us_imports_ttm(p, ts) - float(less.sum())) * share, rate)]
        note += "; TTM imports less %s proxies (%d)" % ("+".join(groups), year)
    elif kind in ("proxy", "proxy_value"):
        groups, year = _codes(parts[1]), int(parts[2])
        sub, world = L.proxy_values(groups, year, only=opts.get("only"), except_=opts.get("except"))
        if kind == "proxy_value":
            alloc = sub
        elif pd.notna(row["affected_value"]):          # distribute narrative subset total
            alloc = sub / sub.sum() * val_usd
        else:                                            # scale shares to narrative world total
            alloc = sub / world * float(row["proxy_world_total_bn"])
        out = [(p, v * share, rate) for p, v in alloc.items()]
    elif kind == "annex1":
        mode = parts[1]
        rates = L.annex1_rates()
        s = L.imts_us_by_partner()
        partners = sorted(set(s.index.get_level_values(0)))
        partners = [p for p in partners if len(p) == 3 and p.isalpha() and p not in ("CAN", "MEX", "USA")]
        for p in partners:
            m = L.us_imports_ttm(p, ts)
            if not (m > 0):
                continue
            r = rates.get(p, 10)
            if mode == "impose":
                out.append((p, m * share, float(r)))
            elif mode == "pause" and p != "CHN" and r > 10:
                sign = -1.0
                out.append((p, m * share, sign * (r - 10)))
        note += "; Annex I rates (10% where not listed); Canada, Mexico excluded"
    elif kind == "aggregate_only":
        return [], (val_usd * share if pd.notna(val_usd) else np.nan), note
    else:
        raise ValueError("unknown allocation " + row["allocation"])
    agg = float(np.nansum([v for _, v, _ in out])) if out else np.nan
    if out and all(pd.isna(v) for _, v, _ in out):
        agg = np.nan
    return out, agg, note.strip("; ")


def build_components(coding):
    comp_rows, part_rows = [], []
    for _, r in coding.iterrows():
        ts = pd.Timestamp(r["event_date"])
        econ = ECON[r["imposing"]]
        D, Dlab = L.denominator(r["imposing"], ts, "author")
        Dalt, Dalt_lab = L.denominator(r["imposing"], ts, "usd_quarterly" if r["imposing"] != "US" else "ttm")
        parts, agg, note = allocate(r)
        resolved = r["magnitude_status"] != "unresolved"
        if parts:
            revenue = float(np.nansum([v * rp / 100.0 for _, v, rp in parts])) if resolved else np.nan
            if any(pd.isna(rp) for _, _, rp in parts):
                revenue = np.nan
        else:
            revenue = agg * r["rate_signed_pp"] / 100.0 if resolved and pd.notna(r["rate_signed_pp"]) else np.nan
        shock = 100.0 * revenue / D if pd.notna(revenue) else np.nan
        shock_alt = 100.0 * revenue / Dalt if pd.notna(revenue) else np.nan
        inc = (r["rate_new_pct"] - r["rate_prior_pct"]) if pd.notna(r["rate_new_pct"]) and pd.notna(r["rate_prior_pct"]) else np.nan
        comp_rows.append(dict(
            r.to_dict(), economy=econ, rate_increment_pp=inc,
            affected_imports_usd_bn=agg, tariff_revenue_usd_bn=revenue,
            denominator_usd_bn=D, denominator_source=Dlab, shock_pp=shock,
            denominator_alt_usd_bn=Dalt, denominator_alt_source=Dalt_lab, shock_alt_pp=shock_alt,
            n_partners=len(parts), allocation_note=note))
        for p, v, rp in parts:
            if r["side"] == "US":
                pden = L.us_imports_ttm(p, ts)
            else:
                pden = L.row_imports_from_us_ttm({"CN": "CN", "CA": "CA", "EU": "EU"}[r["imposing"]], ts)
            rev = v * rp / 100.0 if resolved and pd.notna(v) and pd.notna(rp) else np.nan
            part_rows.append(dict(
                action_id=r["action_id"], row_id=r["row_id"], event_date=r["event_date"],
                side=r["side"], imposing=r["imposing"], economy=econ, us_scope=r["us_scope"],
                partner=p, eu_member=p in L.EU28, action_type=r["action_type"],
                direction=r["direction"], products=r["products"], rate_signed_pp=rp,
                affected_imports_usd_bn=v, tariff_revenue_usd_bn=rev,
                partner_imports_ttm_usd_bn=pden,
                bilateral_shock_pp=100.0 * rev / pden if pd.notna(rev) and pden else np.nan,
                aggregate_denominator_usd_bn=D,
                contribution_to_aggregate_pp=100.0 * rev / D if pd.notna(rev) else np.nan,
                in_table=r["in_table"], in_baseline=r["in_baseline"],
                magnitude_status=r["magnitude_status"], allocation=r["allocation"]))
    return pd.DataFrame(comp_rows), pd.DataFrame(part_rows)


def worst_status(s):
    s = [x for x in s if isinstance(x, str)]
    return max(s, key=lambda x: STATUS_RANK[x]) if s else ""


def event_level(comp, table, digit):
    base = comp[comp["in_baseline"] == 1]
    rows = []
    for (date, imposing), g in comp.groupby(["event_date", "imposing"]):
        gb = g[g["in_baseline"] == 1]
        unresolved = gb["shock_pp"].isna()
        sc = gb["us_scope"].dropna().unique().tolist()
        rows.append(dict(
            event_date=date, imposing=imposing, economy=ECON[imposing],
            side="US" if imposing == "US" else "RoW",
            row_id=";".join(sorted(set(g["row_id"].dropna()))),
            in_table=int(g["in_table"].max()), n_components=len(g), n_baseline_components=len(gb),
            action_ids=";".join(g["action_id"]),
            us_scope=("China" if sc == ["China"] else "World") if imposing == "US" and sc else "",
            direction=int(np.sign(gb["shock_pp"].sum())) if len(gb) and gb["shock_pp"].notna().any()
            else int(np.sign(g["direction"].sum())),
            shock_pp=gb["shock_pp"].sum(min_count=1),
            shock_pp_complete=gb["shock_pp"].sum() if len(gb) and not unresolved.any() else np.nan,
            shock_alt_pp=gb["shock_alt_pp"].sum(min_count=1),
            tariff_revenue_usd_bn=gb["tariff_revenue_usd_bn"].sum(min_count=1),
            has_unresolved_component=bool(unresolved.any()),
            magnitude_status=worst_status(gb["magnitude_status"]),
            denominator_usd_bn=g["denominator_usd_bn"].iloc[0], denominator_source=g["denominator_source"].iloc[0],
            exclusion_reason="; ".join(sorted(set(g.loc[g["in_baseline"] == 0, "exclusion_reason"].dropna()))),
        ))
    ev = pd.DataFrame(rows)
    ev["date"] = pd.to_datetime(ev["event_date"])
    ev["is_business_day"] = ev["date"].dt.dayofweek < 5
    ev["sample"] = ""
    for name, a, b in SAMPLES:
        ev.loc[(ev["date"] >= a) & (ev["date"] <= b), "sample"] = name
    ev["in_sample"] = (ev["in_table"] == 1) & ev["is_business_day"] & (ev["sample"] != "")
    # author markers (digitized, kept as reference columns only)
    d_us = digit[digit["side"] == "US"].set_index("date")
    d_row = digit[digit["side"] == "RoW"].set_index("date")
    ev["author_marker_series"] = [
        (d_us if s == "US" else d_row)["series"].get(d, "") for d, s in zip(ev["event_date"], ev["side"])]
    ev["author_marker_filled"] = [
        (d_us if s == "US" else d_row)["filled"].get(d, np.nan) for d, s in zip(ev["event_date"], ev["side"])]
    return ev.sort_values(["date", "side", "imposing"]).reset_index(drop=True)


def retaliation(ev, comp, narr):
    """Retaliation links and indicators for U.S. event days."""
    us = ev[(ev["side"] == "US")].copy()
    fa = comp[comp["side"] == "RoW"].copy()
    fa["date"] = pd.to_datetime(fa["event_date"])
    narr_map = {}
    for _, n in narr.iterrows():
        for u in _codes(n["us_action_ids"]):
            narr_map.setdefault(n["foreign_action_id"], []).append((u, n))
    us_action_date = comp.set_index("action_id")["event_date"].to_dict()
    links = []
    for _, u in us.iterrows():
        t = u["date"]
        uids = set(u["action_ids"].split(";"))
        cand = fa[(fa["date"] >= t) & (fa["date"] <= t + pd.Timedelta(days=WINDOW_DAYS))]
        narr_f = [f for f, lst in narr_map.items() if any(x[0] in uids for x in lst)]
        cand = pd.concat([cand, fa[fa["action_id"].isin(narr_f) & ~fa["action_id"].isin(cand["action_id"])]])
        for _, f in cand.iterrows():
            gap = (f["date"] - t).days
            in_win = 0 <= gap <= WINDOW_DAYS
            nl = [x for x in narr_map.get(f["action_id"], []) if x[0] in uids]
            # other U.S. event days that could also be the trigger (within 7 days before the response)
            others = us[(us["date"] <= f["date"]) & (us["date"] >= f["date"] - pd.Timedelta(days=WINDOW_DAYS))
                        & (us["date"] != t) & us["in_sample"]]
            if nl:
                unc = "low" if nl[0][1]["link_strength"] == "explicit" else "medium"
            else:
                unc = "high" if len(others) else "medium"
            links.append(dict(
                us_event_date=u["event_date"], us_action_ids=u["action_ids"], us_scope=u["us_scope"],
                us_in_sample=u["in_sample"], us_shock_pp=u["shock_pp"],
                foreign_action_id=f["action_id"], foreign_event_date=f["event_date"],
                responding_economy=f["imposing"], foreign_direction=f["direction"],
                foreign_action_type=f["action_type"], foreign_in_table=f["in_table"],
                foreign_is_business_day=f["date"].dayofweek < 5,
                day_gap=gap, in_7day_window=in_win, same_day=gap == 0,
                narrative_link=bool(nl),
                narrative_strength=nl[0][1]["link_strength"] if nl else "",
                narrative_evidence=nl[0][1]["evidence"] if nl else "",
                narrative_source=nl[0][1]["source"] if nl else "",
                other_candidate_us_events=";".join(others["event_date"]),
                attribution_uncertainty=unc,
                foreign_shock_pp=f["shock_pp"], foreign_shock_alt_pp=f["shock_alt_pp"],
                foreign_tariff_revenue_usd_bn=f["tariff_revenue_usd_bn"],
                foreign_magnitude_status=f["magnitude_status"],
                foreign_source=f["source"]))
    lk = pd.DataFrame(links)
    lk.insert(0, "link_id", ["RL%04d" % (i + 1) for i in range(len(lk))])
    # each foreign action counted once when aggregating: first link by date is primary
    lk = lk.sort_values(["foreign_action_id", "us_event_date"])
    lk["primary_link_for_foreign_action"] = ~lk.duplicated("foreign_action_id")
    lk["n_links_for_foreign_action"] = lk.groupby("foreign_action_id")["link_id"].transform("count")
    lk = lk.sort_values(["us_event_date", "foreign_event_date", "foreign_action_id"]).reset_index(drop=True)

    # indicators per U.S. event day
    ind = []
    for _, u in us.iterrows():
        g = lk[lk["us_event_date"] == u["event_date"]]
        qual = g[g["in_7day_window"] & (g["foreign_in_table"] == 1) & g["responding_economy"].isin(["CN", "EU", "CA"])]
        win = int(len(qual) > 0)
        win_any = int((g["in_7day_window"]).any())
        nar = int(g["narrative_link"].any())
        auth = u["author_marker_filled"]
        ind.append(dict(event_date=u["event_date"],
                        retaliation_window=win,
                        retaliation_window_incl_nontable=win_any,
                        retaliation_narrative=nar,
                        retaliation_baseline=int(auth) if pd.notna(auth) else win,
                        retaliation_baseline_source="author Figure 2 marker" if pd.notna(auth) else "7-day window rule",
                        n_window_foreign_actions=len(qual),
                        window_responders=";".join(sorted(qual["responding_economy"].unique())),
                        n_narrative_links=int(g["narrative_link"].sum())))
    return lk, pd.DataFrame(ind)


def coverage(comp, parts):
    rows = []
    for _, r in comp.iterrows():
        kind, p, opts = _parse_alloc(r["allocation"])
        pr = parts[parts["action_id"] == r["action_id"]]
        for _, x in pr.iterrows():
            rows.append(dict(action_id=r["action_id"], event_date=r["event_date"], imposing=r["imposing"],
                             partner=x["partner"], coverage_status="confirmed_target",
                             magnitude_available=pd.notna(x["tariff_revenue_usd_bn"]),
                             basis=r["allocation"], note=""))
        if r["side"] == "RoW":
            continue
        excl = []
        if kind in ("proxy", "proxy_value") and "except" in opts:
            excl = L.expand(opts["except"])
        if kind == "annex1":
            excl = ["CAN", "MEX"]
        for e in excl:
            rows.append(dict(action_id=r["action_id"], event_date=r["event_date"], imposing=r["imposing"],
                             partner=e, coverage_status="confirmed_untariffed", magnitude_available=True,
                             basis=r["allocation"], note="explicitly excluded or exempt (zero exposure)"))
        if kind in ("single", "imports", "imports_less") or (kind in ("proxy", "proxy_value") and "only" in opts):
            rows.append(dict(action_id=r["action_id"], event_date=r["event_date"], imposing=r["imposing"],
                             partner="ALL_OTHER", coverage_status="confirmed_untariffed", magnitude_available=True,
                             basis=r["allocation"], note="action applies only to the listed partner(s)"))
        if kind == "aggregate_only":
            rows.append(dict(action_id=r["action_id"], event_date=r["event_date"], imposing=r["imposing"],
                             partner="UNALLOCATED", coverage_status="unresolved", magnitude_available=False,
                             basis=r["allocation"], note="partner allocation unknown; kept at aggregate level"))
    cov = pd.DataFrame(rows)
    # partner rows with unresolved magnitude
    cov.loc[(cov["coverage_status"] == "confirmed_target") & ~cov["magnitude_available"], "coverage_status"] = \
        "confirmed_target_magnitude_unresolved"
    return cov


def business_days(a, b):
    return pd.bdate_range(a, b)


def daily(ev, ind):
    days = []
    for name, a, b in SAMPLES:
        for d in business_days(a, b):
            days.append((d, name))
    D = pd.DataFrame(days, columns=["date", "sample"])
    insample = ev[ev["in_sample"]]
    def col(mask, field="shock_pp"):
        s = insample[mask].groupby("date")[field].sum(min_count=1)
        return s
    out = D.copy()
    us = insample["imposing"] == "US"
    for name, mask in [("us_shock_pp", us), ("us_china_shock_pp", us & (insample["us_scope"] == "China")),
                       ("us_world_shock_pp", us & (insample["us_scope"] == "World")),
                       ("cn_shock_pp", insample["imposing"] == "CN"), ("ea_shock_pp", insample["imposing"] == "EU"),
                       ("ca_shock_pp", insample["imposing"] == "CA")]:
        s = col(mask)
        out[name] = out["date"].map(s).fillna(0.0)
        # unresolved event magnitudes stay missing
        nan_days = insample[mask & insample["shock_pp"].isna()]["date"]
        out.loc[out["date"].isin(nan_days), name] = np.nan
    for name, mask in [("us_shock_alt_pp", us), ("cn_shock_alt_pp", insample["imposing"] == "CN"),
                       ("ea_shock_alt_pp", insample["imposing"] == "EU"), ("ca_shock_alt_pp", insample["imposing"] == "CA")]:
        s = col(mask, "shock_alt_pp")
        out[name] = out["date"].map(s).fillna(0.0)
    out["us_event"] = out["date"].isin(insample[us]["date"]).astype(int)
    out["row_event"] = out["date"].isin(insample[~us]["date"]).astype(int)
    out["us_event_scope"] = out["date"].map(insample[us].set_index("date")["us_scope"]).fillna("")
    out["us_has_unresolved_component"] = out["date"].map(
        insample[us].set_index("date")["has_unresolved_component"]).fillna(False).astype(bool)
    i2 = ind.copy()
    i2["date"] = pd.to_datetime(i2["event_date"])
    for c in ["retaliation_baseline", "retaliation_window", "retaliation_narrative"]:
        out[c] = out["date"].map(i2.set_index("date")[c])
        out.loc[out["us_event"] == 1, c] = out.loc[out["us_event"] == 1, c].fillna(0)
        out[c] = out[c].astype("Int64")
    out["retaliation_baseline_source"] = out["date"].map(i2.set_index("date")["retaliation_baseline_source"]).fillna("")
    out["date"] = out["date"].dt.date.astype(str)
    return out


def daily_bilateral(parts, ev, cov):
    """Business-day panel for core partners: rows (date, imposing, partner)."""
    ins = ev[ev["in_sample"]][["event_date", "imposing"]]
    p = parts[parts["in_baseline"] == 1].merge(ins, on=["event_date", "imposing"])
    p = p.copy()
    p["partner_key"] = np.where(p["eu_member"] & (p["side"] == "US"), "EU", p["partner"])
    # EU aggregate bilateral: sum revenue over members / EU imports
    agg = p.groupby(["event_date", "imposing", "partner_key"]).agg(
        tariff_revenue_usd_bn=("tariff_revenue_usd_bn", lambda x: x.sum(min_count=len(x))),
        contribution_to_aggregate_pp=("contribution_to_aggregate_pp", lambda x: x.sum(min_count=len(x)))).reset_index()
    unres_days = set(cov[(cov["coverage_status"] == "unresolved")]["event_date"])
    rows = []
    for name, a, b in SAMPLES:
        for d in business_days(a, b):
            ds = d.date().isoformat()
            for imp, plist in [("US", CORE_PARTNERS), ("CN", ["USA"]), ("EU", ["USA"]), ("CA", ["USA"])]:
                for pk in plist:
                    g = agg[(agg["event_date"] == ds) & (agg["imposing"] == imp) & (agg["partner_key"] == pk)]
                    is_event = ((ins["event_date"] == ds) & (ins["imposing"] == imp)).any()
                    if len(g):
                        rev = g["tariff_revenue_usd_bn"].iloc[0]
                        contrib = g["contribution_to_aggregate_pp"].iloc[0]
                        status = "event"
                    elif is_event and imp == "US" and ds in unres_days:
                        rev, contrib, status = np.nan, np.nan, "unresolved_exposure"
                    else:
                        rev, contrib, status = 0.0, 0.0, "verified_zero" if not is_event else "confirmed_untariffed"
                    if imp == "US":
                        den = L.us_imports_ttm("EU28" if (pk == "EU" and d.year < 2020) else ("EU27" if pk == "EU" else pk), d)
                    else:
                        den = L.row_imports_from_us_ttm(imp, d)
                    rows.append(dict(date=ds, sample=name, imposing=imp, partner=pk,
                                     tariff_revenue_usd_bn=rev, partner_imports_ttm_usd_bn=den,
                                     bilateral_shock_pp=100 * rev / den if pd.notna(rev) and den else np.nan,
                                     contribution_to_aggregate_pp=contrib, status=status))
    return pd.DataFrame(rows)


def main():
    coding = pd.read_csv(os.path.join(INPUTS, "action_coding.csv"))
    narr = pd.read_csv(os.path.join(INPUTS, "retaliation_narrative.csv"))
    table = pd.read_csv(os.path.join(OUT, "events_as_published.csv"))
    digit = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    missing = set(coding["row_id"].dropna()) - set(table["row_id"])
    if missing:
        raise RuntimeError("action_coding row_ids not in Table A.1: %s" % missing)
    # Canada's denominator convention is not recovered from the paper, so no Canadian magnitude can
    # be "reconstructed" in the authors' sense: cap the status at approximate.
    ca = (coding["imposing"] == "CA") & (coding["magnitude_status"] == "reconstructed")
    coding.loc[ca, "magnitude_status"] = "approximate"
    coding.loc[ca, "coding_note"] = coding.loc[ca, "coding_note"].fillna("") +         " [status capped at approximate: authors' Canada denominator not recovered]"
    comp, parts = build_components(coding)
    ev = event_level(comp, table, digit)
    lk, ind = retaliation(ev, comp, narr)
    ev = ev.merge(ind, on="event_date", how="left")
    for c in ["retaliation_baseline", "retaliation_window", "retaliation_narrative",
              "retaliation_window_incl_nontable", "n_window_foreign_actions", "n_narrative_links"]:
        ev.loc[ev["side"] != "US", c] = np.nan
        ev[c] = ev[c].astype("Int64")
    ev.loc[ev["side"] != "US", ["retaliation_baseline_source", "window_responders"]] = ""
    # RoW: is the action itself a (window / narrative) retaliation?
    fl = lk.groupby("foreign_action_id").agg(w=("in_7day_window", "any"), n=("narrative_link", "any"))
    comp["is_retaliation_window"] = comp["action_id"].map(fl["w"]).where(comp["side"] == "RoW")
    comp["is_retaliation_narrative"] = comp["action_id"].map(fl["n"]).where(comp["side"] == "RoW")
    cov = coverage(comp, parts)
    dd = daily(ev, ind)
    dbl = daily_bilateral(parts, ev, cov)

    os.makedirs(OUT_AUDIT, exist_ok=True)
    comp_cols = ["action_id", "row_id", "side", "imposing", "economy", "us_scope", "event_date", "news_date",
                 "effective_date", "action_type", "direction", "component", "products",
                 "rate_prior_pct", "rate_new_pct", "rate_signed_pp", "rate_increment_pp",
                 "affected_value", "affected_currency", "affected_basis", "proxy_world_total_bn",
                 "coverage_share", "allocation", "affected_imports_usd_bn", "tariff_revenue_usd_bn",
                 "denominator_usd_bn", "denominator_source", "shock_pp",
                 "denominator_alt_usd_bn", "denominator_alt_source", "shock_alt_pp",
                 "n_partners", "allocation_note", "in_table", "in_baseline", "exclusion_reason",
                 "magnitude_status", "is_retaliation_window", "is_retaliation_narrative",
                 "coding_note", "source"]
    comp[comp_cols].to_csv(os.path.join(OUT, "event_actions.csv"), index=False)
    ev_out = ev.drop(columns=["date"])
    ev_out.to_csv(os.path.join(OUT, "event_tariff_shocks.csv"), index=False)
    dd.to_csv(os.path.join(OUT, "daily_tariff_shocks.csv"), index=False)
    parts.to_csv(os.path.join(OUT, "bilateral_tariff_shocks.csv"), index=False)
    dbl.to_csv(os.path.join(OUT, "daily_bilateral_tariff_shocks.csv"), index=False)
    cov.to_csv(os.path.join(OUT, "bilateral_tariff_coverage.csv"), index=False)
    lk.to_csv(os.path.join(OUT, "retaliation_links.csv"), index=False)
    print("components %d (baseline %d); event-economy rows %d (in sample %d); partner rows %d; links %d"
          % (len(comp), int(comp["in_baseline"].sum()), len(ev), int(ev["in_sample"].sum()),
             len(parts), len(lk)))
    return comp, ev, parts, lk, cov, dd, dbl


if __name__ == "__main__":
    main()
