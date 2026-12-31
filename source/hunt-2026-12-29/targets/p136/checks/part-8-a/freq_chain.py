# Size of S_k . dV_3(I) for the actual chain p=2 (nu=0, r=5, B=64, L=129, M=7), used for (A2) in 45.3
import numpy as np, time, mpmath as mp
from freq import FG
tau = lambda a: -1 if bin(a).count('1') % 2 else 1
def setup(m, r=5, nu=0, M=7):
    B = 2**(r+1); L = 2*B+1; n = lambda i: 2**nu*(2*i+1)
    D = [{n(j*L+a): 2*tau(a) for a in range(B)} for j in range(m+1)]
    Y = [{n(j*L+B+a): 2*tau(a) for a in range(B)} for j in range(m+2)]
    b = n(m*L+2*B)
    rho = lambda j: max(2.0**-j, (j+1.0)**-M)
    E = sorted(set().union(*D, *Y, {b}))
    return B, L, D, Y, b, rho, E
rng = np.random.default_rng(3)
if __name__ == "__main__":
    for m in (1, 2):
        B, L, D, Y, b, rho, E = setup(m); pos = {q: i for i, q in enumerate(E)}
        jn = {}
        for j, S in enumerate(D):
            for q in S: jn[q] = j
        for j, S in enumerate(Y):
            for q in S: jn[q] = j
        jn[b] = m
        print("m=%d |E|=%d largest mode %d" % (m, len(E), E[-1]))
        for kappa in (1e-2, 1e-3, 1e-4):
            for kind in ("orbit-like", "random in (0,9 kappa rho]"):
                if kind == "orbit-like":
                    J = np.array([6*rho(jn[q]) for q in E]); J[pos[b]] = 0.01*rho(m)
                    for S, j in [(D[j], j) for j in range(m+1)]+[(Y[j], j) for j in range(m+2)]:
                        P = rng.uniform(-1.04, 1.04)*rho(j)
                        for q, x in S.items(): J[pos[q]] += P*x
                else: J = np.array([9*rho(jn[q])*rng.uniform(1e-3, 1) for q in E])
                t0 = time.time(); S_ = FG(E, q=6).solve(kappa*J)
                g = S_.dV3b
                out = []
                for lab, fam in (("D", D), ("Y", Y)):
                    for j, S in enumerate(fam):
                        val = sum(x*g[pos[q]] for q, x in S.items()); out.append("%s%d:%.1e" % (lab, j, abs(val)/(kappa**1.5*rho(j))))
                print("  kappa=%.0e %-26s it=%d  max|dV_3|/kappa^1.5=%.2e  |S.dV_3|/(kappa^1.5 rho_j): %s  (%.0fs)" % (kappa, kind, S_.it, np.abs(g).max()/kappa**1.5, " ".join(out), time.time()-t0), flush=True)
