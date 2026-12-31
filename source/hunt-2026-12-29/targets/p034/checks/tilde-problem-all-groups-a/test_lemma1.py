"""Lemma 1: check of identities and signs with random data on a finite cyclic group Z_M (dual = Z_M), Lambda random.

R = -Lambda u {0}  (case T)  or R = Gamma (case S).
 (i)   int p dnu = sum p^(g) nu^(-g)
 (ii)  mean over t of int G_J p_t g_t = int G_J * int p g
 (iii) for chi in R: |G_{J+1}^(chi)-G_J^(chi)| <= delta ||G_J^||_1 with delta = max |g^| on (R+Psi)\{0}, Psi=-spec G_J
 (iv)  |int p_j G_{J+1} - int p_j G_J| <= ||p_j^||_1 * max_{-F_j} |difference|
 (v)   reflected measure: (mu~)^(g) = mu^(-g) = int g dmu ; int p_j dmu = int f(x) p_j(-x) dx if f^ = (mu~)^ on Lambda
"""
import numpy as np

rng = np.random.default_rng(0)
M = 211
x = np.arange(M)
E = np.exp(2j * np.pi * np.outer(np.arange(M), x) / M)      # E[g,x] = g(x)


def hat(f):                       # f^(g) = mean f conj(g)
    return (E.conj() @ f) / M


def poly(c):
    return c @ E


worst = 0
for trial in range(300):
    Lam = rng.choice(M, size=rng.integers(3, 40), replace=False)
    caseT = rng.random() < .6
    R = np.unique(np.concatenate([(-Lam) % M, [0]])) if caseT else np.arange(M)
    # G_J >= 0 : square of a sparse polynomial, normalised
    c = np.zeros(M, complex)
    sp = rng.choice(M, size=3, replace=False)
    c[sp] = rng.normal(size=3) + 1j * rng.normal(size=3)
    G = np.abs(poly(c)) ** 2
    G /= G.mean()
    Gh = hat(G)
    spec = np.where(np.abs(Gh) > 1e-12)[0]
    # g >= 0, int g = 1, dense
    g = rng.random(M) ** 3
    g /= g.mean()
    gh = hat(g)
    F = rng.choice(Lam, size=2, replace=False)
    pc = np.zeros(M, complex)
    pc[F] = rng.normal(size=2) + 1j * rng.normal(size=2)
    p = poly(pc)
    p /= np.abs(p).max()
    pc = hat(p)
    # (i)
    assert abs((p * g).mean() - (pc * gh[(-np.arange(M)) % M]).sum()) < 1e-10
    # (ii)
    vals = []
    for t in range(M):
        pt, gt = np.roll(p, t), np.roll(g, t)            # f(x-t)
        vals.append((G * pt * gt).mean())
    assert abs(np.mean(vals) - G.mean() * (p * g).mean()) < 1e-10
    # (iii)
    t = int(rng.integers(M))
    gt = np.roll(g, t)
    G1 = G * gt
    D = hat(G1) - Gh
    Psi = (-spec) % M
    RP = np.unique((R[:, None] + Psi[None, :]) % M)
    RP = RP[RP != 0]
    delta = np.abs(gh[RP]).max()
    bound = delta * np.abs(Gh).sum()
    assert np.abs(D[R]).max() <= bound + 1e-10
    worst = max(worst, np.abs(D[R]).max() / bound)
    # (iv)
    lhs = abs((p * G1).mean() - (p * G).mean())
    assert lhs <= np.abs(pc).sum() * np.abs(D[(-F) % M]).max() + 1e-10
    assert set((-F) % M) <= set(R)
    # (v)
    mu = G1 / M                                           # measure with mass mu[x]
    mut = mu[(-x) % M]
    muth = E.conj() @ mut
    muh = E.conj() @ mu
    assert np.abs(muth - muh[(-np.arange(M)) % M]).max() < 1e-10
    assert np.abs(muth - E @ mu).max() < 1e-10
    f = mut * M                                           # a function with f^ = muth
    assert abs((p * mu).sum() - (f * p[(-x) % M]).mean()) < 1e-10
print("all identities verified in 300 random cases; largest ratio lhs/rhs in (2.1):", worst)
