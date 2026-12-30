"""(E2) one-sided functions chi_i for h(t_*) on the interval I = {|n-p/2| <= k}; checks of (m3), (26.19), (26.21), of the slopes, of the list of
near resonant pairs, and of the block structure (T2) of the compression P(H^0_{t_*+s/2}+U-E)P."""
import numpy as np
from model import V, tstar, GOLD


def hmat(v, t, w, I, lam):
    return np.diag(v(t + I * w)) + (np.eye(len(I), k=1) + np.eye(len(I), k=-1)) / lam


def onesided(v, lam, w, eta, p, br, k, g=1e-3):
    phi = 0.5 + eta; ts = tstar(phi, p, w, br)
    I = np.arange(int(np.ceil(p / 2 - k)), int(np.floor(p / 2 + k)) + 1)
    r = np.abs(I - p / 2)
    h = hmat(v, ts, w, I, lam)
    e, X = np.linalg.eigh(h)
    J = (I > p / 2).astype(float)
    used = np.zeros(len(e), bool); chi = []; ctr = []; partner = []; 
    order = np.argsort(e)
    i = 0
    while i < len(e):
        cl = [i]
        while i + 1 < len(e) and e[i + 1] - e[cl[-1]] < g:
            i += 1; cl.append(i)
        i += 1
        Xc = X[:, cl]
        if len(cl) == 1:
            chi.append(Xc[:, 0]); partner.append(None)
            ctr.append(I[np.argmax(np.abs(Xc[:, 0]))])
        else:
            mu, W = np.linalg.eigh(Xc.T @ (J[:, None] * Xc))
            Y = Xc @ W
            base = len(chi)
            for c in range(len(cl)):
                chi.append(Y[:, c]); ctr.append(I[np.argmax(np.abs(Y[:, c]))])
                partner.append(base + 1 - c if len(cl) == 2 else -len(cl))
    chi = np.array(chi).T
    return I, ts, phi, h, chi, np.array(ctr), partner


def run(c3, lam, eta, p, br, k):
    v = V(c3); w = GOLD
    I, ts, phi, h, chi, a, partner = onesided(v, lam, w, eta, p, br, k)
    m = len(I)
    E = np.einsum('ni,nm,mi->i', chi, h, chi)
    hp = np.diag(v.d(ts + I * w))
    g = np.einsum('ni,nm,mi->i', chi, hp, chi)
    M = chi.T @ h @ chi
    kap = np.zeros(m)
    for i, q in enumerate(partner):
        if q is not None and q >= 0: kap[i] = M[i, q]
    # (m3)
    R = M - np.diag(E)
    for i, q in enumerate(partner):
        if q is not None and q >= 0: R[i, q] -= kap[i]
    err_m3 = np.abs(R).max()
    # R chi_j on second coordinate; interval is symmetric under n -> p-n
    sg = (-1.0) ** np.abs(I)
    Rchi = sg[:, None] * chi[::-1, :]
    # check 26.15 on the box
    h2 = hmat(v, phi + ts, w, I, lam)
    err15 = np.abs(h2 @ Rchi + sg[:, None] * (h @ chi)[::-1, :]).max()
    # (26.19): matrix elements of H0 in Psi_ij = h chi_i (x) R chi_j + chi_i (x) h2 R chi_j
    A = chi.T @ h @ chi; B2 = Rchi.T @ h2 @ Rchi     # H0 = A (x) 1 + 1 (x) B2
    err19 = np.abs(B2 + A).max()                       # <R chi_i, h2 R chi_j> = - <chi_i, h chi_j>
    # (26.21) for s = 0.03 + 0.01i
    s = 0.03 + 0.01j
    h1s = hmat(v, ts + s / 2, w, I, lam); h1ms = hmat(v, ts - s / 2, w, I, lam); h2s = hmat(v, phi + ts + s / 2, w, I, lam)
    err21 = np.abs(Rchi.T @ h2s @ Rchi + chi.T @ h1ms @ chi).max()
    D = np.diag(chi.T @ (h1s - h1ms) @ chi)
    err16 = np.abs(D - s * g).max() / abs(s) ** 3
    r = np.abs(a - p / 2)
    # list of pairs with |E_i - E_j| < 1e-3, neither flat nor partners
    bad = [(int(a[i]), int(a[j])) for i in range(m) for j in range(m) if i != j and abs(E[i] - E[j]) < 1e-3 and partner[i] != j]
    print('c3=%.1f lam=%g eta=%.0e p=%d br=%d k=%d: (m3) %.1e (26.15) %.1e (26.19) %.1e (26.21) %.1e (26.16)/|s|^3 %.1f | partners %d of %d, other near pairs %d' % (
        c3, lam, eta, p, br, k, err_m3, err15, err19, err21, err16, sum(q is not None for q in partner), m, len(bad)))
    q2 = [i for i, q in enumerate(partner) if q is not None and q >= 0]
    if q2:
        rr = r[q2]; kk = np.abs(kap[q2]) + 1e-300; gg = g[q2]
        o = np.argsort(rr)
        print('   r_i, |kappa_i|, g_i, g_{i*}:', '; '.join('%g %.0e %+.3f %+.3f' % (rr[j], kk[j], gg[j], g[partner[q2[j]]]) for j in o[:12:2]))
    print('   min |g_i| = %.2e at r = %g;  min over r_i > 5: %.2e' % (np.abs(g).min(), r[np.argmin(np.abs(g))], np.abs(g[r > 5]).min()))


for c3 in (0.3, 0.6):
    for eta in (0.0, 1e-8, 1e-3):
        for p, br in ((0, 0), (1, 0), (1, 1)):
            run(c3, 20.0, eta, p, br, 40)
