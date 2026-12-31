"""Audit B: test of the second derivation in AUDIT-B-GAP-EVEN-DIMENSIONS.md, Section 4.1 (two circles from the extreme eigenvectors of P_N-P_{N2}; cases A, B, C;
transversality in case (iii) through the bilinear form).  High precision (mpmath is not needed: eps >= 1e-13). No part of a proof."""
import numpy as np
rng = np.random.default_rng(70)
def J(v): return v/(v@v)
def R(v): return np.eye(len(v)) - 2*np.outer(v, v)/(v@v)
def vv(x): return np.concatenate([x, [x@x, 1.]])
def Dx(x, h): return np.concatenate([h, [2*x@h, 0.]])
def orth(A): return np.linalg.qr(A)[0]
def P(Q): return Q@Q.T
def compl(Q): return np.linalg.svd(Q.T)[2][Q.shape[1]:].T
def dist(u, A): Q = orth(A); return np.linalg.norm(u-Q@(Q.T@u))
def F(y, U): return np.column_stack([vv(y)]+[Dx(y, U[:, j]) for j in range(U.shape[1])])
worst = {}
def rec(k, v): worst[k] = max(worst.get(k, 0.), float(v))
for d, p in ((4, 1), (6, 2), (8, 3), (10, 4)):
    Bf = np.zeros((d+2, d+2)); Bf[:d, :d] = -2*np.eye(d); Bf[d, d+1] = Bf[d+1, d] = 1
    for l in (p, p+1):
        for trial in range(6000):
            y = rng.uniform(-1, 1, d); sig = 10.**rng.uniform(-3, 0)
            u = rng.normal(size=d); y1 = y+sig*u/np.linalg.norm(u)
            while True:
                x = rng.uniform(-1.5, 1.5, d)
                if np.linalg.norm(x-y) > .5 and np.linalg.norm(x-y1) > .5: break
            eps = min(10.**rng.uniform(-13, -4), 1e-2*sig**2)
            kap = J(y-x)-J(y1-x); k = kap/np.linalg.norm(kap)
            phi = rng.choice([rng.uniform(0, np.pi/2), 10.**rng.uniform(-8, 0), np.pi/2-10.**rng.uniform(-8, 0)])
            h = rng.normal(size=d); h -= (h@k)*k; h /= np.linalg.norm(h)
            t1 = np.cos(phi)*k+np.sin(phi)*h; t2 = -np.sin(phi)*k+np.cos(phi)*h
            C = compl(np.column_stack([t1, t2]))@np.linalg.qr(rng.normal(size=(d-2, d-2)))[0]
            t = orth(np.column_stack([t1, C[:, :l-1]]))
            tp = orth(t+eps*rng.normal(size=t.shape)/np.sqrt(d*l)*rng.uniform(0, 1))
            N, N1 = R(x-y)@t, R(x-y1)@tp
            N2 = R(y1-y)@N1
            a, b = np.linalg.norm(t.T@k), np.linalg.norm(k-t@(t.T@k))
            floor = 1e-12/sig
            if min(a, b) > eps**.5:
                w, V = np.linalg.eigh(P(N)-P(N2)); hp, hm = V[:, -1], V[:, 0]
                q = min(dist(vv(x), np.column_stack([vv(y), Dx(y, hp+s*hm), vv(y1)])) for s in (1, -1))
                rec(('C two circles: dist*sig*g/eps', d, l), (q-floor)*sig*np.abs(w).max()/eps)
                rec(('C two circles: dist*sig/eps^1/2', d, l), (q-floor)*sig/eps**.5)
            elif b <= eps**.5: rec(('A Sigma', d, l), (dist(vv(x), np.column_stack([F(y, N), vv(y1)]))-floor)*sig/eps**.5)
            else: rec(('B B', d, l), (dist(vv(x), np.column_stack([F(y, compl(N)), vv(y1)]))-floor)*sig/eps**.5)
    # case (iii): S_1 = {omega in L1: B(omega,e0)=0}, e0 in B^perp (w.r.t. the form) of unit length with maximal pairing with L1
    for trial in range(3000):
        while True:
            x, y = rng.uniform(-1, 1, d), rng.uniform(-1, 1, d)
            if np.linalg.norm(x-y) > .5: break
        t = orth(rng.normal(size=(d, p))); e1 = 10.**rng.uniform(-10, -3)
        BB = orth(np.column_stack([F(x, compl(t)), vv(y)])+e1*rng.normal(size=(d+2, p+4))/10)       # x,y in B up to e1, direction t^perp at x
        t3 = orth(t+.08*rng.normal(size=t.shape)/np.sqrt(p))                                         # direction of the heavy sphere: within 1/9 of t
        L1 = orth(np.column_stack([F(x, t3), vv(y)])+e1*rng.normal(size=(d+2, p+2))/10)
        E = compl(orth(Bf@BB)) if False else np.linalg.svd((Bf@BB).T)[2][p+4:].T                      # B^perp for the form
        M = E.T@Bf@L1; U_, s_, Vt = np.linalg.svd(M); S1 = L1@Vt[1:].T
        e = max(dist(vv(x), BB), dist(vv(x), L1), 1e-14)
        rec(('(iii): dist(v(x),S_1)/eps', d, p), dist(vv(x), S1)/e); assert S1.shape[1] == p+1
for k_ in sorted(worst, key=str): print(k_, f"{worst[k_]:.3g}")
