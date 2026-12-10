"""Per-action bilateral tariff content, so that actions announced on the same day can be separated.

For each baseline action of a database configuration:
  U.S. action:     tau_c = 100 x (tariff revenue allocated to partner group c) / (U.S. imports from c, TTM)
  foreign action:  s_c   = the action's bilateral shock (100 x revenue / c's imports from the U.S.)
exactly as in panel_data.build, but by action instead of by day. Summing the actions of a day over
the baseline reproduces the panel (checked in validate.py).
"""
import numpy as np
import pandas as pd

import fu_common as F

CCY = list(F.PD.ccy_groups(False))


def action_table(cfg_name="corrected"):
    cfg = F.PANELS[cfg_name][0]
    r = F.B.construct(cfg, full=False)
    comp, parts = r["comp"], r["parts"]
    groups = F.PD.ccy_groups(False)
    cb = comp[comp["in_baseline"] == 1]
    p = parts[(parts["in_baseline"] == 1) & parts["action_id"].isin(set(cb["action_id"]))].copy()
    p["date"] = pd.to_datetime(p["event_date"])
    meta = cb.drop_duplicates("action_id").set_index("action_id")
    rows = []
    for aid, g in p.groupby("action_id"):
        m = meta.loc[aid]
        d = g["date"].iloc[0]
        rec = dict(action_id=aid, side=m["side"], imposing=m["imposing"], event_date=d.date().isoformat(),
                   news_date=str(m.get("news_date", "")), action_type=m["action_type"],
                   is_implementation=bool(m["is_implementation"]), products=m["products"])
        vals = dict.fromkeys(CCY, 0.0)
        partial = False
        if m["side"] == "US":
            for c, grp in groups.items():
                mm = g[g["partner"].isin(F.PD.members(grp))]
                if len(mm):
                    rev = mm["tariff_revenue_usd_bn"].sum(min_count=1)
                    if pd.isna(rev):
                        partial = True
                    else:
                        vals[c] = 100.0 * rev / F.PD.us_imports(grp, d)
            if g["tariff_revenue_usd_bn"].isna().all():
                vals = dict.fromkeys(CCY, np.nan)
        else:
            cc = [c for c in F.PD.RESPONDER_CCY.get(m["imposing"], []) if c in groups]
            if m["imposing"] == "EU" and d < F.PD.BREXIT:
                cc.append("GBP")
            v = g["bilateral_shock_pp"].sum(min_count=1)
            partial = bool(g["bilateral_shock_pp"].isna().any())
            for c in cc:
                vals[c] = 0.0 if pd.isna(v) else float(v)
        rec.update(partial=partial, **vals)
        rows.append(rec)
    return pd.DataFrame(rows).sort_values(["event_date", "action_id"]).reset_index(drop=True)


def main():
    t = action_table()
    t.to_csv(F.os.path.join(F.INTER, "action_bilateral_corrected.csv"), index=False)
    return t


if __name__ == "__main__":
    t = main()
    print(t[t.event_date >= "2025-01-01"][["action_id", "side", "event_date", "is_implementation", "CNY", "EUR", "CAD",
                                         "MXN", "JPY", "GBP"]].round(2).to_string())
