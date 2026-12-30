"""Check of the explicit inequalities in my second derivation of the energy bound (stopping times instead of the Bregman divergence of Phi_A).
 skeleton Q = W^+ ;  lin(Q)=sum rho(E)(x(E)-x(Q)); high / top / exit with thresholds A, 2A;  Psi=(|x|-A)^+
 (S1) sum_{tops} rho(E) Psi(x(E)) <= sum_w rho(w) Psi(x(w)) + sum_Q |lin(Q)|
 (S2) sum_{Q not high} sum_{E end, not high} rho(E)(x(E)-x(Q))^2
        <= 2A sum_w rho(w) + 4A sum|lin(Q)| + sum_{tops}rho(E)(4A|x(E)| + 12A^2)
 and the size of the right sides relative to Lambda~ B, A Lambda~ B."""
import sys, numpy as np
from model import *
from gen import *
mx = {}
def rec(k, a, b):
    q = a/b if b > 0 else 0.
    mx[k] = max(mx.get(k, 0), q)
tot = 0
for (m, R, N, Np, lam) in [(2, 2, 3, 8, 1), (2, 2, 3, 8, 2), (2, 2, 4, 9, 3), (3, 2, 2, 8, 2), (2, 3, 3, 5, 1), (2, 3, 2, 5, 2), (3, 3, 2, 5, 1)]:
    M = Model(m, R, N, Np)
    for seed in range(40):
        rng = np.random.default_rng(seed+123456)
        S = int(rng.integers(2, 12)); p = rng.uniform(.2, 1, S); p /= p.sum()
        f = gen_f(M, rng); T = gen_T(M, S, p, rng, nev=int(rng.integers(3, 80)))
        ns = int(rng.integers(lam+1, lam+6))
        F0 = Flow(M, T, p, f, ns); T = T*(10.0**rng.uniform(0, 3)/max(F0.B0, 1e-12)); F = Flow(M, T, p, f, ns)
        tau = int(rng.integers(0, R**(Np+ns)))
        G = Forest(M, lam, tau, ns)
        x, rho = {}, {}
        def g(Y):
            if Y not in x:
                n, a, b = Y; L = R**(Np-n); lo, hi = tau+a*L, tau+(a+1)*L
                x[Y] = F.x(lo, hi, b); rho[Y] = F.rho(lo, hi, b)
            return x[Y], rho[Y]
        x0 = max(abs(g(W)[0]) for W in G.roots)
        for A in (0.02, 0.05, 0.1, 0.25, 0.5):
            if x0 > A: continue
            high = {W: False for W in G.roots}; st = list(G.roots); s1l = s1r = slin = s2l = tops = topx = fin = 0.
            while st:
                Q = st.pop(); xq, rq = g(Q); pr = G.parts(Q)
                if not pr:
                    fin += rq; s1r += rq*max(abs(xq)-A, 0); continue
                l = 0.
                for E in pr:
                    xe, re = g(E); l += re*(xe-xq)
                    high[E] = (abs(xe) > A and high[Q]) or abs(xe) >= 2*A
                    if high[E] and not high[Q]:
                        s1l += re*(abs(xe)-A); tops += re; topx += re*abs(xe)
                    if not high[E] and not high[Q]: s2l += re*(xe-xq)**2
                    st.append(E)
                slin += abs(l)
            tot += 1
            assert s1l <= s1r+slin+1e-9, (s1l, s1r, slin)
            r2 = 2*A*fin+4*A*slin+4*A*topx+12*A*A*tops
            assert s2l <= r2+1e-9, (s2l, r2)
            rec('S1', s1l, s1r+slin); rec('S2', s2l, r2); rec('lin/(L B)', slin, G.L*F.B); rec('S2/(A L B)', s2l, A*G.L*F.B); rec('tops*A/(L B)', tops*A, G.L*F.B)
print('instances (with A):', tot, {k: round(v, 4) for k, v in mx.items()})
