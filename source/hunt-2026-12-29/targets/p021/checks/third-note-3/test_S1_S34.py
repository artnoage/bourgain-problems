"""(S3.4) along random deep points; Proposition C: Lambda_2 = {1-2^{-j}}, natural projection (eps=0) versus R (eps>0)."""
import mpmath as mp, random, math, numpy as np
from test_tree import Tree, params, omega_log, vprime_log

def S34(kap, x, depth=2, eps=mp.mpf(1)/8, cache=None):
    T = Tree(kap); K = T.Jstar(x)
    s, n = omega_log(T, x, eps=eps, depth=depth)
    tot = mp.mpf(0)
    for J in T.nodes_near(K, depth):
        for w, mu, b in ((0, T.lam(J), mp.mpf(-1)/2), (1, T.lam2(J), mp.mpf(-3)/2)):
            mt = mu+eps*b*mu.imag
            # approximate |vartheta'(mu~)| by exact near-path product
            lv = vprime_log(T, J, w, eps=eps, depth=1)-mp.log(mu.imag)
            tot += mp.e**(-lv)/abs(x-mt)
    return mp.e**s*tot, n

if __name__ == "__main__":
    random.seed(5)
    print("== (S3.4): |omega(x)| sum 1/(|v'(mu~)||x-mu~|)   (upper bound for the norm of R at x), eps=1/8 and eps=0 (natural projection)")
    for kap in [mp.mpf(1)/4, mp.mpf(1)/9, mp.mpf(1)/16]:
        k, R = params(kap); mp.mp.dps = int(k*math.log10(R))+30
        T = Tree(kap); vals = []; vals0 = []
        for it in range(3):
            J = tuple(random.choice((1, -1)) for _ in range(k)) if it else tuple([1]*k)
            x = T.x(J)
            v, n = S34(kap, x); vals.append(v)
            v0, n = S34(kap, x, eps=mp.mpf(0)); vals0.append(v0)
        print(f"kappa=1/{int(round(1/float(kap)))}, k={k}, k*kappa={float(kap)*k:.3f}: with omega: {[mp.nstr(v,5) for v in vals]}, without omega: {[mp.nstr(v,5) for v in vals0]}", flush=True)
    print("== Proposition C, Lambda = {0} u {1-2^-j, j<=n}: sup over zeta of the absolute sum bounding |R h(zeta)|")
    mp.mp.dps = 60
    for eps in (0, 0.03125, 0.0625, 0.125, 0.25):
        out = []
        for n in (5, 10, 20, 40, 80):
            e = mp.mpf(eps)
            a = [mp.mpf(1)]+[mp.mpf(2)**(-j) for j in range(1, n+1)]                 # 1-lambda
            at = [mp.mpf(1)]+[(1-e)*mp.mpf(2)**(-j) for j in range(1, n+1)]          # 1-lambda~
            # vartheta(z) = prod (z-lam~)/(1-lam z);  with t=1-z: z-lam~ = at - t ; 1-lam z = a + t - a t  (lam=1-a, z=1-t)
            den = lambda t, i: a[i]+t-a[i]*t
            # derivative at t=at[i]:  |v'| = prod_{q!=i} |at_q-at_i| / prod_q den(at_i,q)
            dv = []
            for i in range(n+1):
                p = mp.mpf(1)
                for q in range(n+1):
                    if q != i: p *= abs(at[q]-at[i])
                    p /= den(at[i], q)
                dv.append(p)
            best = mp.mpf(0)
            for m in np.linspace(-3, n+3, 4*n+25):
                th = mp.mpf(2)**(-m)
                if th > mp.pi: continue
                t = 1-mp.e**(1j*th)
                om = mp.mpf(1)
                for i in range(n+1): om *= abs((at[i]-t)/den(t, i))   # |vartheta| on T = |omega|
                S = om*mp.fsum(1/(dv[i]*abs(at[i]-t)) for i in range(n+1))
                best = max(best, S)
            out.append(float(best))
        print(f"eps={eps}: n=5,10,20,40,80 -> "+", ".join(f"{v:.3f}" for v in out), flush=True)
