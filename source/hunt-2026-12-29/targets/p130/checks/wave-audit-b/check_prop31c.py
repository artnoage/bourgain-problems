"""Prop. 3.1, algebraic part, for a GENERIC real Hamiltonian: random complex coefficients of degree 4 and 6 with P_(al',al) = conj P_(al,al'), no selection rule.
(1) |(N+P)(Xi(q)) - (N+P')(q)| ~ |q|^(DEG+2) at real points and at points where q, qbar are independent;  (2) Xi real and symplectic up to truncation;
(3) negative controls, which must fail at order 4: the wrong sign of F in the transformation; no transformation at all."""
import numpy as np
import check_prop31_core as core
from check_prop31_core import Sys
rng = np.random.default_rng(11)
def generic(S, N, amp4, amp6):
    P = np.zeros(len(S.G), complex)
    for a, g in enumerate(S.G):
        d = S.deg[a]
        if d > 6: continue
        b = S.idx[tuple(np.concatenate([g[N:], g[:N]]))]
        if b < a: continue
        c = (amp4 if d == 4 else amp6)*(rng.normal()+1j*rng.normal())
        P[a] = c; P[b] = np.conj(c)
        if a == b: P[a] = c.real
    return P
def run(N, DEG, lam):
    S = Sys(N, DEG, lam, 1.0); S.P0 = generic(S, N, 0.05, 0.05)
    P1 = S.flow()
    herm = max(abs(P1[S.idx[tuple(np.concatenate([g[N:], g[:N]]))]]-np.conj(P1[a])) for a, g in enumerate(S.G))
    def H(P, z): return S.evalH(P, z)
    u = rng.normal(size=N)+1j*rng.normal(size=N); u /= np.linalg.norm(u)
    w = rng.normal(size=2*N)+1j*rng.normal(size=2*N); w /= np.linalg.norm(w)
    rs = np.array([0.4, 0.3, 0.22, 0.16])
    for name, base in (("real point", np.concatenate([u, np.conj(u)])), ("independent q,qbar", w)):
        e = np.array([abs(H(S.P0, S.Xi(r*base))-H(P1, r*base)) for r in rs])
        sl = np.diff(np.log(e))/np.diff(np.log(rs))
        print(f"N={N} DEG={DEG} {name}: defects {' '.join('%.1e'%x for x in e)}  slopes {np.array2string(sl, precision=2)} (expected {DEG+2})")
    z = 0.25*np.concatenate([u, np.conj(u)]); X = S.Xi(z)
    print(f"   coefficients of P' Hermitian: {herm:.1e};  Xi real: {np.abs(X[N:]-np.conj(X[:N])).max():.1e}", end="")
    for r in (0.3, 0.2):
        z = r*np.concatenate([u, np.conj(u)]); h = 1e-4; M = np.zeros((2*N, 2*N), complex)
        for k in range(2*N):
            e = np.zeros(2*N, complex); e[k] = h; M[:, k] = (S.Xi(z+e)-S.Xi(z-e))/(2*h)
        Jm = np.block([[np.zeros((N,N)), np.eye(N)], [-np.eye(N), np.zeros((N,N))]])
        print(f";  |M^T J M - J| at r={r}: {np.abs(M.T@Jm@M-Jm).max():.1e} (|M-1|={np.abs(M-np.eye(2*N)).max():.1e})", end="")
    print()
    return S, P1, u, rs
for N, DEG, lam in ((2, 10, [1.03, 1.97]), (3, 8, [1.03, 1.97, 3.02])):
    S, P1, u, rs = run(N, DEG, lam)
    base = np.concatenate([u, np.conj(u)])
    # control A: fields of the flow with the opposite sign of F in the transformation
    sg = S.sg.copy(); S.sg = -sg
    e = np.array([abs(S.evalH(S.P0, S.Xi(r*base))-S.evalH(P1, r*base)) for r in rs]); S.sg = sg
    print("   control, wrong sign of F in the transformation: slopes", np.array2string(np.diff(np.log(e))/np.diff(np.log(rs)), precision=2))
    # control B: identity without any transformation
    e = np.array([abs(S.evalH(S.P0, r*base)-S.evalH(P1, r*base)) for r in rs])
    print("   control, no transformation:                      slopes", np.array2string(np.diff(np.log(e))/np.diff(np.log(rs)), precision=2))
