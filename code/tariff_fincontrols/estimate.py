"""Estimate specifications A, B1-B5, C1-C6, C5t (quantitative and binary retaliation) with the event
jackknife; summarize them together with D (from adjust.py, whose bootstrap variance is added).

Also: a common-sample check on the yield-covered currencies only (A and C5 re-estimated on that
sub-panel; this changes the currency composition and hence the economic object, and is reported only
as a check).

Outputs: results/rep_<spec>.csv, diag_<spec>.csv, stats_all.csv, tests_all.csv, stats_cov.csv
"""
import sys

import numpy as np
import pandas as pd

import fc_common as C
import lp_fc as L
from fc_common import F, LP

MAIN = ["A", "B1", "B2", "B3", "B4", "B5", "C1", "C2", "C3", "C4", "C5", "C6", "C5t"]


def run_specs(specs=MAIN):
    D = F.data()
    fin = L.Fin(D)
    rows = L.common_rows(D, fin)
    for s in specs:
        rep, diag = L.replicates(D, fin, s, rows=rows)
        rep.to_csv(C.p_res("rep_%s.csv" % s))
        diag.to_csv(C.p_res("diag_%s.csv" % s), index=False)
        print("spec", s, "done", flush=True)


def common_sample():
    D = F.data()
    fin = L.Fin(D)
    Dc = LP.Data(F.panel("corrected"), F.fx(), samples=("2018-2020",), weights="equal", ccy=fin.cov)
    fc = L.Fin(Dc, covered=fin.cov)
    rows = L.common_rows(Dc, fc)
    out = []
    for s in ("A", "C5"):
        rep, _ = L.replicates(Dc, fc, s, sks=("Q",), rows=rows, events=F.events(Dc))
        rep.to_csv(C.p_res("rep_cov_%s.csv" % s))
        st, _ = L.summarize(rep, "cov_" + s)
        out.append(st)
    pd.concat(out).to_csv(C.p_res("stats_cov.csv"), index=False)


def summarize_all():
    allst, allt = [], []
    extra = ["D_pre", "D_x0", "D_x2", "D_ex2020", "D_lag0", "S", "DS", "DL", "DDL", "ISO",
             "SLP_orig_r3", "SLP_adj_r3", "SLP_orig_r2", "SLP_adj_r2"]
    for s in MAIN + ["D", "Dfin"] + extra:
        try:
            rep = pd.read_csv(C.p_res("rep_%s.csv" % s), index_col=0)
        except FileNotFoundError:
            print("missing", s)
            continue
        if s == "ISO":  # isolated-event coefficients under the standard names
            rep = rep[[c for c in rep.columns if c.endswith("_iso")]].rename(columns=lambda c: c[:-4])
        boot = None
        if s == "D":
            boot = pd.read_csv(C.p_res("boot_D.csv"), index_col=0)
        if s == "Dfin":  # financial component = original - adjusted: same loading uncertainty
            b = pd.read_csv(C.p_res("boot_D.csv"), index_col=0)
            a = pd.read_csv(C.p_res("rep_A.csv"), index_col=0)
            boot = a.loc[["none"] * len(b), b.columns].values - b
            boot = pd.DataFrame(boot, columns=b.columns, index=b.index)
        st, te = L.summarize(rep, s, boot)
        allst.append(st)
        allt.append(te)
        print("summarized", s, flush=True)
    pd.concat(allst).to_csv(C.p_res("stats_all.csv"), index=False)
    pd.concat(allt).to_csv(C.p_res("tests_all.csv"), index=False)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or "run" in a:
        run_specs()
    if not a or "cov" in a:
        common_sample()
    if not a or "summarize" in a:
        summarize_all()
