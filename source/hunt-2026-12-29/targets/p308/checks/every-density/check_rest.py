#!/usr/bin/env python3
"""Numerical checks (evidence only): Theorem 10.1; Lemma 6.2 for growing L; the limit in Lemma 7.2."""
import numpy as np
rng = np.random.default_rng(5)
out = []
def say(s): print(s, flush=True); out.append(s)

# --- Theorem 10.1: gamma_W(E) >= log(1/zeta) for the uniform law on [-h,h], E = 4+h+d
def gamma_W(W, E, h, n=40000):
    J = np.zeros((W, W))
    for k in range(W): J[k, (k+1) % W] += 1; J[(k+1) % W, k] += 1
    M = np.linalg.qr(rng.normal(size=(2*W, 2*W)))[0]; s = np.zeros(2*W)
    for i in range(n):
        v = rng.uniform(-h, h, W); T = np.zeros((2*W, 2*W))
        T[:W, :W] = E*np.eye(W)-np.diag(v)-J; T[:W, W:] = -np.eye(W); T[W:, :W] = np.eye(W)
        M, R = np.linalg.qr(T@M); s += np.log(abs(np.diag(R)))
    return np.sort(s/n)[::-1][W-1]
for h, d in ((1.0, 0.0), (3.0, 0.0), (3.0, 1.0)):
    E = 4+h+d; zeta = (2/h)*np.log((E+h)/(E-h))
    say(f"Theorem 10.1: h={h} E={E}: log(1/zeta)={np.log(1/zeta):.4f}   gamma_W, W=3,4,6: "
        + " ".join(f"{gamma_W(W, E, h):.4f}" for W in (3, 4, 6)))

# --- Lemma 6.2: |xi_s-c_s|/eps^1.5, |dxi/ds-(c0-E)|/eps^.5, |t_s-t_0|/(eps^.25|r|) for growing L
import scipy.sparse as sp, scipy.sparse.linalg as sla
E, a, q, nu, u = 0.3, 1.1, 7, 0.6, 0.05
th = np.arccos((E-a)/4); C = np.cos(th*(np.arange(q)-q/2)); s_ = np.sign(C*np.roll(C, -1))
fj = 0.5*sum((-1)**i*np.roll(s_, -i) for i in range(q))
nb = lambda s: [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]
def prof(x):
    j = (x[0]+x[1]+1) % q; return np.exp(-nu*max(abs(x[0]), abs(x[1])))*C[j]*np.exp(u*fj[j])
for L in (12, 18, 24, 30):
    eps = np.exp(-nu*L); sg = eps**2; s0 = eps**1.5
    V = [(x, y) for x in range(-L, L+1) for y in range(-L, L+1) if abs(x)+abs(y) <= 2*L-3]
    Vs = set(V); Vst = [s for s in V if s != (0, 0)]; ix = {s: k for k, s in enumerate(Vst)}
    Z = [ix[s] for s in Vst if any(t not in Vs for t in nb(s))]; N = [ix[s] for s in nb((0, 0))]; n = len(Vst)
    v0 = np.array([E-sum(prof(y) for y in nb(s))/prof(s) for s in Vst]); c0 = E-sum(prof(y) for y in nb((0, 0)))/prof((0, 0))
    psi = np.array([prof(s)/prof((0, 0)) for s in Vst])
    dep = np.array([L-max(abs(s[0]), abs(s[1])) for s in Vst]); w = 0.05*np.exp(-2*nu*dep)
    r_, c_ = zip(*[(i, ix[t]) for s, i in ix.items() for t in nb(s) if t in ix]); A = sp.csr_matrix((np.ones(len(r_)), (r_, c_)), (n, n))
    nz = len(Z); X_ = rng.normal(size=(nz, nz)); Th = 0.5*(X_+X_.T)/np.sqrt(nz); Y = rng.normal(size=(nz, 5)); Th = Th+0.1j*Y@Y.T
    v = v0+w*rng.uniform(-1, 1, n); r = rng.normal(size=nz); r /= np.linalg.norm(r)
    I, J_ = np.meshgrid(Z, Z, indexing="ij"); TS = sp.csr_matrix((Th.ravel(), (I.ravel(), J_.ravel())), (n, n))
    rhs = np.zeros(n, complex); rhs[Z] = -(r-1j*Th@r)
    P = np.zeros((n, 4)); P[N, range(4)] = 1
    # G_0 on N x N, G_0(N,:) z  (Woodbury for the changes at the four neighbours of the root)
    lu = sla.splu((A+sp.diags(v-E)-TS).tocsc().astype(complex)); g0 = lu.solve(P.astype(complex)); GNN = g0[N]; zN = (g0.T@rhs)
    GZZ = np.linalg.norm(lu.solve(np.eye(n)[:, Z].astype(complex))[Z], 2)
    def at(s):
        D = np.diag(s/((1+s)*psi[N])); B = np.linalg.inv(np.eye(4)+GNN@D)
        xi = E+(B@GNN).sum(); c = E+(1+s)*(c0-E); X = (xi-c)/sg
        return xi, c, (B@zN).sum()/eps/(X+1j)
    x0, _, t0 = at(0.0); m1 = m2 = m3 = 0
    for s in np.linspace(-s0, s0, 9):
        xi, c, t = at(s); m1 = max(m1, abs(xi-c)/eps**1.5); m3 = max(m3, abs(t-t0)/eps**.25)
        if s: m2 = max(m2, abs((xi-x0)/s-(c0-E))/eps**.5)
    note = "  (difference quotient: round-off)" if s0 < 1e-11 else ""
    say(f"Lemma 6.2: L={L} eps={eps:.1e} ||G_ZZ||={GZZ:.1f}: |xi-c|/eps^1.5={m1:.2e}  |xi'-(c0-E)|/eps^.5={m2:.2e}  |t_s-t_0|/(eps^.25|r|)={m3:.2e}"+note)

# --- Lemma 7.2: fraction of a in D with G_q(a) in D, for a fat Cantor set D in (-3,3), against the limit
def cantor(depth):
    iv = [(-3.0, 3.0)]
    for n_ in range(depth):
        iv = [p for lo, hi in iv for p in ((lo, (lo+hi)/2-0.5*(hi-lo)*0.4**(n_+1)), ((lo+hi)/2+0.5*(hi-lo)*0.4**(n_+1), hi))]
    return np.array(iv)
iv = cantor(12); lo, hi = iv[:, 0], iv[:, 1]
inD = lambda y: (np.searchsorted(lo, y, "right") > 0) & (y <= hi[np.maximum(np.searchsorted(lo, y, "right")-1, 0)])
aa = rng.uniform(-3, 3, 2000000); D = aa[inD(aa)]; E = 0.4; th = np.arccos((E-D)/4)
phi = rng.uniform(0, np.pi, len(D)); lim = inD(D-4*np.sin(th)*np.tan(phi)).mean()
say(f"Lemma 7.2: |D|={np.sum(hi-lo):.3f}; limit {lim:.4f}; q=3,5,11,51,301,3001,30001,300001: "
    + " ".join(f"{inD(D-4*np.sin(th)*np.tan(q_*th/2)).mean():.4f}" for q_ in (3, 5, 11, 51, 301, 3001, 30001, 300001)))
open("rest_out.txt", "w").write("\n".join(out)+"\n")
