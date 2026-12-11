"""Proposition 4.1 (binary retaliation) against the exact linear system of the symmetric nested-CES model.

A changes its tariffs by t (signed, random); each partner j sets d tau_{jA} = gamma_j t_j with gamma_j in {0, 1}.
Checks eq. (retal-response), the effective coefficients (eff-avg, eff-rel), full matching (full-match), the uniform-tariff
relative movements and the nested-CES expressions for D and kappa.  dtau[i, j] is i's tariff on j (as in model.linear)."""
import numpy as np
import pytest

from model import closed_forms as cf
from model import linear as lin

NS = [3, 4, 6]
RHOS = [1.2, 3.0, 6.0]


def setup(N, rho):
    p = cf.US_LIKE
    la, lr = cf.lamA(N, rho=rho, **p), cf.lamR(N, rho=rho, **p)
    K = N - 1
    D = (la - lr) / K
    return lin.symmetric_base(N, rho=rho, **p), la, lr, D, K * lr + D, K, p


def shock(t, g):
    N = len(t) + 1
    d = np.zeros((N, N))
    d[0, 1:] = t
    d[1:, 0] = g * t
    return d


@pytest.mark.parametrize("N", NS)
@pytest.mark.parametrize("rho", RHOS)
def test_binary_retaliation(N, rho):
    base, la, lr, D, kap, K, p = setup(N, rho)
    assert lin.mml(lin.reduced_jacobian(base))
    assert abs(D - (rho - N * cf.rhoD(**p)) / (N * K * cf.MN(N, p["aD"], p["eta"], rho))) < 1e-12
    assert abs(kap + ((N - 2) * rho + cf.rhoD(**p)) / (K * cf.MN(N, p["aD"], p["eta"], rho))) < 1e-12
    rng = np.random.default_rng(N * 100 + int(10 * rho))
    for _ in range(25):
        t = rng.normal(size=K)
        g = rng.integers(0, 2, size=K).astype(float)
        dnu = lin.response(base, shock(t, g))
        tb, tt, sb = t.mean(), t - t.mean(), (g * t).sum() / K
        pred = la * tb + lr * tt - lr * (g * t).sum() - D * g * t                   # (i)
        assert np.max(np.abs(dnu - pred)) < 1e-12
        assert abs(dnu.mean() - (la * tb - kap * sb)) < 1e-12
        assert abs(dnu.mean() / tb - (la - kap * (g * t).sum() / t.sum())) < 1e-9       # (ii)
        dev = dnu - dnu.mean()
        assert abs(tt @ dev / (tt @ tt) - (lr - D * (g * t * tt).sum() / (tt @ tt))) < 1e-10   # (iii)
    u = np.ones(K)                                                                  # (iv) uniform tariffs
    g = np.r_[1.0, np.zeros(K - 1)]
    dnu = lin.response(base, shock(u, g))
    assert np.max(np.abs(dnu - dnu.mean() + D * (g - g.mean()))) < 1e-12
    t = rng.normal(size=K)                                                          # (v) full matching
    dnu = lin.response(base, shock(t, np.ones(K)))
    la1, lr1 = la - kap, lr - D
    assert np.max(np.abs(dnu - (la1 * t.mean() + lr1 * (t - t.mean())))) < 1e-12
    assert abs(la1 + (N - 2) * lr1) < 1e-12
