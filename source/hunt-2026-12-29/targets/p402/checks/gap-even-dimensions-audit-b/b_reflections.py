"""Audit B: adversarial tests of Lemma 1.2 and of the second derivation (AUDIT-B-GAP-EVEN-DIMENSIONS.md, Section 4.1). No part of a proof.
Data are produced from the 'x at infinity' picture, so that all three cases and the borderline cases occur:
t in Gr(l,d), kappa=J(y-x)-J(y'-x) with prescribed angles to t, t' = t up to eps, N=R_{x-y}t, N'=R_{x-y'}t'.
Then the candidate subspaces are computed from (y,y',N,N') alone and compared with x."""
import numpy as np
rng = np.random.default_rng(7)
def J(v): return v/(v@v)
def R(v): return np.eye(len(v)) - 2*np.outer(v, v)/(v@v)
def vv(x): return np.concatenate([x, [x@x, 1.]])
def Dx(x, h): return np.concatenate([h, [2*x@h, 0.]])
def orth(A): return np.linalg.qr(A)[0]
def gapd(Q1, Q2): return np.linalg.norm(Q1@Q1.T-Q2@Q2.T, 2)
def compl(Q): return np.linalg.svd(Q.T)[2][Q.shape[1]:].T
def dist(u, A): Q = orth(A); return np.linalg.norm(u-Q@(Q.T@u))
def F(y, U): return np.column_stack([vv(y)]+[Dx(y, U[:, j]) for j in range(U.shape[1])])
def four_lines(N, N2):
    """the set g(N,N2) of [O, Lemma 4]"""
    PN, P2 = N@N.T, N2@N2.T; I = np.eye(N.shape[0])
    U, s, Vt = np.linalg.svd((I-PN)@P2); u2, v2 = U[:, 0], Vt[0]
    U, s, Vt = np.linalg.svd((I-P2)@PN); u1, v1 = U[:, 0], Vt[0]
    return [v1+v2, v1-v2, u1+u2, u1-u2]
worst = {}
names = {}
cases = {}
for d, p in ((4, 1), (6, 2), (8, 3), (10, 4)):
    for l in (p, p+1):
        for trial in range(6000):
            y = rng.uniform(-1, 1, d)
            sig = 10.**rng.uniform(-3, 0)
            u = rng.normal(size=d); y1 = y + sig*u/np.linalg.norm(u)
            while True:
                x = rng.uniform(-1.5, 1.5, d)
                if np.linalg.norm(x-y) > .5 and np.linalg.norm(x-y1) > .5: break
            eps = min(10.**rng.uniform(-13, -4), 1e-2*sig**2)
            kap = J(y-x)-J(y1-x); k = kap/np.linalg.norm(kap)
            # plane t with |P_t k|=cos(phi), |P_{t^perp}k|=sin(phi)
            phi = rng.choice([rng.uniform(0, np.pi/2), 10.**rng.uniform(-8, 0), np.pi/2-10.**rng.uniform(-8, 0)])
            W = compl(k[:, None])@rndW if False else None
            h = rng.normal(size=d); h -= (h@k)*k; h /= np.linalg.norm(h)
            t1 = np.cos(phi)*k+np.sin(phi)*h                     # in t
            t2 = -np.sin(phi)*k+np.cos(phi)*h                    # in t^perp
            C = compl(np.column_stack([t1, t2]))                 # orthogonal to both
            C = C@np.linalg.qr(rng.normal(size=(d-2, d-2)))[0]
            t = orth(np.column_stack([t1, C[:, :l-1]]))
            tp = orth(t+eps*rng.normal(size=t.shape)/np.sqrt(d*l)*rng.uniform(0, 1))
            N, N1 = R(x-y)@t, R(x-y1)@tp
            e0 = gapd(R(x-y)@N, R(x-y1)@N1)
            e0 = max(e0, 1e-15)
            N2 = orth(R(y1-y)@N1)
            g = gapd(N, N2)
            z, z2 = J(x-y), J(y1-y); e = (z-z2)/np.linalg.norm(z-z2)
            # the holonomy identity on subspaces
            key = ("d(R_e N,N2)/eps", d, l); worst[key] = max(worst.get(key, 0), (gapd(orth(R(e)@N), N2)-1e-13*1/sig)/e0)
            cand = {}
            cand['G'] = min(dist(vv(x), np.column_stack([vv(y), Dx(y, f), vv(y1)])) for f in four_lines(N, N2)) if g > 0 else 9.
            cand['S'] = dist(vv(x), np.column_stack([F(y, N), vv(y1)]))
            cand['B'] = dist(vv(x), np.column_stack([F(y, compl(N)), vv(y1)]))
            c = min(cand, key=cand.get); cases[(d, l, c)] = cases.get((d, l, c), 0)+1
            q = (cand[c]-1e-12/sig)/(eps**.5/sig)
            key = ("dist(v(x),family)*sig/eps^(1/2)", d, l)
            if q > worst.get(key, 0): worst[key] = q; names[key] = (c, sig, eps, phi)
            # case distinction of the second derivation
            a, b = np.linalg.norm(t.T@k), np.linalg.norm(k-t@(t.T@k))
            if b <= eps**.5: q = cand['S']; w = 'A: b<=eps^1/2 -> S'
            elif a <= eps**.5: q = cand['B']; w = 'B: a<=eps^1/2 -> B'
            else: q = cand['G']; w = 'C: else -> four circles'
            key = (w, d, l); worst[key] = max(worst.get(key, 0), (q-1e-12/sig)/(eps**.5/sig))
for k_ in sorted(worst, key=str): print(k_, f"{worst[k_]:.3g}", names.get(k_, ''))
print({str(k_): v for k_, v in sorted(cases.items())})
