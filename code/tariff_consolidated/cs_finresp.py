"""Responses of financial variables to U.S. tariff announcements by retaliation status (BoE classification), 2018-20.

Aggregate LP as for the broad dollar, with four own lags of the variable: x_{t+h} - x_{t-1} on taubar (M1) and on
taubar, R taubar, R (M2). Closes; calendar-day dating, because most closes (15:30-16:15 ET) follow the noon fixing.
Relative yields: bilateral differentials of the 7 yield-covered partners on tau~ with currency and date effects.
Event jackknife. Output: finresp_r.csv (h = 0..20 and ranges)
"""
import copy
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import cs_adjust as ADJ  # noqa: E402,F401  (puts tariff_fincontrols on the path)
import cs_common as C  # noqa: E402
import cs_results as S  # noqa: E402
import lp_fc as L  # noqa: E402
import ri_models as M  # noqa: E402
from cs_common import F, LP  # noqa: E402

VARS = {"us2": ("us2", 100), "us10": ("us10", 100), "dbar2": ("dbar2", 100), "dbar10": ("dbar10", 100), "vix": ("vix", 1), "spx": ("spx", 1)}
HS = list(range(0, 21))
RG = {k: v for k, v in C.RANGES.items() if max(v) <= 20}


def main():
    D = C.with_r(F.data(), "boe")
    fin = L.Fin(D)
    rows = L.common_rows(D, fin)
    c = M.Ctx(D, rows=rows)
    out = []

    def collect(var, rep, kind):
        R = S.Rep(rep)
        for lab, hs in [("h%d" % h, [h]) for h in HS] + list(RG.items()) + [("0-10", list(range(11)))]:
            f = S.stat_fns(hs)
            for n in (("M1 lam_avg", "M2 lam_avg(0)", "M2 lam_avg(1)", "M2 del_avg", "M2 d_R") if kind == "avg" else
                      ("M1 lam_rel", "M2 lam_rel(0)", "M2 lam_rel(1)", "M2 del_rel")):
                out.append(dict(var=var, horizon=lab, stat=n, **S.jkv(R, f[n])))
    for nm, (k, sc) in VARS.items():
        Dx = copy.copy(D)
        Dx.L = np.repeat((sc * fin.v[k])[:, None], len(D.ccy), axis=1)
        rep = pd.concat([M.replicates(c, m, ("avg",), HS, Dx) for m in ("M1", "M2")], axis=1)
        collect(nm, rep, "avg")
    Dc = C.with_r(LP.Data(F.panel("corrected"), F.fx(), samples=("2018-2020",), weights="equal", ccy=fin.cov), "boe")
    fc = L.Fin(Dc, covered=fin.cov)
    cc = M.Ctx(D, rows=rows)
    cc.D, cc.rows = Dc, L.common_rows(Dc, fc)
    from cs_common import A
    tb, tt, _, _, _, Rr = A.parts(Dc, "s_con")
    cc.tb, cc.tt, cc.R, cc.n1, cc.events = tb, tt, Rr, len(Dc.ccy), F.events(Dc)
    for m in (2, 10):
        Dx = copy.copy(Dc)
        Dx.L = 100 * fc.v["d%d" % m]
        rep = pd.concat([M.replicates(cc, mm, ("rel",), HS, Dx) for mm in ("M1", "M2")], axis=1)
        collect("drel%d" % m, rep, "rel")
    pd.DataFrame(out).to_csv(C.p_res("finresp_r.csv"), index=False)
    print("finresp done")


if __name__ == "__main__":
    main()
