"""Monte Carlo for the measure in Lemma 4.3 (used in case (b2) of 5.5):
 P( | cos arg[ phi'(y)(y-y~) ] | < tau^0.87 ) for y = g z, y~ = g z~, g admissible word of length n in S_tau.
 The words are sampled from the Markov chain with weights w_g, i.e. essentially from mu (y ~ mu)."""
import numpy as np
from sim import gens, delta_and_h, INV
from words import mul, letters
rng = np.random.default_rng(5)

def run(kind, e, n, taus, us, T=200000):
    g = gens(kind, eps=e); s, m1, W, Zp, mu = delta_and_h(g, 6)
    print("==", kind, "delta", round(s, 4), "n =", n)
    for tau in taus:
        S, fi, la = letters(g, tau)
        base = np.array([Zp[(W[:, 0] == j)][0] for j in range(6)])
        jj = np.array([(l+2) % 6 for l in la]); xg = S[:, 0]-S[:, 2]/(base[jj]-S[:, 1])
        c0 = 1/72
        w = rng.integers(0, len(S), (T, n)); ok = np.ones(T, bool)
        for k in range(n-1): ok &= np.abs(xg[w[:, k+1]]-S[w[:, k], 1]) >= 2*c0
        w = w[ok]
        I = rng.choice(len(Zp), len(w), p=mu); J = rng.choice(len(Zp), len(w), p=mu); K = rng.choice(len(Zp), len(w), p=mu)
        z, zt, xp = Zp[I], Zp[J], Zp[K]
        good = (np.abs(z-S[w[:, -1], 1]) >= c0) & (np.abs(zt-S[w[:, -1], 1]) >= c0) & (I != J)
        w, z, zt, xp = w[good], z[good], zt[good], xp[good]
        P = S[w[:, 0]]
        for k in range(1, n): P = mul(P, S[w[:, k]])
        y = P[:, 0]-P[:, 2]/(z-P[:, 1]); dy = P[:, 2]*(z-zt)/((z-P[:, 1])*(zt-P[:, 1]))
        row = []
        for u in us:
            worst = 0
            for x in Zp[rng.choice(len(Zp), 12, p=mu)]:
                X = x+u; Xp = xp+u
                f = (np.abs(y-X) >= .3) & (np.abs(y-Xp) >= .3) & (np.abs(X-Xp) > 0)
                v = (X-Xp)*dy/((y-X)*(y-Xp)); cs = np.abs(v.real)/np.maximum(np.abs(v), 1e-300)
                worst = max(worst, float((cs[f] < tau**0.87).sum()/len(y)))
            row.append(round(worst, 5))
        print(f"  tau={tau:.0e} tau^.87={tau**.87:.1e} words={len(w)}  max over 12 points x of P, for u={us}: {row}")

if __name__ == "__main__":
    us = [0, 1j, 0.5+0.5j, 0.3j]
    for n in (1, 2, 4):
        for kind, e in [("fuchs", 0), ("turn", 0), ("turn2", 0), ("near", .03)]:
            run(kind, e, n, [1e-1, 1e-2, 1e-3, 1e-4], us)
