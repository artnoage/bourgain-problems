"""Numerical tests of Section S2 (Steps 1-3) and S3 (Lemma S3.1) with multiprecision arithmetic."""
import mpmath as mp, itertools, random, math, sys
import numpy as np

def params(kappa):
    k = math.ceil(float(kappa)**(-1.5) - 1e-12)
    return k, 16*k

class Tree:
    def __init__(self, kappa):
        self.kappa = mp.mpf(kappa); self.k, self.R = params(kappa)
        self.ell = [mp.mpf(self.R)**(-n) for n in range(self.k+1)]
    def x(self, J):
        return mp.fsum(J[i]*self.ell[i] for i in range(len(J)))
    def lam(self, J):
        return mp.mpc(self.x(J), self.kappa*self.ell[len(J)])
    def lam2(self, J):
        return mp.mpc(self.x(J)+2*self.ell[len(J)], self.kappa*self.ell[len(J)])
    def Jstar(self, x):
        J = ()
        while len(J) < self.k:
            n = len(J); xJ = self.x(J)
            nxt = None
            for e in (1, -1):
                if abs(x-(xJ+e*self.ell[n])) <= self.ell[n]/2: nxt = e
            if nxt is None: break
            J = J+(nxt,)
        return J
    def nodes_near(self, K, depth):
        """all nodes I such that |I| <= (length of common initial segment with K)+depth; includes K|i."""
        out = []
        kk = self.k
        def rec(I, common):
            if len(I) < kk:
                out.append(I)
            if len(I) >= kk-1: return
            for e in (1, -1):
                I2 = I+(e,)
                if common and len(I2) <= len(K) and I2 == K[:len(I2)]:
                    rec(I2, True)
                else:
                    # last common length
                    c = 0
                    while c < min(len(I2), len(K)) and I2[c] == K[c]: c += 1
                    if len(I2)-c <= depth: rec(I2, False)
        rec((), True)
        return out

def omega_log(T, x, eps=mp.mpf(1)/8, depth=3):
    K = T.Jstar(x)
    s = mp.mpf(0)
    for J in T.nodes_near(K, depth):
        for mu, beta in ((T.lam(J), mp.mpf(-1)/2), (T.lam2(J), mp.mpf(-3)/2)):
            s += mp.log(abs(1-eps*beta*mu.imag/(x-mu)))
    return s, len(K)

def vprime_log(T, J, which, eps=mp.mpf(1)/8, depth=3):
    """log |vartheta'(mu~)| * y_mu"""
    mu = T.lam(J) if which == 0 else T.lam2(J)
    beta = mp.mpf(-1)/2 if which == 0 else mp.mpf(-3)/2
    mt = mu+eps*beta*mu.imag
    s = -mp.log(abs(mt-mp.conj(mu)))
    for I in T.nodes_near(J, depth):
        for w, nu, b in ((0, T.lam(I), mp.mpf(-1)/2), (1, T.lam2(I), mp.mpf(-3)/2)):
            if I == J and w == which: continue
            nt = nu+eps*b*nu.imag
            s += mp.log(abs((mt-nt)/(mt-mp.conj(nu))))
    return s+mp.log(mu.imag)

if __name__ == "__main__":
    random.seed(1)
    print("== S3: log|omega_kappa(x)| + eps*kappa*n(x) should be O(1); log(|vartheta'(mu~)| y_mu)+eps*kappa*|J| = O(1)")
    for kap in [mp.mpf(1)/4, mp.mpf(1)/9, mp.mpf(1)/16, mp.mpf(1)/36, mp.mpf(1)/64]:
        k, R = params(kap)
        mp.mp.dps = int(k*math.log10(R))+40
        T = Tree(kap)
        lo = hi = None; lo2 = hi2 = None
        depth = 2 if k > 60 else 3
        ntest = 60 if k < 100 else 14
        for it in range(ntest):
            n = random.choice([k, k, k//2, 1, 2, k-1, k//3])
            J = tuple(random.choice((1, -1)) for _ in range(n))
            if it % 3 == 0: J = tuple([1]*n)
            if it % 3 == 1: J = tuple([-1]*n)
            # x near the word J at various relative distances
            sc = T.ell[n-1] if n > 0 else mp.mpf(1)
            x = T.x(J)+sc*mp.mpf(random.choice([0, 0.499, -0.499, 0.3, 1e-3]))
            s, nx = omega_log(T, x, depth=depth)
            v = s+kap*nx/8
            lo = v if lo is None else min(lo, v); hi = v if hi is None else max(hi, v)
            if n < k:
                for w in (0, 1):
                    v2 = vprime_log(T, J, w, depth=depth)+kap*n/8
                    lo2 = v2 if lo2 is None else min(lo2, v2); hi2 = v2 if hi2 is None else max(hi2, v2)
        print(f"kappa=1/{int(round(1/float(kap)))} k={k} R={R}: log|omega|+eps kappa n in [{mp.nstr(lo,5)}, {mp.nstr(hi,5)}];  log(y|v'|)+eps kappa|J| in [{mp.nstr(lo2,5)}, {mp.nstr(hi2,5)}]; eps*kappa*k={float(kap)*k/8:.3f}", flush=True)
