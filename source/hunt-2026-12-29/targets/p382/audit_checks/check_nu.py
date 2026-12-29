"""Independent numerical test (evidence only) of Proposition 3.1 and Lemma 4.3 of RESULT.md
for the Schottky group of schottky_gap.py with the true weights |alpha'(x)|^delta.

nu(r,x) = sum over admissible words alpha of length r of |alpha'(x)|^delta * (point mass at alpha mod q).
 (i)  excess(r) = |G_q|^(1/2) ||nu||_2 / ||nu||_1 - 1   must go to 0 exponentially (Prop. 3.1);
 (ii) ||T_nu on E_q^q|| <= |G_q|^(1/2) q^(-1/3) ||nu||_2 (Lemma 4.3), and
      ||T_nu on E_q^q|| <= (|G_q|/D_q)^(1/2) ||nu||_2, D_q = prod p^(r-1)(p-1)/2.
"""
import numpy as np, math, sys, time
from schottky_gap import LET, CEN, Vecs, unit_classes, factor, find_delta
delta = find_delta(12)

def words(q, r, j, x):
    """all admissible words applied to x in interval j; returns matrices mod q and weights"""
    a = np.array([1 % q]); b = np.array([0]); c = np.array([0]); d = np.array([1 % q])
    X = np.array([x]); W = np.array([1.0]); L = np.array([j])
    for n in range(r):
        A = []; B = []; C = []; D = []; XX = []; WW = []; LL = []
        for i in range(4):
            ok = L != (i+2) % 4
            g = LET[i]; x0 = X[ok]; den = g[2]*x0+g[3]
            XX.append((g[0]*x0+g[1])/den); WW.append(W[ok]*np.abs(den)**(-2*delta)); LL.append(np.full(ok.sum(), i, np.int8))
            a0, b0, c0, d0 = a[ok], b[ok], c[ok], d[ok]
            A.append((g[0]*a0+g[1]*c0) % q); B.append((g[0]*b0+g[1]*d0) % q)
            C.append((g[2]*a0+g[3]*c0) % q); D.append((g[2]*b0+g[3]*d0) % q)
        a, b, c, d = map(np.concatenate, (A, B, C, D)); X = np.concatenate(XX); W = np.concatenate(WW); L = np.concatenate(LL)
    return a, b, c, d, W

def aggregate(q, a, b, c, d, W):
    key = ((a*q+b)*q+c)*q+d
    u, invx = np.unique(key, return_inverse=True)
    return u, np.bincount(invx, W)

def order(q):
    n = q**3
    for p, r in factor(q): n = n//p**2*(p*p-1)
    return n

print("delta = %.10f" % delta)
print("(i) |G_q|^(1/2)||nu||_2/||nu||_1 - 1 for word length r")
for q in (11, 13, 17, 25, 121, 169):
    n = order(q); row = []
    for r in (2, 4, 6, 8, 10, 12, 14, 15):
        a, b, c, d, W = words(q, r, 0, 2.3)
        u, m = aggregate(q, a, b, c, d, W)
        row.append((r, math.sqrt(n)*np.linalg.norm(m)/m.sum()-1))
    print("q=%4d |G|=%8d : " % (q, n)+"  ".join("r=%d: %.4g" % t for t in row), flush=True)

print("(ii) norm of T_nu on E_q^q (power iteration on T* T in Ind(chi_m), m over units mod squares)")
rng = np.random.default_rng(3)
for q, rs in ((11, (4, 6, 8)), (13, (4, 6, 8)), (25, (4, 6, 8)), (23, (4, 6, 8)), (121, (4, 6, 7)), (143, (4, 6))):
    V = Vecs(q); n = order(q); D = 1.0
    for p, r in factor(q): D *= p**(r-1)*(p-1)/2
    for r in rs:
        a, b, c, d, W = words(q, r, 0, 2.3); u, m = aggregate(q, a, b, c, d, W)
        S = []
        for key in u:
            k = int(key); d0 = k % q; k //= q; c0 = k % q; k //= q; b0 = k % q; a0 = k//q
            S.append((a0, b0, c0, d0))
        best = 0
        acts = [V.act((d0, -b0, -c0, a0)) for (a0, b0, c0, d0) in S]      # T_{delta_h} = R(h^{-1})
        adj = [V.act(s) for s in S]
        for mm in unit_classes(q):
            f = rng.standard_normal(V.n)+1j*rng.standard_normal(V.n); f /= np.linalg.norm(f)
            tab = np.exp(2j*np.pi*((mm*np.arange(q)) % q)/q)
            for it in range(40):
                g = np.zeros(V.n, complex)
                for (i, k), w in zip(acts, m): g += w*tab[k]*f[i]
                h = np.zeros(V.n, complex)
                for (i, k), w in zip(adj, m): h += w*tab[k]*g[i]
                lam = np.linalg.norm(h); f = h/lam
            best = max(best, math.sqrt(lam))
        l1 = m.sum(); l2 = np.linalg.norm(m)
        print("q=%4d r=%d support=%6d  ||T_nu|E||/||nu||_1 = %.4f   (|G|/D)^(1/2)||nu||_2/||nu||_1 = %.4f   |G|^(1/2)q^(-1/3)||nu||_2/||nu||_1 = %.4f   ok: %s"
              % (q, r, len(u), best/l1, math.sqrt(n/D)*l2/l1, math.sqrt(n)*q**(-1/3)*l2/l1, best <= math.sqrt(n/D)*l2*(1+1e-9)), flush=True)
