#!/usr/bin/env python3
"""Numerical test of the reduction of Section 36: full system in the coordinates v with Hamiltonian
   sum (2 pi n)^3 I_n - 3 sum I_n^2 + V3(I) + eps P(v)      (V3 = a model cubic polynomial)
against the reduced system (36.7) with the Hamiltonian H = h - V of (36.8) (truncation inactive).
P(v) is coded literally from (35.3),(35.4) as a function of v; its gradient is taken by complex step in v.
The linear part is removed by the rotation v -> rotating frame, after a test that P is invariant under it."""
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(12345)
A_ = [0, 4, 7, 11]; B_ = [1, 2, 9, 10]
def qv(t, N):
    k = np.zeros(N+1, int)
    for a in A_: k[t+a] += 1
    for b in B_: k[t+b] -= 1
    return k

def setup(m, extra=2):
    J = m+extra                        # include the terms j=0..J of (35.3)
    N = 24*(J+2)
    D = [2*qv(24*j+1, N) for j in range(J+2)]
    Y = [2*qv(24*j+13, N) for j in range(J+2)]
    s = [24*j+6 for j in range(J+2)]
    E = set()
    for j in range(m+1): E |= set(np.nonzero(D[j])[0])
    for j in range(m+2): E |= set(np.nonzero(Y[j])[0])
    E.add(s[m])
    return N, J, D, Y, s, sorted(int(x) for x in E)

def P_of_v(vp, vm, N, J, D, Y, s):
    """vp[n]=v_n, vm[n]=v_{-n}; complex values allowed (holomorphic extension: zeta, zetabar independent)"""
    z = (vp+1j*vm)/np.sqrt(2); zb = (vp-1j*vm)/np.sqrt(2)
    I = z*zb
    def Re(k):
        a = np.prod(np.where(k > 0, z, 1)**np.maximum(k, 0)*np.where(k < 0, zb, 1)**np.maximum(-k, 0))
        b = np.prod(np.where(k > 0, zb, 1)**np.maximum(k, 0)*np.where(k < 0, z, 1)**np.maximum(-k, 0))
        return (a+b)/2
    def IS(k): return np.prod(I[np.nonzero(k)[0]])
    tot = 0
    for j in range(J+1):
        R = (IS(D[j])*IS(Y[j])*IS(Y[j+1])*Re(Y[j+1]-Y[j]) + IS(Y[j])*IS(Y[j+1])*Re(Y[j+1]+Y[j]-D[j])
             - 0.5*IS(Y[j])**2*Re(2*Y[j+1]-D[j]) - 0.5*IS(Y[j+1])**2*Re(D[j]-2*Y[j]))
        tot = tot + Re(D[j]-2*D[j+1]) + I[s[j]]*Re(Y[j+1]) + R
    return -tot

def grad_P(vp, vm, modes, data):
    h = 1e-30
    gp = np.zeros_like(vp); gm = np.zeros_like(vm)
    for n in modes:
        a = vp.astype(complex).copy(); a[n] += 1j*h
        gp[n] = holo_im(a, vm.astype(complex), data)/h
        b = vm.astype(complex).copy(); b[n] += 1j*h
        gm[n] = holo_im(vp.astype(complex), b, data)/h
    return gp, gm
def holo_im(a, b, data):
    # complex step: P is a real polynomial in (vp,vm); evaluate with a second imaginary unit via dual numbers instead
    raise NotImplementedError

# --- dual-number evaluation of P (exact first derivatives, no step size) ---
def P_grad(vp, vm, modes, data):
    N, J, D, Y, s = data
    z = (vp+1j*vm)/np.sqrt(2); zb = np.conj(z); I = (z*zb).real
    # list of monomials c * prod z^alpha zb^beta  (real part)
    gz = np.zeros(N+1, complex)      # dP/d zbar
    val = 0.0
    for c, al, be in MON:
        idx = np.nonzero(al+be)[0]
        M = np.prod(z[idx]**al[idx]*zb[idx]**be[idx])
        val += c*M.real
        # Re M = (M+conj M)/2 ; d/dzbar M = be M/zb ; d/dzbar conj M = al conj(M)/zb
        for n in idx:
            if be[n]: gz[n] += c*0.5*be[n]*np.prod(np.delete(z[idx]**al[idx]*zb[idx]**be[idx], np.where(idx == n)[0]))*z[n]**al[n]*zb[n]**(be[n]-1)
            if al[n]: gz[n] += c*0.5*al[n]*np.conj(np.prod(np.delete(z[idx]**al[idx]*zb[idx]**be[idx], np.where(idx == n)[0]))*z[n]**(al[n]-1)*zb[n]**be[n])
    # d/dzbar = (d_vp + i d_vm)/sqrt2
    return val, np.sqrt(2)*gz.real, np.sqrt(2)*gz.imag

def monomials(N, J, D, Y, s):
    out = []
    def add(c, Is, k):
        al = np.maximum(k, 0).copy(); be = np.maximum(-k, 0).copy()
        for n in Is: al[n] += 1; be[n] += 1
        out.append((c, al, be))
    S = lambda k: list(np.nonzero(k)[0])
    for j in range(J+1):
        add(-1.0, [], D[j]-2*D[j+1]); add(-1.0, [s[j]], Y[j+1])
        add(-1.0, S(D[j])+S(Y[j])+S(Y[j+1]), Y[j+1]-Y[j]); add(-1.0, S(Y[j])+S(Y[j+1]), Y[j+1]+Y[j]-D[j])
        add(0.5, 2*S(Y[j]), 2*Y[j+1]-D[j]); add(0.5, 2*S(Y[j+1]), D[j]-2*Y[j])
    return out

for m in (1, 2, 3):
    N, J, D, Y, s, E = setup(m); data = (N, J, D, Y, s)
    MON = monomials(*data)
    # consistency of the monomial list with the literal formula
    vp = np.zeros(N+1); vm = np.zeros(N+1)
    vp[1:] = rng.normal(size=N)*0.8; vm[1:] = rng.normal(size=N)*0.8
    val, gp, gm = P_grad(vp, vm, range(1, N+1), data)
    lit = P_of_v(vp.astype(complex), vm.astype(complex), *data)
    # finite difference test of the gradient in a random direction
    dv, dw = rng.normal(size=N+1), rng.normal(size=N+1); dv[0] = dw[0] = 0; h = 1e-5
    fd = (P_of_v((vp+h*dv).astype(complex), (vm+h*dw).astype(complex), *data)-P_of_v((vp-h*dv).astype(complex), (vm-h*dw).astype(complex), *data)).real/(2*h)
    print("m=%d: P literal %.12g, from monomials %.12g; directional derivative %.10g vs %.10g" % (m, lit.real, val, fd, gp@dv+gm@dw))
    # invariance under phi_n -> phi_n + alpha + beta n + gamma n^2+ delta n^3
    n_ = np.arange(N+1); ph = 0.37+0.21*n_-0.013*n_**2+0.0007*n_**3.0
    z = (vp+1j*vm)*np.exp(1j*ph)
    print("      invariance under phases alpha+beta n+gamma n^2+delta n^3: %.2e" % abs(P_of_v(z.real.astype(complex), z.imag.astype(complex), *data)-lit))
    # gradient outside E at a point of h_E
    mask = np.zeros(N+1, bool); mask[E] = True
    vp2, vm2 = np.where(mask, vp, 0), np.where(mask, vm, 0)
    _, g1, g2 = P_grad(vp2, vm2, None, data)
    print("      max |grad P| in directions outside E at a point of h_E: %.1e (inside: %.2e)" % (max(np.abs(g1[~mask]).max(), np.abs(g2[~mask]).max()), max(np.abs(g1).max(), np.abs(g2).max())))

    # ----- parameters of the stress test: rho=1, kappa=1/6 so that the reference actions I^0 are 1 -----
    kappa = 1/6.; rho = 1.0; eps = 0.25
    rhoj = lambda j: max(2.0**-j, rho)
    J0 = np.zeros(N+1)
    for j in range(m+1): J0[np.nonzero(D[j])[0]] = 6*rhoj(j)
    for j in range(m+2): J0[np.nonzero(Y[j])[0]] = 6*rhoj(j)
    J0[s[m]] = rho
    trip = rng.choice(E, size=(40, 3)); coef = rng.normal(size=40)*0.05
    def V3(I): return np.sum(coef*I[trip[:, 0]]*I[trip[:, 1]]*I[trip[:, 2]])
    def dV3(I):
        g = np.zeros_like(I)
        for c, (a, b, d) in zip(coef, trip):
            g[a] += c*I[b]*I[d]; g[b] += c*I[a]*I[d]; g[d] += c*I[a]*I[b]
        return g
    # ----- reduced system, Hamiltonian (36.8) coded literally -----
    nd = 2*m+3
    def Jof(P):
        J = J0.astype(P.dtype).copy()
        for j in range(m+1): J = J + P[j]*D[j]
        for j in range(m+2): J = J + P[m+1+j]*Y[j]
        return J
    pS = lambda J, k: np.prod(J[np.nonzero(k)[0]])
    def UW(P):
        J = Jof(P)
        U = [eps/192*kappa**22*pS(J, D[j])*pS(J, D[j+1])**2 for j in range(m)] + [eps/192*kappa**7*rho*pS(J, Y[m+1])]
        W = [eps/192*kappa**38*pS(J, D[j])*pS(J, Y[j])**2*pS(J, Y[j+1])**2 for j in range(m+1)]
        return U, W, J
    def Hred(P, X):
        U, W, J = UW(P); U0, W0, Jz = UW(np.zeros(nd))
        d, y = X[:m+1], X[m+1:]
        e = [d[j]-2*d[j+1] for j in range(m)] + [y[m+1]]
        V = sum(U[j]*(1-np.cos(e[j])) for j in range(m+1)) + sum(W[j]*(1-np.cos(y[j+1]-y[j]))*(1-np.cos(y[j+1]+y[j]-d[j])) for j in range(m+1))
        h = 0.5*np.sum(P*P) - (V3(kappa*J)-V3(kappa*Jz))/(192*kappa**2) + sum(U[j]-U0[j]+W[j]-W0[j] for j in range(m+1))
        return h - V
    def rhs_red(t, w):
        P, X = w[:nd].astype(complex), w[nd:].astype(complex)
        gP = np.zeros(nd); gX = np.zeros(nd)
        for i in range(nd):
            Q = P.copy(); Q[i] += 1e-30j; gP[i] = Hred(Q, X).imag/1e-30
            Q = X.copy(); Q[i] += 1e-30j; gX[i] = Hred(P, Q).imag/1e-30
        return np.concatenate([-gX, gP])
    # ----- full system in the rotating frame -----
    def rhs_full(t, w):
        a, b = w[:N+1], w[N+1:]
        I = 0.5*(a*a+b*b)
        _, g1, g2 = P_grad(a, b, None, data)
        om = -6*I + dV3(I)
        dHa, dHb = om*a + eps*g1, om*b + eps*g2
        return np.concatenate([dHb, -dHa])          # (35.1)
    P0 = rng.normal(size=nd); P0 *= 0.6/np.linalg.norm(P0)
    th = np.where(mask, rng.uniform(-np.pi, np.pi, N+1), 0)
    X0 = np.array([D[j]@th for j in range(m+1)]+[Y[j]@th for j in range(m+2)])
    J_ = Jof(P0); I_ = kappa*J_
    w0 = np.concatenate([np.sqrt(2*np.maximum(I_, 0))*np.cos(th), np.sqrt(2*np.maximum(I_, 0))*np.sin(th)])
    sig1 = 6.0
    solr = solve_ivp(rhs_red, (0, sig1), np.concatenate([P0, X0]), method='DOP853', rtol=1e-12, atol=1e-13)
    solf = solve_ivp(rhs_full, (0, sig1/(192*kappa)), w0, method='DOP853', rtol=1e-12, atol=1e-13)
    PT, XT = solr.y[:nd, -1], solr.y[nd:, -1]
    a, b = solf.y[:N+1, -1], solf.y[N+1:, -1]
    IT = 0.5*(a*a+b*b); thT = np.arctan2(b, a)
    X_full = np.array([D[j]@thT for j in range(m+1)]+[Y[j]@thT for j in range(m+2)])
    errI = np.abs(IT-kappa*Jof(PT)).max()
    errX = np.abs(np.exp(1j*X_full)-np.exp(1j*XT)).max()
    print("      full flow vs reduced flow at sigma=%.1f: max|I-kappa J|=%.2e, max|e^{iX}-e^{iX'}|=%.2e ; |P(T)-P(0)|=%.3f, |X(T)-X(0)|=%.2f, energy drift %.1e, outside modes %.1e" % (
        sig1, errI, errX, np.linalg.norm(PT-P0), np.linalg.norm(XT-X0), Hred(PT, XT)-Hred(P0, X0), IT[~mask].max()))
    print("      H(0,0)=%.2e" % Hred(np.zeros(nd), np.zeros(nd)))
