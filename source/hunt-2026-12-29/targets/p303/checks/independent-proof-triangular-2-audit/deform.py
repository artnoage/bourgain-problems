"""Numerical implementation of the glued deformation Psi_s of Lemma 3.2 (with the Morse chart of the text), for a coin C near C_0:
 * checks p~ != 0 along the homotopies (real), (A), (B);
 * compares (1/4pi^2) int Psi_{s0}^*((N/p) db1 db2) with M(e^{i(vartheta(C)+tau)};C) computed on the undeformed torus."""
import numpy as np, sys
from crit import haar, coords, Phi, data, crit
from logcoef import adj3, Mz

class Coin:
    def __init__(s, C):
        s.C = C; s.rho, s.gam, s.phi, s.delta = data(C)
    def al(s, th, b):     # b[...,2] complex, returns alpha_j [...,3]
        b0 = -b[..., 0]-b[..., 1]
        return np.stack([b0, b[..., 0], b[..., 1]], -1)+s.gam-(th+s.phi)/2
    def pt(s, th, b): return np.sin((3*th+s.phi)/2)+(s.rho*np.sin(s.al(th, b))).sum(-1)
    def grad(s, th, b):
        c = s.rho*np.cos(s.al(th, b)); return np.stack([c[..., 1]-c[..., 0], c[..., 2]-c[..., 0]], -1)
    def dth(s, th, b): return 1.5*np.cos((3*th+s.phi)/2)-.5*(s.rho*np.cos(s.al(th, b))).sum(-1)
    def hess(s, th, b):
        q = -s.rho*np.sin(s.al(th, b)); H = np.empty(b.shape[:-1]+(2, 2), complex)
        H[..., 0, 0] = q[..., 1]+q[..., 0]; H[..., 1, 1] = q[..., 2]+q[..., 0]; H[..., 0, 1] = H[..., 1, 0] = q[..., 0]; return H
    def bc(s, th, b0):    # critical point beta^c(theta), complex Newton
        b = np.array(b0, complex)
        for _ in range(50): b = b-np.linalg.solve(s.hess(th, b), s.grad(th, b))
        return b
    def vth(s, th0, b0):  # vartheta(C): v(theta)=0
        th = th0; b = np.array(b0, complex)
        for _ in range(50):
            b = s.bc(th, b); th = th-(s.pt(th, b)/s.dth(th, b))
        return th, b
    def integrand(s, th, b):   # N/p
        e = np.exp(1j*np.stack([-b[..., 0]-b[..., 1], b[..., 0], b[..., 1]], -1))
        X = np.eye(3)-np.exp(1j*th)*e[..., :, None]*s.C
        A = adj3(X); p = (X[..., 0, :]*A[..., :, 0]).sum(-1); return A/p[..., None, None]

def msqrt2(L):            # principal square root of 2x2 matrices near identity
    d = np.sqrt(L[..., 0, 0]*L[..., 1, 1]-L[..., 0, 1]*L[..., 1, 0]); t = np.sqrt(L[..., 0, 0]+L[..., 1, 1]+2*d)
    return (L+d[..., None, None]*np.eye(2))/t[..., None, None]
def kj(al, x):            # [sin(al+x)-sin al-x cos al]/x^2
    x = np.asarray(x, complex); small = abs(x) < 1e-2
    xs = np.where(small, 1, x)
    big = (np.sin(al+x)-np.sin(al)-x*np.cos(al))/xs**2
    ser = -np.sin(al)/2-np.cos(al)*x/6+np.sin(al)*x**2/24+np.cos(al)*x**3/120-np.sin(al)*x**4/720-np.cos(al)*x**5/5040
    return np.where(small, ser, big)

class Chart:
    """B(t;tau,C) of the text for the coin 'co', linear part fixed by the base coin"""
    def __init__(s, base, co, th1, bstar):
        s.co = co; H0 = base.hess(th1, np.array(bstar, complex)).real; s.vst = float(base.dth(th1, np.array(bstar)).real)
        s.K0 = H0/2/s.vst; w, Q = np.linalg.eigh(s.K0); s.eps = np.sign(w); s.Ad = np.diag(np.sqrt(abs(w)))@Q.T   # K0 = Ad^T diag(eps) Ad
        if np.linalg.det(s.Ad) < 0: s.Ad = np.diag([-1, 1])@s.Ad; 
        # after reflection of t_1, K0 = Ad^T diag(eps) Ad still
        assert np.allclose(s.Ad.T@np.diag(s.eps)@s.Ad, s.K0)
        s.thC, s.bC = co.vth(th1, bstar)
    def setup(s, tau):
        th = s.thC+tau; b = s.co.bc(th, s.bC); v = s.co.pt(th, b)
        v1 = v/tau if abs(tau) > 1e-9 else s.co.dth(th, b)
        al = s.co.al(th, b); return th, b, v1, al
    def tmap(s, xi, v1, al):
        x = np.stack([-xi[..., 0]-xi[..., 1], xi[..., 0], xi[..., 1]], -1); k = s.co.rho*kj(al, x)/v1
        K = np.empty(xi.shape[:-1]+(2, 2), complex); K[..., 0, 0] = k[..., 1]+k[..., 0]; K[..., 1, 1] = k[..., 2]+k[..., 0]; K[..., 0, 1] = K[..., 1, 0] = k[..., 0]
        L = np.linalg.solve(np.broadcast_to(s.K0, K.shape), K); R = msqrt2(L)
        return np.einsum('ij,...jk,...k->...i', s.Ad, R, xi)
    def B(s, t, tau):
        th, b, v1, al = s.setup(tau); Ai = np.linalg.inv(s.Ad); xi = np.einsum('ij,...j->...i', Ai, t.astype(complex))
        for _ in range(60):
            r = t-s.tmap(xi, v1, al); xi = xi+np.einsum('ij,...j->...i', Ai, r)*.9
            if abs(r).max() < 1e-13: break
        s.res = abs(t-s.tmap(xi, v1, al)).max()
        return b+xi

def bump(x):              # smooth step: 1 for x<=0, 0 for x>=1
    f = lambda u: np.where(u > 0, np.exp(-1/np.maximum(u, 1e-12)), 0.)
    return f(1-x)/(f(1-x)+f(x))

def run(seed, want_def, N=360, r1=None, s0=.08, dC=2e-3, Ndirect=1500, verbose=True):
    rng = np.random.default_rng(seed)
    while True:
        C0 = haar(rng); Z = crit(C0); Z = Z[~np.isnan(Z[:, 0])]; om = np.sort(Z[:, 7])
        gap = np.diff(np.append(om, om[0]+2*np.pi)).min()
        sel = [z for z in Z if (z[6] > .1) == want_def and abs(z[6]) > .1 and abs(z[4]-z[0]) > .3]
        if gap > .1 and sel: break
    z = sel[0]; base = Coin(C0); Om = z[7]; th1 = (-2*Om-base.phi)/3
    bstar = np.angle(z[0]+1j*z[1:4])-base.gam+(th1+base.phi)/2; bstar = bstar[1:]
    assert abs(base.pt(th1, bstar)) < 1e-9 and abs(base.grad(th1, bstar)).max() < 1e-9
    G = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); G = (G+G.conj().T)/2; G /= np.linalg.norm(G)
    w, Q = np.linalg.eigh(G); C = C0@(Q*np.exp(1j*dC*w))@Q.conj().T; co = Coin(C)
    # same branch of phi
    co.phi += 2*np.pi*np.round((base.phi-co.phi)/2/np.pi); co.gam += 2*np.pi*np.round((base.gam-co.gam)/2/np.pi)
    ch0 = Chart(base, base, th1, bstar); ch = Chart(base, co, th1, bstar)
    # grid on the torus, centred at beta*
    g = 2*np.pi*(np.arange(N)/N-.5); X = np.stack(np.meshgrid(g, g, indexing='ij'), -1); bet = bstar+X
    # chart t(beta) at (0,C0): t = tmap(beta-beta*); valid near beta*; choose r1
    _, b_, v1_, al_ = ch0.setup(0.0)
    near = np.sqrt((X**2).sum(-1)) < 1.6
    T = np.full(X.shape, 9.); T[near] = ch0.tmap(X[near], v1_, al_).real
    # monotone region: take r1 as large as the chart is injective (Jacobian>0) and c has the sign of v*
    c = base.dth(th1, bet)
    if r1 is None: r1 = .8*np.linalg.svd(ch0.Ad)[1].min()
    tn = np.sqrt((T**2).sum(-1)); inV = near & (tn < r1)
    # connected & within the 'near' disc?
    assert not (inV & (np.sqrt((X**2).sum(-1)) > 1.4)).any(), "r1 too large"
    assert (np.sign(c[inV]) == np.sign(ch0.vst)).all(), "c changes sign on V"
    chi = np.where(inV, bump((tn-r1/3)/(r1/3)), 0.); chi1 = np.where(inV, bump((tn-2*r1/3)/(r1/3*.95)), 0.)
    grad = base.grad(th1, bet); Xg = c[..., None]*grad
    # X_loc: vector (eps t) in the chart -> d beta = (d t/d beta)^{-1} (eps t)
    Xl = np.zeros_like(Xg)
    h = 1e-5; idx = np.nonzero(inV)
    J = np.empty((len(idx[0]), 2, 2))
    for m in range(2):
        d = np.zeros(2); d[m] = h
        J[:, :, m] = ((ch0.tmap(X[idx]+d, v1_, al_)-ch0.tmap(X[idx]-d, v1_, al_))/2/h).real
    assert np.linalg.det(J).min() > 0
    Xl[idx] = np.linalg.solve(J, (ch0.eps*T[idx])[..., None])[..., 0]
    XX = chi1[..., None]*Xl+(1-chi1[..., None])*Xg
    dpX = (grad*XX).sum(-1)
    supp = np.nonzero(chi > 0)
    def Psi(s, tau, chart):
        P = (1-chi[..., None])*(bet+1j*s*XX)
        t = T[supp]; Tst = (1+1j*ch0.eps*s)*t
        P[supp] += chi[supp][:, None]*chart.B(Tst, tau)
        return P
    # Psi_0(.;0,C0)=id
    e0 = abs(Psi(0., 0.0, ch0)-bet).max()
    out = []
    sgn = np.sign(ch0.vst)
    for tau in (.004+.002j, -.004+.002j, .0005+.004j, .006+.0004j, -.006+.0004j):
        th = ch.thC+tau
        # real homotopy
        mR = min(abs(co.pt(th, bet+k*(Psi(0., tau.real, ch)-bet))).min() for k in np.linspace(0, 1, 5))
        mA = min(abs(co.pt(th, Psi(0., tau.real+1j*k*tau.imag, ch))).min() for k in np.linspace(0, 1, 6))
        mB = min(abs(co.pt(th, Psi(s, tau, ch))).min() for s in np.linspace(0, s0, 9))
        # integral over the deformed torus, spectral derivative for the Jacobian (Psi-beta periodic)
        P = Psi(s0, tau, ch); D = P-bet; k = np.fft.fftfreq(N, 1/N)
        D1 = np.fft.ifft(1j*k[:, None, None]*np.fft.fft(D, axis=0), axis=0); D2 = np.fft.ifft(1j*k[None, :, None]*np.fft.fft(D, axis=1), axis=1)
        jac = (1+D1[..., 0])*(1+D2[..., 1])-D1[..., 1]*D2[..., 0]
        Md = (co.integrand(th, P)*jac[..., None, None]).mean((0, 1))
        Mt = Mz(C, th, min(int(30/tau.imag), 14000)) if tau.imag > .001 else None
        out.append((tau, mR, mA, mB, None if Mt is None else np.linalg.norm(Md-Mt), np.linalg.norm(Md)))
    if verbose:
        print("seed", seed, "definite" if want_def else "saddle", "e2=%.3f v*=%.3f r1=%.2f s0=%.2f |C-C0|=%.1e vartheta(C)-theta1=%.2e" % (z[6], ch0.vst, r1, s0, np.abs(C-C0).max(), (ch.thC-th1).real), "Psi_0(.;0,C0)=id err %.1e" % e0)
        for o in out: print("   tau=%s: min|p~| real %.2e, (A) %.2e, (B) %.2e ; |M_deformed-M_direct| = %s  (|M|=%.2f)" % (o[0], o[1], o[2], o[3], "%.1e" % o[4] if o[4] is not None else "--", o[5]))
        # (B) at (tau,C)=(0,C0), outside t<r1/3
        m0 = abs(base.pt(th1, Psi(s0, 0.0, ch0)))[tn >= r1/3].min(); print("   (0,C0), s=s0, |t|>=r1/3: min|p~| = %.2e" % m0)
        # (3.4)
        Zz = abs(base.pt(th1, bet)) < 2e-2; far = tn > r1/20
        print("   c*dp~(X) on a neighbourhood of Z_1 minus beta*: min %.2e" % (c*dpX)[Zz & far].min())
if __name__ == "__main__":
    for seed in (1, 2): run(seed, True)
    for seed in (3, 4): run(seed, False)
