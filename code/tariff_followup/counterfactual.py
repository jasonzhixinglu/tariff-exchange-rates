"""Models A, B, C (and C') for the 2025 announcements, using 2018-20 transmission coefficients.

Expectation revisions (illustrative mappings, not identified parameters):
  A:  Delta E[tau] = tau_t,  Delta E[s] = s_t
  B:  Delta E[s] = s_t + gamma tau_t                    (targets expected to match U.S. tariffs)
  C:  Delta E[s] = s_t + gamma tau_t + theta s_bar_t 1  (foreign retaliation raises expected
                                                          retaliation by every partner, uniformly)
  C': as C, but the extra theta s_bar_t falls only on partners that have not yet retaliated

No double counting: each partner carries a stock of expected-but-unannounced retaliation. A
U.S. tariff adds gamma tau_k to partner k's stock (a U.S. tariff cut removes gamma |tau_k|, never
below zero); a foreign announcement adds theta s_bar to every partner (C) or to non-retaliators (C').
When partner k then announces retaliation s_k > 0, the part already in its stock is not news:
news_k = s_k - min(s_k, stock_k) and the stock falls by the same amount. Foreign de-escalation
(s_k < 0) is news in full and also removes expected retaliation still in the stock.

Exchange-rate mapping (equal weights, N - 1 = 14):
  Delta e_bar   = lam_avg tau_bar   + kap_avg  * avg(Delta E[s])
  Delta e_tilde = lam_rel tau_tilde + kap_rel  * dev(Delta E[s])
with (lam, kap) from 2018-20: 'unrestricted' = separate NEER and date-FE regressions with s_con;
'restricted' = the theory-restricted two-parameter model (kappas implied by the symmetric theory).
"""
import numpy as np
import pandas as pd

import fu_common as F

GAMMAS = [0.0, 0.25, 0.5, 1.0]
THETAS = [0.0, 1.0, 2.0, 5.0]


def coef_sets(rep, h):
    """Rows of (lam_avg, lam_rel, kap_avg, kap_rel) for the full sample and each jackknife replicate."""
    c = lambda s, n: rep["%s|%d|%s" % (s, h, n)].values  # noqa: E731
    unres = np.c_[c("Q_avg", "lam_avg"), c("Q_rel", "lam_rel"), c("Q_avg", "kap_avg"), c("Q_rel", "kap_rel")]
    la, lr = c("T_joint", "lam_avg"), c("T_joint", "lam_rel")
    ka, kr = F.theory_kappa(la, lr)
    restr = np.c_[la, lr, ka, kr]
    ka2, kr2 = F.theory_kappa(unres[:, 0], unres[:, 1])
    implied = np.c_[unres[:, 0], unres[:, 1], ka2, kr2]
    return {"unrestricted": unres, "restricted": restr, "theory kappa from lambda": implied}


def expected_news(units, gamma, theta, variant="C", w=None):
    """units: list of dicts with tau (J,), s (J,) arrays in chronological order. Returns list of
    (tau, dEs) news vectors per unit."""
    J = len(units[0]["tau"])
    stock = np.zeros(J)
    retaliated = np.zeros(J, bool)
    out = []
    for u in units:
        tau, s = np.nan_to_num(u["tau"]), np.nan_to_num(u["s"])
        dEs = np.zeros(J)
        # foreign announcements: the part already expected is not news
        pos = s > 0
        used = np.where(pos, np.minimum(s, stock), 0.0)
        dEs += s - used
        stock -= used
        neg = s < 0
        if neg.any():  # de-escalation by k also removes k's remaining expected retaliation
            dEs[neg] -= stock[neg]
            stock[neg] = 0.0
        retaliated |= pos
        # U.S. tariffs: expected matching retaliation by the target
        add = gamma * tau
        add = np.where(add < 0, -np.minimum(-add, stock), add)
        dEs += add
        stock += add
        # broad retaliation expectations triggered by foreign retaliation announcements
        ww = np.ones(J) / J if w is None else w
        sbar = float(ww[pos] @ s[pos]) if pos.any() else 0.0
        if theta and sbar > 0:
            mask = np.ones(J, bool) if variant == "C" else ~retaliated
            extra = theta * sbar * mask
            dEs += extra
            stock += extra
        out.append((tau, dEs))
    return out


def predict(units, coefs, gamma=0.0, theta=0.0, variant="C", scale_tau=1.0, w=None):
    """Predicted (e_bar, e_tilde (J,)) per unit for one coefficient row (lam_avg, lam_rel, kap_avg, kap_rel)."""
    la, lr, ka, kr = coefs
    res = []
    J = len(units[0]["tau"])
    ww = np.ones(J) / J if w is None else w
    for tau, dEs in expected_news(units, gamma, theta, variant, ww):
        tau = tau * scale_tau
        tb, sb = ww @ tau, ww @ dEs
        ebar = la * tb + ka * sb
        etil = lr * (tau - tb) + kr * (dEs - sb)
        res.append((ebar, etil))
    return res


def theta_required(unit_idx, units, coefs, obs_ebar, gamma=0.0, variant="C"):
    """theta that makes the predicted e_bar of one retaliation unit equal the observed one, holding
    gamma (closed form: e_bar is linear in theta for that unit)."""
    p0 = predict(units, coefs, gamma, 0.0, variant)[unit_idx][0]
    p1 = predict(units, coefs, gamma, 1.0, variant)[unit_idx][0]
    slope = p1 - p0
    return (obs_ebar - p0) / slope if abs(slope) > 1e-12 else np.nan
