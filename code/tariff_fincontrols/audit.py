"""Step 1: audit the existing 2018-20 specification and reproduce the previous results exactly.

Re-runs the follow-up report's estimator (code/tariff_followup/fu_common.replicate_table, which calls
code/tariff_panel/lp_panel.fit) on the baseline panel and compares every full-sample coefficient and
every delete-one-event replicate with the stored file data/tariff_followup/results/
est2018_replicates_baseline.csv. Also records the facts about the sample that the report documents.

Outputs (data/tariff_fincontrols/results/):
  audit_reproduction.csv   max |difference| by specification (full sample and replicates)
  audit_sample.csv         sample facts: dates, events, horizons, controls, subsequent events
  audit_controls.csv       which controls enter which regression, timing and transformation
"""
import numpy as np
import pandas as pd

import fc_common as C
from fc_common import F, LP

SPECS = ["Q_joint", "Q_avg", "Q_rel", "B_joint", "B_avg", "B_rel"]


def reproduce():
    D = F.data()
    rep, _ = F.replicate_table(D, SPECS, C.HS)
    old = pd.read_csv(F.os.path.join(F.RESULTS, "est2018_replicates_baseline.csv"), index_col=0)
    rows = []
    for spec in SPECS:
        cols = [c for c in rep.columns if c.startswith(spec + "|") and c in old.columns]
        a, b = rep.loc[old.index, cols].values, old[cols].values
        rows.append(dict(spec=spec, n_coef_series=len(cols), G=len(old) - 1,
                         max_abs_diff_full=float(np.abs(a[0] - b[0]).max()),
                         max_abs_diff_replicates=float(np.abs(a[1:] - b[1:]).max())))
    return pd.DataFrame(rows), rep


def sample_facts():
    D = F.data()
    ev = F.events(D)
    out = dict(first_date=str(D.dates[0].date()), last_date=str(D.dates[-1].date()), n_business_days=len(D.dates),
               n_used=int(D.ok.sum()), dropped_unresolved=";".join(str(d.date()) for d in D.dates[~D.ok]),
               n_events_jackknife=len(ev), n_us_event_days=int((D.us_event & D.ok).sum()),
               n_foreign_retaliation_days=int((np.abs(D.s_con).sum(1) > 0).sum()), n_R1_days=int((D.R > 0).sum()))
    for h in (0, 5, 10, 20):
        Dx, regs, fe = F.spec_regs(D, "Q_rel")
        out["n_dates_h%d" % h] = LP.fit(Dx, regs, h, fe)["n"]
    # subsequent tariff events inside the response window of each event
    isev = np.isin(D.dates, ev)
    sub = []
    for i in np.where(isev)[0]:
        sub.append([isev[i + 1:i + 1 + h].sum() for h in (1, 5, 10)])
    sub = np.array(sub)
    for k, h in enumerate((1, 5, 10)):
        out["share_events_with_another_event_within_%dd" % h] = float((sub[:, k] > 0).mean())
        out["mean_other_events_within_%dd" % h] = float(sub[:, k].mean())
    return pd.DataFrame([out]).T.rename(columns={0: "value"})


CONTROLS = pd.DataFrame([
    ("own lags", "Delta e_{j,t-k}, k=1..4 (noon-to-noon, H.10)", "joint, aggregate (NEER lags), relative",
     "pooled slopes; predetermined (end at noon t-1)"),
    ("VIX", "level VIX_{t-1} (Cboe close 16:15 ET of day t-1)", "joint, aggregate",
     "absorbed by date FE in relative; predetermined"),
    ("US-EA 10y spread", "level (DGS10 - ECB AAA 10y)_{t-1}, end of day t-1", "joint, aggregate",
     "absorbed by date FE in relative; predetermined"),
    ("currency FE", "a_j (one episode)", "joint, relative", "aggregate: constant"),
    ("date FE", "mu_t", "relative", "absorbs every common shock incl. tau_bar, s_bar"),
], columns=["control", "definition_timing", "enters", "notes"])


def main():
    rep_tab, _ = reproduce()
    C.save(rep_tab, "audit_reproduction.csv")
    print(rep_tab.to_string())
    C.save(sample_facts(), "audit_sample.csv", index=True)
    C.save(CONTROLS, "audit_controls.csv")


if __name__ == "__main__":
    main()
