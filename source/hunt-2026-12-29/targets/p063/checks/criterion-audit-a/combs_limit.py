#!/usr/bin/env python3
"""The comb sets S of Example 3 for alpha_- and alpha_+ (exact cell formula, r_2 -> infinity), E=[0,1).

beta = v_1/p^2 + v_2/(r_2 p), v_1 = floor(p y)^2 mod p, v_2 = floor(p {q_2 y})^2 mod p.   alpha_-: q_2 = p^2 (q_2 beta_1 integer);
alpha_+: q_2 = p(p+1) (q_2 beta_1 = v_1/p mod 1), as in (5.1) of 1K.  S = {t: {q_2 t} < 1/K, {r_2 t} < 1/2}, |S| = 3/(2K) on [0,3].
For r_2 -> infinity the phase rho = {r_2 z} is independent of z = (i+theta)/q_2, 0 <= theta < 1.
Result: G(s) = (|S|^{-1} int (m_S(z,s)-m_S(z,0))^2 dz)^{1/2} by random sampling of z in the set where m_S != 0; gamma(delta) >= max_{|s|<=delta} G(s)."""
import numpy as np
from math import sqrt
rng = np.random.default_rng(0)
def run(p, sign, kap, samples):
    q = p*p if sign == '-' else p*(p+1); n = q*p; j = np.arange(n); h = 1/n; K = kap*p
    v1 = (j*p//n)**2 % p; nu = ((j % p)**2 % p)/p; qb = np.zeros(n) if sign == '-' else v1/p
    B = (qb < 1/K-1e-12) & (nu < .5); vals = [0.] if sign == '-' else sorted(set(v1/p))
    cB = np.concatenate([[0], np.cumsum(B)])
    shifts = [k/n for k in (1, p//2, p//3, 2*p+1, 5*p+p//2, -1, -(p//2))]; acc = np.zeros(len(shifts))
    width = len(vals)*2/K                                    # theta in union over v of (-v-1/K, -v+1/K): measure of the z set = 2 * width (|z|<1)
    for _ in range(samples):
        i = rng.integers(-q, q); th = (-vals[rng.integers(len(vals))]+rng.uniform(-1/K, 1/K)) % 1; rho = rng.random()
        z = (i+th)/q; A = ((qb+th) % 1 < 1/K) & ((nu+rho) % 1 < .5); J = np.nonzero(A)[0]
        def m(w):                                            # w = z-s; y in cell J, y-w in E(S)
            x = w*n; I = int(np.floor(x)); F = x-I; r = 0.
            for I0, c in ((I, 1-F), (I+1, F)):
                k = J-I0; k = k[(k >= 0) & (k < n)]; r += c*B[k].sum()
            return r*h
        m0 = m(z); acc += [(m(z-s)-m0)**2 for s in shifts]
    G = np.sqrt(acc/samples*2*width/(3/(2*K))); return G.max(), shifts[int(G.argmax())], q
print("p      alpha_-: q_2, G(s), s              alpha_+: q_2, G(s), s        G_+ * p^{1/2}")
for p, N in ((5, 4000), (11, 4000), (23, 3000), (47, 1200), (71, 500)):
    a = max((run(p, '-', k, N) for k in (2, 4)), key=lambda t: t[0]); b = max((run(p, '+', k, N) for k in (.5, 2, 4)), key=lambda t: t[0])
    print("%-4d   %6d  %.3f  %.2e            %6d  %.3f  %.2e       %.2f" % (p, a[2], a[0], a[1], b[2], b[0], b[1], b[0]*sqrt(p)), flush=True)
