"""Build component-, event-, daily- and partner-level tariff shocks (equation 1), in two variants.

    shock_{i,t} = sum_k  rate_k (pp) * affected_imports_k / total_imports_i

Variants (written to data/tariff_shocks/<variant>/):
  author     Matches the published sequence: the authors' event list, U.S. scope labels and
             retaliation markers, their denominator conventions, and magnitudes calibrated to the
             digitized Figure 2 values where the rebuild differs.
  corrected  Our preferred construction: the authors' rules applied consistently. Weekend actions
             are rolled to the next business day, missed actions are added, U.S. days mixing
             China-only and global components are split by scope, the euro-area denominator is in
             US$, and retaliation is target-specific and direction-matched. A news-only shock
             (implementations excluded) is reported alongside.

Each variant is a configuration of independent switches (CONFIGS), so every correction can also be
applied on its own (see ablations.py):
  weekend_roll        roll weekend-dated actions to the next business day
  missed_us           add U.S. actions the authors omit (override group "missed_us")
  missed_foreign      add foreign actions the authors omit (group "missed_foreign"); weekend-dated
                      missed actions are rolled forward even when weekend_roll is off, or they would
                      never enter the business-day sample
  impl_2025           code the Apr 5 and Apr 9 2025 implementations (groups "impl_2025")
  author_sequence_2025  the authors' 2025 sequence (group "author_sequence_2025")
  leg_split           split U.S. days into China-only and global legs
  eu_usd_den          euro-area denominator in US$ (extra-EA BOP imports x4) instead of EUR P7
  calibrate           "live": scale to digitized Figure 2 (author); "stored": apply the author's
                      per-action factors and event values; False: rebuilt magnitudes
  author_labels       U.S. China/world labels taken from the Figure 2 marker colours
  retaliation         "author_markers" (Figure 2 fill; 7-day window rule where unpublished),
                      "window" (any CN/EU/CA action within 7 days) or "targeted" (window, responder
                      hit by the U.S. action, same direction)
  mx_tr               add Mexican and Turkish actions (group "mx_tr") and count them as responders
                      (targeted links are added to the author markers under "author_markers")

Inputs (data/tariff_shocks/inputs/): action_coding.csv (shared base), variant_overrides.csv
(field changes by group), action_coding_additions.csv (rows that exist only in some groups),
retaliation_narrative.csv, sources.csv; plus the raw data read through data_loaders.py.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_loaders as L  # noqa: E402
from paths import INPUTS, OUT, OUT_DIGITIZED, VARIANTS, variant_dirs  # noqa: E402

ECON = {"US": "US", "CN": "CN", "EU": "EA", "CA": "CA", "MX": "MX", "TR": "TR"}
RESPONDER_ISO = {"CN": ["CHN"], "CA": ["CAN"], "EU": L.EU28, "MX": ["MEX"], "TR": ["TUR"]}
CORE_RESPONDERS = ["CN", "EU", "CA"]
CONFIGS = {
    "author": dict(weekend_roll=False, missed_us=False, missed_foreign=False, impl_2025=False, author_sequence_2025=True,
                   leg_split=False, eu_usd_den=False, calibrate="live", author_labels=True,
                   retaliation="author_markers", mx_tr=False),
    "corrected": dict(weekend_roll=True, missed_us=True, missed_foreign=True, impl_2025=True, author_sequence_2025=False,
                      leg_split=True, eu_usd_den=True, calibrate=False, author_labels=False,
                      retaliation="targeted", mx_tr=False),
}
STATUS_RANK = {"author-provided": 0, "reconstructed": 1, "author-calibrated": 2, "author-digitized": 2,
               "approximate": 3, "unresolved": 4}
WINDOW_DAYS = 7
TOL = 0.005
SAMPLES = [("2018-2020", "2018-01-01", "2020-12-31"), ("2025", "2025-01-01", "2025-04-11")]
CORE_PARTNERS = ["CHN", "CAN", "MEX", "EU", "JPN", "KOR", "TWN", "VNM", "IND", "GBR", "CHE",
                 "TUR", "BRA", "ARG", "AUS", "THA", "MYS", "RUS"]
NUMERIC = ["direction", "rate_prior_pct", "rate_new_pct", "rate_signed_pp", "affected_value",
           "proxy_world_total_bn", "coverage_share", "in_table", "in_baseline"]
def active_groups(cfg):
    return [g for g in ("missed_us", "missed_foreign", "impl_2025", "author_sequence_2025", "mx_tr") if cfg.get(g)]


def cfg_of(variant):
    return dict(CONFIGS[variant]) if isinstance(variant, str) else dict(variant)


# ---------------------------------------------------------------------------------------------
# inputs
# ---------------------------------------------------------------------------------------------
def load_coding(cfg):
    groups = active_groups(cfg)
    base = pd.read_csv(os.path.join(INPUTS, "action_coding.csv"), dtype=str)
    add = pd.read_csv(os.path.join(INPUTS, "action_coding_additions.csv"), dtype=str)
    add = add[add["group"].isin(groups)].drop(columns="group")
    c = pd.concat([base, add], ignore_index=True)
    c["variant_change"] = ""
    c.loc[c["action_id"].isin(add["action_id"]), "variant_change"] = "added in this variant"
    ov = pd.read_csv(os.path.join(INPUTS, "variant_overrides.csv"), dtype=str, keep_default_na=False)
    missed = set(ov.loc[ov["group"].isin([g for g in ("missed_us", "missed_foreign") if cfg.get(g)]), "action_id"])
    for _, o in ov[ov["group"].isin(groups)].iterrows():
        m = c["action_id"] == o["action_id"]
        if not m.any():
            raise RuntimeError("override for unknown action %s" % o["action_id"])
        c.loc[m, o["field"]] = o["value"] if o["value"] != "" else np.nan
        if o["reason"]:
            c.loc[m, "variant_change"] = (c.loc[m, "variant_change"].fillna("") + " | %s=%s: %s"
                                          % (o["field"], o["value"], o["reason"])).str.strip(" |")
    for col in NUMERIC:
        c[col] = pd.to_numeric(c[col])
    if c["action_id"].duplicated().any():
        raise RuntimeError("duplicate action_id: %s" % c.loc[c["action_id"].duplicated(), "action_id"].tolist())
    # Canada's denominator convention is not recovered, so no Canadian magnitude is "reconstructed".
    ca = (c["imposing"] == "CA") & (c["magnitude_status"] == "reconstructed")
    c.loc[ca, "magnitude_status"] = "approximate"
    c.loc[ca, "coding_note"] = (c.loc[ca, "coding_note"].fillna("")
                                + " [status capped at approximate: authors' Canada denominator not recovered]")
    # dates: weekend actions rolled to the next business day (all, or only the added missed actions)
    c["original_event_date"] = c["event_date"]
    d = pd.to_datetime(c["event_date"])
    wk = d.dt.dayofweek >= 5
    if not cfg.get("weekend_roll"):
        wk &= c["action_id"].isin(missed)
    c.loc[wk, "event_date"] = (d[wk] + pd.offsets.BDay(1)).dt.strftime("%Y-%m-%d")
    c["rolled_from_weekend"] = wk
    c["is_implementation"] = c["action_type"].eq("implementation")
    return c


# ---------------------------------------------------------------------------------------------
# allocation and components
# ---------------------------------------------------------------------------------------------
def _codes(spec):
    return [x for x in spec.split(";") if x]


def _parse_alloc(s):
    parts = s.split(":")
    opts = {}
    for p in parts[1:]:
        if "=" in p:
            k, v = p.split("=", 1)
            opts[k] = _codes(v)
    return parts[0], parts, opts


def _us_partners():
    s = L.imts_us_by_partner()
    ps = sorted(set(s.index.get_level_values(0)))
    return [p for p in ps if len(p) == 3 and p.isalpha() and p not in ("CAN", "MEX", "USA")]


def allocate(row):
    """Return (list of (partner, affected_usd_bn, rate_pp), aggregate_affected_bn, note)."""
    ts = pd.Timestamp(row["original_event_date"])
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
        elif pd.notna(row["affected_value"]):
            alloc = sub / sub.sum() * val_usd
        else:
            alloc = sub / world * float(row["proxy_world_total_bn"])
        out = [(p, v * share, rate) for p, v in alloc.items()]
    elif kind == "annex1":
        mode = parts[1]
        rates = L.annex1_rates()
        for p in _us_partners():
            m = L.us_imports_ttm(p, ts)
            if not (m > 0):
                continue
            r = float(rates.get(p, 10))
            if mode == "impose":
                out.append((p, m * share, r))
            elif mode == "baseline":
                out.append((p, m * share, 10.0))
            elif mode == "pause" and p != "CHN" and r > 10:
                out.append((p, m * share, -(r - 10)))
            elif mode == "above_baseline" and p != "CHN" and r > 10:
                out.append((p, m * share, r - 10))
        note += "; Annex I rates (10% where not listed); Canada, Mexico excluded"
    elif kind == "aggregate_only":
        return [], (val_usd * share if pd.notna(val_usd) else np.nan), note
    else:
        raise ValueError("unknown allocation " + str(row["allocation"]))
    agg = float(np.nansum([v for _, v, _ in out])) if out else np.nan
    if out and all(pd.isna(v) for _, v, _ in out):
        agg = np.nan
    return out, agg, note.strip("; ")


def build_components(coding, cfg):
    conv = {"EU": "usd_quarterly" if cfg.get("eu_usd_den") else "author", "MX": "usd_quarterly", "TR": "usd_quarterly"}
    comp_rows, part_rows = [], []
    for _, r in coding.iterrows():
        ts = pd.Timestamp(r["original_event_date"])
        cv = conv.get(r["imposing"], "author")
        D, Dlab = L.denominator(r["imposing"], ts, cv)
        alt = "ttm" if r["imposing"] == "US" else ("author" if cv != "author" else "usd_quarterly")
        Dalt, Dalt_lab = L.denominator(r["imposing"], ts, alt) if r["imposing"] in ("US", "CN", "EU", "CA") else (D, Dlab)
        parts, agg, note = allocate(r)
        resolved = r["magnitude_status"] != "unresolved"
        if parts:
            revenue = float(np.nansum([v * rp / 100.0 for _, v, rp in parts])) if resolved else np.nan
            if any(pd.isna(rp) or pd.isna(v) for _, v, rp in parts):
                revenue = np.nan
        else:
            revenue = agg * r["rate_signed_pp"] / 100.0 if resolved and pd.notna(r["rate_signed_pp"]) else np.nan
        inc = (r["rate_new_pct"] - r["rate_prior_pct"]) if pd.notna(r["rate_new_pct"]) and pd.notna(r["rate_prior_pct"]) else np.nan
        comp_rows.append(dict(
            r.to_dict(), economy=ECON[r["imposing"]], rate_increment_pp=inc,
            affected_imports_usd_bn=agg, tariff_revenue_usd_bn=revenue,
            denominator_usd_bn=D, denominator_source=Dlab,
            shock_pp=100.0 * revenue / D if pd.notna(revenue) else np.nan,
            denominator_alt_usd_bn=Dalt, denominator_alt_source=Dalt_lab,
            shock_alt_pp=100.0 * revenue / Dalt if pd.notna(revenue) else np.nan,
            calibration_factor=1.0, n_partners=len(parts), allocation_note=note))
        for p, v, rp in parts:
            pden = L.us_imports_ttm(p, ts) if r["side"] == "US" else L.row_imports_from_us_ttm(r["imposing"], ts)
            rev = v * rp / 100.0 if resolved and pd.notna(v) and pd.notna(rp) else np.nan
            part_rows.append(dict(
                action_id=r["action_id"], row_id=r["row_id"], event_date=r["event_date"],
                original_event_date=r["original_event_date"], side=r["side"], imposing=r["imposing"],
                economy=ECON[r["imposing"]], us_scope=r["us_scope"], partner=p, eu_member=p in L.EU28,
                action_type=r["action_type"], is_implementation=r["is_implementation"],
                direction=r["direction"], products=r["products"], rate_signed_pp=rp,
                affected_imports_usd_bn=v, tariff_revenue_usd_bn=rev, partner_imports_ttm_usd_bn=pden,
                bilateral_shock_pp=100.0 * rev / pden if pd.notna(rev) and pden else np.nan,
                aggregate_denominator_usd_bn=D,
                contribution_to_aggregate_pp=100.0 * rev / D if pd.notna(rev) else np.nan,
                calibration_factor=1.0, in_table=r["in_table"], in_baseline=r["in_baseline"],
                magnitude_status=r["magnitude_status"], allocation=r["allocation"]))
    return pd.DataFrame(comp_rows), pd.DataFrame(part_rows)


# ---------------------------------------------------------------------------------------------
# events
# ---------------------------------------------------------------------------------------------
def worst_status(s):
    s = [x for x in s if isinstance(x, str) and x in STATUS_RANK]
    return max(s, key=lambda x: STATUS_RANK[x]) if s else ""


def event_key(comp, cfg):
    """U.S. events are split by scope when leg_split is on (China-only vs global legs)."""
    scope = comp["us_scope"].fillna("")
    if cfg.get("leg_split"):
        leg = np.where(comp["side"] == "US", np.where(scope == "China", "China", "World"), "")
    else:
        leg = np.where(comp["side"] == "US", "all", "")
    return pd.Series(leg, index=comp.index)


def event_level(comp, digit, cfg, overrides=None):
    comp = comp.copy()
    comp["leg"] = event_key(comp, cfg)
    overrides = overrides or {}
    rows = []
    for (date, imposing, leg), g in comp.groupby(["event_date", "imposing", "leg"]):
        gb = g[g["in_baseline"] == 1]
        unresolved = gb["shock_pp"].isna()
        news = gb[~gb["is_implementation"]]
        sc = gb["us_scope"].dropna().unique().tolist() or g["us_scope"].dropna().unique().tolist()
        shock = gb["shock_pp"].sum(min_count=1)
        ov = overrides.get((date, imposing))
        status = worst_status(gb["magnitude_status"]) if len(gb) else worst_status(g["magnitude_status"])
        if ov is not None:
            shock, status = ov, "author-digitized"
        rows.append(dict(
            event_id="%s_%s%s" % (date, imposing, "" if leg in ("", "all") else "_" + leg),
            event_date=date, imposing=imposing, economy=ECON[imposing],
            side="US" if imposing == "US" else "RoW", leg=leg if leg not in ("", "all") else "",
            row_id=";".join(sorted(set(g["row_id"].dropna()))),
            in_table=int(g["in_table"].max()), n_components=len(g), n_baseline_components=len(gb),
            action_ids=";".join(g["action_id"]), baseline_action_ids=";".join(gb["action_id"]),
            us_scope=("China" if sc == ["China"] else "World") if imposing == "US" and sc else "",
            shock_pp=shock,
            shock_pp_complete=gb["shock_pp"].sum() if len(gb) and not unresolved.any() and ov is None else
            (ov if ov is not None else np.nan),
            shock_news_pp=news["shock_pp"].sum(min_count=1) if len(news) else (0.0 if len(gb) else np.nan),
            shock_alt_pp=gb["shock_alt_pp"].sum(min_count=1),
            tariff_revenue_usd_bn=gb["tariff_revenue_usd_bn"].sum(min_count=1),
            has_unresolved_component=bool(unresolved.any()),
            all_implementation=bool(len(gb) and gb["is_implementation"].all()),
            rolled_from_weekend=bool(gb["rolled_from_weekend"].any()) if len(gb) else False,
            author_value_unallocated=ov is not None,
            calibration_factor=gb["calibration_factor"].iloc[0] if len(gb) else 1.0,
            magnitude_status=status,
            denominator_usd_bn=g["denominator_usd_bn"].iloc[0], denominator_source=g["denominator_source"].iloc[0],
            exclusion_reason="; ".join(sorted(set(g.loc[g["in_baseline"] == 0, "exclusion_reason"].dropna()))),
        ))
    ev = pd.DataFrame(rows)
    ev["date"] = pd.to_datetime(ev["event_date"])
    sgn = np.sign(ev["shock_pp"].fillna(0))
    sgn = np.where(sgn == 0, np.sign(ev["shock_news_pp"].fillna(0)), sgn)
    ev["direction"] = sgn.astype(int)
    ev["is_business_day"] = ev["date"].dt.dayofweek < 5
    ev["sample"] = ""
    for name, a, b in SAMPLES:
        ev.loc[(ev["date"] >= a) & (ev["date"] <= b), "sample"] = name
    ev["in_sample"] = (ev["n_baseline_components"] > 0) & ev["is_business_day"] & (ev["sample"] != "")
    d_us = digit[digit["side"] == "US"].set_index("date")
    d_row = digit[digit["side"] == "RoW"].set_index("date")
    ev["author_marker_series"] = [(d_us if s == "US" else d_row)["series"].get(d, "")
                                  for d, s in zip(ev["event_date"], ev["side"])]
    ev["author_marker_filled"] = [(d_us if s == "US" else d_row)["filled"].get(d, np.nan)
                                  for d, s in zip(ev["event_date"], ev["side"])]
    ev["author_value_pp"] = [(d_us if s == "US" else d_row)["value_pp"].get(d, np.nan)
                             for d, s in zip(ev["event_date"], ev["side"])]
    if cfg.get("author_labels"):   # the authors' own China/world label wins where it is published
        m = (ev["side"] == "US") & (ev["author_marker_series"] != "")
        ev.loc[m, "us_scope"] = np.where(ev.loc[m, "author_marker_series"] == "US_vs_China", "China", "World")
    return ev.sort_values(["date", "side", "imposing", "leg"]).reset_index(drop=True)


def calibrate_to_author(comp, parts, ev, digit):
    """Scale each Figure 2 marker's components so the event equals the digitized value.
    Returns scaled comp, parts, and event-level overrides for markers that cannot be allocated."""
    comp, parts = comp.copy(), parts.copy()
    overrides, log = {}, []
    base = comp[comp["in_baseline"] == 1]
    for _, mk in digit.iterrows():
        date, side, target = mk["date"], mk["side"], mk["value_pp"]
        cs = base[(base["event_date"] == date) & (base["side"] == side)]
        if cs.empty:
            log.append(dict(date=date, side=side, author_value_pp=target, rebuilt_pp=np.nan, factor=np.nan,
                            treatment="no component in baseline"))
            continue
        res = cs[cs["shock_pp"].notna()]
        S = res["shock_pp"].sum()
        imposers = sorted(cs["imposing"].unique())
        if len(res) and abs(S - target) <= TOL:
            treat, f = "within tolerance: unchanged", 1.0
        elif len(res) and S != 0 and np.sign(S) == np.sign(target):
            f = target / S
            for idx in res.index:
                for col in ["tariff_revenue_usd_bn", "shock_pp", "shock_alt_pp", "affected_imports_usd_bn"]:
                    comp.at[idx, col] *= f
                comp.at[idx, "calibration_factor"] = f
                comp.at[idx, "magnitude_status"] = "author-calibrated"
            pm = parts["action_id"].isin(res["action_id"])
            for col in ["affected_imports_usd_bn", "tariff_revenue_usd_bn", "bilateral_shock_pp",
                        "contribution_to_aggregate_pp"]:
                parts.loc[pm, col] *= f
            parts.loc[pm, "calibration_factor"] = f
            parts.loc[pm, "magnitude_status"] = "author-calibrated"
            treat = "scaled resolved components" + (" (unresolved responders left missing)" if len(res) < len(cs) else "")
        elif len(imposers) == 1:
            overrides[(date, imposers[0])] = target
            f, treat = np.nan, "author value at event level, not allocated to partners"
        else:
            f, treat = np.nan, "not reproducible: several responders, sign mismatch"
        log.append(dict(date=date, side=side, author_value_pp=target, rebuilt_pp=S if len(res) else np.nan,
                        factor=f, responders=";".join(imposers), treatment=treat))
    return comp, parts, overrides, pd.DataFrame(log)


def apply_stored_calibration(comp, parts, stored):
    """Apply the author's per-action calibration factors (so added actions are not scaled) and
    the author's event-level values (keyed on the original date, followed through any roll)."""
    comp, parts = comp.copy(), parts.copy()
    f = stored["factors"]
    m = comp["action_id"].isin(f.index) & comp["shock_pp"].notna()
    for col in ["tariff_revenue_usd_bn", "shock_pp", "shock_alt_pp", "affected_imports_usd_bn"]:
        comp.loc[m, col] = comp.loc[m, col] * comp.loc[m, "action_id"].map(f)
    comp.loc[m, "calibration_factor"] = comp.loc[m, "action_id"].map(f)
    comp.loc[m, "magnitude_status"] = "author-calibrated"
    pm = parts["action_id"].isin(comp.loc[m, "action_id"])
    for col in ["affected_imports_usd_bn", "tariff_revenue_usd_bn", "bilateral_shock_pp", "contribution_to_aggregate_pp"]:
        parts.loc[pm, col] = parts.loc[pm, col] * parts.loc[pm, "action_id"].map(f)
    parts.loc[pm, "calibration_factor"] = parts.loc[pm, "action_id"].map(f)
    overrides = {}
    for (d, imp), v in stored["overrides"].items():
        hit = comp[(comp["original_event_date"] == d) & (comp["imposing"] == imp)]
        overrides[(hit["event_date"].iloc[0] if len(hit) else d, imp)] = v
    return comp, parts, overrides


def calibration_store(comp, overrides):
    """What the author calibration did, in a form apply_stored_calibration can reuse."""
    f = comp.loc[comp["calibration_factor"].fillna(1) != 1].set_index("action_id")["calibration_factor"]
    return dict(factors=f, overrides=dict(overrides))


def link_rule(cfg):
    return "qualifies_targeted" if cfg["retaliation"] == "targeted" else "qualifies_window"


# ---------------------------------------------------------------------------------------------
# retaliation
# ---------------------------------------------------------------------------------------------
def targeted_responders(ev_row, parts):
    """Responders (CN, EU, CA) with positive exposure to a U.S. event's baseline components."""
    ids = _codes(ev_row["baseline_action_ids"])
    p = parts[parts["action_id"].isin(ids) & (parts["affected_imports_usd_bn"].fillna(0) > 0)]["partner"]
    hit = set(p)
    return {r for r, iso in RESPONDER_ISO.items() if hit & set(iso)}


def retaliation(ev, comp, parts, narr, cfg):
    resp = CORE_RESPONDERS + (["MX", "TR"] if cfg.get("mx_tr") else [])
    us = ev[ev["side"] == "US"].copy()
    fa = comp[(comp["side"] == "RoW") & (comp["in_baseline"] == 1)].copy()
    fa["date"] = pd.to_datetime(fa["event_date"])
    fa_ev = ev[ev["side"] == "RoW"].set_index(["event_date", "imposing"])
    narr_map = {}
    for _, n in narr.iterrows():
        for u in _codes(n["us_action_ids"]):
            narr_map.setdefault(n["foreign_action_id"], []).append((u, n))
    links = []
    for _, u in us.iterrows():
        t = u["date"]
        uids = set(u["action_ids"].split(";"))
        targets = targeted_responders(u, parts) & set(resp)
        win = fa[(fa["date"] >= t) & (fa["date"] <= t + pd.Timedelta(days=WINDOW_DAYS))]
        narr_f = [f for f, lst in narr_map.items() if any(x[0] in uids for x in lst)]
        cand = pd.concat([win, fa[fa["action_id"].isin(narr_f) & ~fa["action_id"].isin(win["action_id"])]])
        for _, f in cand.iterrows():
            gap = (f["date"] - t).days
            nl = [x for x in narr_map.get(f["action_id"], []) if x[0] in uids]
            others = us[(us["date"] <= f["date"]) & (us["date"] >= f["date"] - pd.Timedelta(days=WINDOW_DAYS))
                        & (us["event_id"] != u["event_id"]) & us["in_sample"]]
            unc = ("low" if nl[0][1]["link_strength"] == "explicit" else "medium") if nl else \
                  ("high" if len(others) else "medium")
            fe = fa_ev.loc[(f["event_date"], f["imposing"])] if (f["event_date"], f["imposing"]) in fa_ev.index else None
            links.append(dict(
                us_event_id=u["event_id"], us_event_date=u["event_date"], us_leg=u["leg"],
                us_action_ids=u["action_ids"], us_scope=u["us_scope"], us_in_sample=u["in_sample"],
                us_direction=u["direction"], us_shock_pp=u["shock_pp"], us_targets=";".join(sorted(targets)),
                foreign_action_id=f["action_id"], foreign_event_date=f["event_date"],
                foreign_original_date=f["original_event_date"], responding_economy=f["imposing"],
                foreign_direction=f["direction"], foreign_action_type=f["action_type"],
                foreign_in_table=f["in_table"], foreign_rolled_from_weekend=f["rolled_from_weekend"],
                day_gap=gap, in_7day_window=0 <= gap <= WINDOW_DAYS, same_day=gap == 0,
                responder_targeted=f["imposing"] in targets,
                same_direction=np.sign(f["direction"]) == np.sign(u["direction"]) and u["direction"] != 0,
                narrative_link=bool(nl),
                narrative_strength=nl[0][1]["link_strength"] if nl else "",
                narrative_evidence=nl[0][1]["evidence"] if nl else "",
                narrative_source=nl[0][1]["source"] if nl else "",
                other_candidate_us_events=";".join(others["event_id"]),
                attribution_uncertainty=unc,
                foreign_shock_pp=f["shock_pp"], foreign_shock_alt_pp=f["shock_alt_pp"],
                foreign_tariff_revenue_usd_bn=f["tariff_revenue_usd_bn"],
                foreign_event_shock_pp=fe["shock_pp"] if fe is not None else np.nan,
                foreign_magnitude_status=f["magnitude_status"], foreign_source=f["source"]))
    lk = pd.DataFrame(links)
    lk["qualifies_window"] = lk["in_7day_window"] & lk["responding_economy"].isin(resp)
    lk["qualifies_targeted"] = lk["qualifies_window"] & lk["responder_targeted"] & lk["same_direction"]
    lk = lk.sort_values(["foreign_action_id", "us_event_date", "us_event_id"])
    rule = link_rule(cfg)
    first = lk[lk[rule]].drop_duplicates("foreign_action_id").index
    lk["primary_link_for_foreign_action"] = lk.index.isin(first)
    lk["n_links_for_foreign_action"] = lk.groupby("foreign_action_id")["foreign_action_id"].transform("count")
    lk = lk.sort_values(["us_event_date", "us_event_id", "foreign_event_date", "foreign_action_id"]).reset_index(drop=True)
    lk.insert(0, "link_id", ["RL%04d" % (i + 1) for i in range(len(lk))])

    ind = []
    for _, u in us.iterrows():
        g = lk[lk["us_event_id"] == u["event_id"]]
        win, tgt = g[g["qualifies_window"]], g[g["qualifies_targeted"]]
        auth = u["author_marker_filled"]
        auth = (str(auth).lower() == "true") if pd.notna(auth) else None
        if cfg["retaliation"] == "author_markers":
            base, src = (int(auth), "author Figure 2 marker") if auth is not None else (int(len(win) > 0), "7-day window rule")
            extra = tgt[tgt["responding_economy"].isin(["MX", "TR"])]
            if not base and len(extra):
                base, src = 1, "targeted %s action added to the author marker" % ";".join(sorted(extra["responding_economy"].unique()))
        elif cfg["retaliation"] == "window":
            base, src = int(len(win) > 0), "7-day window rule"
        else:
            base, src = int(len(tgt) > 0), "targeted, direction-matched 7-day rule"
        ind.append(dict(event_id=u["event_id"], retaliation_window=int(len(win) > 0),
                        retaliation_targeted=int(len(tgt) > 0),
                        retaliation_narrative=int(g["narrative_link"].any()),
                        retaliation_baseline=base, retaliation_baseline_source=src,
                        n_window_foreign_actions=len(win), window_responders=";".join(sorted(win["responding_economy"].unique())),
                        targeted_responders=";".join(sorted(tgt["responding_economy"].unique())),
                        n_narrative_links=int(g["narrative_link"].sum())))
    return lk, pd.DataFrame(ind)


# ---------------------------------------------------------------------------------------------
# coverage and daily panels
# ---------------------------------------------------------------------------------------------
def coverage(comp, parts):
    rows = []
    for _, r in comp.iterrows():
        kind, p, opts = _parse_alloc(r["allocation"])
        for _, x in parts[parts["action_id"] == r["action_id"]].iterrows():
            rows.append(dict(action_id=r["action_id"], event_date=r["event_date"], imposing=r["imposing"],
                             partner=x["partner"], coverage_status="confirmed_target",
                             magnitude_available=pd.notna(x["tariff_revenue_usd_bn"]), basis=r["allocation"], note=""))
        if r["side"] == "RoW":
            continue
        excl = L.expand(opts["except"]) if kind in ("proxy", "proxy_value") and "except" in opts else []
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
    m = (cov["coverage_status"] == "confirmed_target") & ~cov["magnitude_available"]
    cov.loc[m, "coverage_status"] = "confirmed_target_magnitude_unresolved"
    return cov


def daily(ev):
    D = pd.DataFrame([(d, n) for n, a, b in SAMPLES for d in pd.bdate_range(a, b)], columns=["date", "sample"])
    ins = ev[ev["in_sample"]]
    us = ins["imposing"] == "US"
    out = D.copy()
    groups = [("us", us), ("us_china", us & (ins["us_scope"] == "China")), ("us_world", us & (ins["us_scope"] == "World")),
              ("cn", ins["imposing"] == "CN"), ("ea", ins["imposing"] == "EU"), ("ca", ins["imposing"] == "CA"),
              ("mx", ins["imposing"] == "MX"), ("tr", ins["imposing"] == "TR")]
    for field, suffix in [("shock_pp", "shock_pp"), ("shock_news_pp", "shock_news_pp"), ("shock_alt_pp", "shock_alt_pp")]:
        for name, mask in groups:
            col = "%s_%s" % (name, suffix)
            out[col] = out["date"].map(ins[mask].groupby("date")[field].sum(min_count=1)).fillna(0.0)
            if field == "shock_pp":
                out.loc[out["date"].isin(ins[mask & ins["shock_pp"].isna()]["date"]), col] = np.nan
    out["us_event"] = out["date"].isin(ins[us]["date"]).astype(int)
    out["row_event"] = out["date"].isin(ins[~us]["date"]).astype(int)
    out["us_event_scope"] = out["date"].map(ins[us].groupby("date")["us_scope"].agg(lambda s: ";".join(sorted(set(s))))).fillna("")
    out["us_has_unresolved_component"] = out["date"].map(ins[us].groupby("date")["has_unresolved_component"].any()).fillna(False).astype(bool)
    for c in ["retaliation_baseline", "retaliation_window", "retaliation_targeted", "retaliation_narrative"]:
        s = ins[us].groupby("date")[c].max()
        out[c] = out["date"].map(s).astype("Int64")
    for leg in ["china", "world"]:
        s = ins[us & (ins["us_scope"] == leg.capitalize())].groupby("date")["retaliation_baseline"].max()
        out["retaliation_baseline_us_%s" % leg] = out["date"].map(s).astype("Int64")
    out["date"] = out["date"].dt.date.astype(str)
    return out


def daily_bilateral(parts, ev, cov):
    imposers = CORE_RESPONDERS + sorted(set(ev["imposing"]) & {"MX", "TR"})
    ins = ev[ev["in_sample"]][["event_date", "imposing"]].drop_duplicates()
    p = parts[parts["in_baseline"] == 1].merge(ins, on=["event_date", "imposing"]).copy()
    p["partner_key"] = np.where(p["eu_member"] & (p["side"] == "US"), "EU", p["partner"])
    agg = p.groupby(["event_date", "imposing", "partner_key"]).agg(
        tariff_revenue_usd_bn=("tariff_revenue_usd_bn", lambda x: x.sum(min_count=len(x))),
        contribution_to_aggregate_pp=("contribution_to_aggregate_pp", lambda x: x.sum(min_count=len(x)))).reset_index()
    agg = agg.set_index(["event_date", "imposing", "partner_key"])
    unres_days = set(cov[cov["coverage_status"] == "unresolved"]["event_date"])
    ev_days = set(map(tuple, ins.values))
    den_cache = {}
    rows = []
    for name, a, b in SAMPLES:
        for d in pd.bdate_range(a, b):
            ds = d.date().isoformat()
            for imp, plist in [("US", CORE_PARTNERS)] + [(x, ["USA"]) for x in imposers]:
                for pk in plist:
                    key = (ds, imp, pk)
                    is_event = (ds, imp) in ev_days
                    if key in agg.index:
                        rev, contrib = agg.loc[key, ["tariff_revenue_usd_bn", "contribution_to_aggregate_pp"]]
                        status = "event"
                    elif is_event and imp == "US" and ds in unres_days:
                        rev, contrib, status = np.nan, np.nan, "unresolved_exposure"
                    else:
                        rev, contrib, status = 0.0, 0.0, "confirmed_untariffed" if is_event else "verified_zero"
                    mkey = (d.strftime("%Y-%m"), imp, pk)
                    if mkey not in den_cache:
                        if imp == "US":
                            iso = ("EU28" if d.year < 2020 else "EU27") if pk == "EU" else pk
                            den_cache[mkey] = L.us_imports_ttm(iso, d)
                        else:
                            den_cache[mkey] = L.row_imports_from_us_ttm(imp, d)
                    den = den_cache[mkey]
                    rows.append(dict(date=ds, sample=name, imposing=imp, partner=pk,
                                     tariff_revenue_usd_bn=rev, partner_imports_ttm_usd_bn=den,
                                     bilateral_shock_pp=100 * rev / den if pd.notna(rev) and den else np.nan,
                                     contribution_to_aggregate_pp=contrib, status=status))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------
_STORE = {}


def construct(cfg, full=True):
    """Build every table for one configuration in memory. full=False skips the partner-day panel."""
    cfg = cfg_of(cfg)
    narr = pd.read_csv(os.path.join(INPUTS, "retaliation_narrative.csv"))
    table = pd.read_csv(os.path.join(OUT, "events_as_published.csv"))
    digit = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    coding = load_coding(cfg)
    missing = set(coding["row_id"].dropna()) - set(table["row_id"])
    if missing:
        raise RuntimeError("row_ids not in Table A.1: %s" % missing)
    comp, parts = build_components(coding, cfg)
    ev = event_level(comp, digit, cfg)
    calib = None
    if cfg["calibrate"] == "live":
        comp, parts, overrides, calib = calibrate_to_author(comp, parts, ev, digit)
        ev = event_level(comp, digit, cfg, overrides)
        _STORE["author"] = calibration_store(comp, overrides)
    elif cfg["calibrate"] == "stored":
        if "author" not in _STORE:
            construct("author", full=False)
        comp, parts, overrides = apply_stored_calibration(comp, parts, _STORE["author"])
        ev = event_level(comp, digit, cfg, overrides)
    lk, ind = retaliation(ev, comp, parts, narr, cfg)
    ev = ev.merge(ind, on="event_id", how="left")
    intcols = ["retaliation_baseline", "retaliation_window", "retaliation_targeted", "retaliation_narrative",
               "n_window_foreign_actions", "n_narrative_links"]
    for c in intcols:
        ev[c] = ev[c].astype("Int64")
    ev.loc[ev["side"] != "US", ["retaliation_baseline_source", "window_responders", "targeted_responders"]] = ""
    fl = lk.groupby("foreign_action_id").agg(w=(link_rule(cfg), "any"), n=("narrative_link", "any"))
    comp["is_retaliation_window"] = comp["action_id"].map(fl["w"]).where(comp["side"] == "RoW")
    comp["is_retaliation_narrative"] = comp["action_id"].map(fl["n"]).where(comp["side"] == "RoW")
    res = dict(cfg=cfg, comp=comp, parts=parts, ev=ev, links=lk, daily=daily(ev), calib=calib)
    if full:
        res["cov"] = coverage(comp, parts)
        res["daily_bilateral"] = daily_bilateral(parts, ev, res["cov"])
    return res


def build_variant(variant):
    r = construct(variant)
    comp, parts, ev, lk, dd, calib = r["comp"], r["parts"], r["ev"], r["links"], r["daily"], r["calib"]
    cov, dbl = r["cov"], r["daily_bilateral"]

    out, audit, _ = variant_dirs(variant)
    os.makedirs(audit, exist_ok=True)
    comp_cols = ["action_id", "row_id", "side", "imposing", "economy", "us_scope", "event_date",
                 "original_event_date", "rolled_from_weekend", "news_date", "effective_date", "action_type",
                 "is_implementation", "direction", "component", "products", "rate_prior_pct", "rate_new_pct",
                 "rate_signed_pp", "rate_increment_pp", "affected_value", "affected_currency", "affected_basis",
                 "proxy_world_total_bn", "coverage_share", "allocation", "affected_imports_usd_bn",
                 "tariff_revenue_usd_bn", "denominator_usd_bn", "denominator_source", "shock_pp",
                 "denominator_alt_usd_bn", "denominator_alt_source", "shock_alt_pp", "calibration_factor",
                 "n_partners", "allocation_note", "in_table", "in_baseline", "exclusion_reason",
                 "magnitude_status", "is_retaliation_window", "is_retaliation_narrative", "variant_change",
                 "coding_note", "source"]
    comp[comp_cols].to_csv(os.path.join(out, "event_actions.csv"), index=False)
    ev.drop(columns=["date"]).to_csv(os.path.join(out, "event_tariff_shocks.csv"), index=False)
    dd.to_csv(os.path.join(out, "daily_tariff_shocks.csv"), index=False)
    parts.to_csv(os.path.join(out, "bilateral_tariff_shocks.csv"), index=False)
    dbl.to_csv(os.path.join(out, "daily_bilateral_tariff_shocks.csv"), index=False)
    cov.to_csv(os.path.join(out, "bilateral_tariff_coverage.csv"), index=False)
    lk.to_csv(os.path.join(out, "retaliation_links.csv"), index=False)
    if calib is not None:
        calib.to_csv(os.path.join(audit, "author_calibration.csv"), index=False)
    ex = comp[(comp["in_baseline"] == 0) | (comp["in_table"] == 0)]
    ex[["action_id", "row_id", "event_date", "original_event_date", "imposing", "component", "in_table",
        "in_baseline", "exclusion_reason", "shock_pp", "magnitude_status", "variant_change", "source"]].to_csv(
        os.path.join(audit, "excluded_or_added_actions.csv"), index=False)
    comp[comp["magnitude_status"] == "unresolved"][["action_id", "event_date", "imposing", "component",
                                                    "in_baseline", "coding_note", "source"]].to_csv(
        os.path.join(audit, "unresolved_actions.csv"), index=False)
    print("[%s] components %d (baseline %d); events %d (in sample %d); partner rows %d; links %d"
          % (variant, len(comp), int(comp["in_baseline"].sum()), len(ev), int(ev["in_sample"].sum()),
             len(parts), len(lk)))


def main(variants=VARIANTS):
    for v in variants:
        build_variant(v)


if __name__ == "__main__":
    main(sys.argv[1:] or VARIANTS)
