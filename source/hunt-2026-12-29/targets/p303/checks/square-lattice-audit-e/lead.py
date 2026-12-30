"""Leading term of (4.4) on a real coin.  S_ij(eps) from own period integrals (double precision), a at C_3 from M(z) near the A_3^- level, kappa_0 from the Hessian.
Prediction: 2 pi Y/lambda^6 -> |kappa_0|^{-2} sum_{i,j<=1} <A_i,A_j>_S f_i^* f_j.   usage: lead.py seed eps"""
import sys, cmath, math
import numpy as np, mpmath as mp
import sixfold as S
from flint import acb, arb
from subm import line
def periods(sig, eps, phi, n=600):
    """X_0,X_1,X_2 = periods of y^j dy/w, y=1+t, w^2=sigma+eps t-4t^3-t^4, over the cycle continued from the real line"""
    r = np.roots([-1, -4, 0, eps, sig]); r = sorted(r, key=abs); sm = r[:3]; far = r[3]
    want = [cmath.exp(1j*(phi/3+a)) for a in (0, 2*math.pi/3, -2*math.pi/3)]; R = (abs(sig)/4)**(1/3); c = sum(sm)/3
    pick = [min(sm, key=lambda x: abs((x-c)/R-q)) for q in want]; assert len(set(pick)) == 3
    r1, r2, r3 = pick; m = (r1+r2)/2; d = (r1-r2)/2; v = 2*np.pi*(np.arange(n)+0.5)/n; u0 = 0.55; z = u0+1j*v; t = m+d*np.cosh(z)
    q = (t-r3)*(t-far); s2 = np.sqrt(q); s0 = np.sqrt((m-r3)*(m-far))
    s2 = np.where((s2/s0).real < 0, -s2, s2); w = 1j*d*np.sinh(z)*s2; dt = d*np.sinh(z)*1j*2*np.pi/n
    X = [np.sum((1+t)**j*dt/w) for j in range(3)]
    ref = abs(sig)**(-1/6)*cmath.exp(-1j*math.pi/6-1j*phi/6); sg = 1 if (X[0]/ref).real > 0 else -1
    return [sg*x for x in X]
def Sij(eps, r=0.3, N=720):
    js = np.arange(-N//2, N//2); G = []
    for j in js:
        phi = 12*math.pi*j/N; X0, X1, X2 = periods(r*cmath.exp(1j*phi), eps, phi); J0, J1, J2 = X0, X1-math.pi, X2; J3 = 3*J1+(eps-8)/4*J0
        G.append([1/J0, J1/J0, J2-J1*J1/J0, J3-J1*J2/J0, J2/J0])
    G = np.array(G); c = {n: (G*np.exp(-2j*np.pi*n*js/N)[:, None]).mean(0) for n in range(-90, 91)}
    out = np.zeros((5, 5), complex)
    for n in range(-84, 79): out += r*(1-cmath.exp(1j*math.pi*n/3))*np.outer(c[-6-n].conj(), c[n])
    return out                                  # index 0..3: g_0..g_3, 4: r
def data(F):
    """phi, psi, chi, kappa_0, a at C_3"""
    C = F.C3; Cf = S.m2f(C); phi = F.phi; dk = F.dk; nn = mp.sqrt(dk[0]**2+dk[1]**2); per = [-dk[1]/nn, dk[0]/nn]; l2 = line(C, phi, per)[1]; Jac = nn/mp.sqrt(l2); k0 = mp.mpc(0, 1)*Jac/(4*mp.pi)
    def M(s): return mp.matrix([[S.f2m(x) for x in row] for row in (lambda m: [m[0:4], m[4:8], m[8:12], m[12:16]])(S.simple(Cf, (S.I*S.A(mp.mpc(0, s))).exp(), 14000))])
    s = mp.mpf('2e-8'); M1 = M(s); M2 = M(16*s); return phi, F.psi, F.chi, k0, 2*M1-M2, M1
if __name__ == '__main__':
    seed = int(sys.argv[1]); eps = float(sys.argv[2]); F = S.Family(seed); phi, psi, chi, k0, a, M1 = data(F)
    toN = lambda m: np.array([[complex(m[i, j]) for j in range(m.cols)] for i in range(m.rows)])
    ph, ps, ch, a = toN(phi)[:, 0], toN(psi)[:, 0], toN(chi)[:, 0], toN(a); k0 = complex(k0); P = np.eye(4)-np.outer(ph, ph.conj()); U, sv, Vh = np.linalg.svd(P); E = U[:, :3]
    d0 = E.conj().T@a@E; ga = E.conj().T@a@ph; be = ph.conj()@a@E; di = np.linalg.inv(d0); print('Re delta_0 >= 1/2: smallest eigenvalue of its Hermitian part', np.linalg.eigvalsh((d0+d0.conj().T)/2)[0])
    xi0 = ph-E@(di@ga); nu = k0*E@(di@(E.conj().T@ps)); eta = ph.conj()-(be@di)@E.conj().T; mu = k0*((ps.conj()@E)@di)@E.conj().T; chh = k0*((ch.conj()@E)@di)@E.conj().T
    print('<xi_0,nu> (must be 0 by parity):', abs(np.vdot(xi0, nu)), ' |nu|^2', np.vdot(nu, nu).real, 'kappa_0', k0)
    Sm = Sij(eps); print('S(eps)/eps^3: S_02 %.8g  S_12 %.8g  S_22 %.8g  S_03 %.8g  S_33 %.8g' % tuple(x.real/eps**3 for x in (Sm[0, 2], Sm[1, 2], Sm[2, 2], Sm[0, 3], Sm[3, 3])), ' |S_00|,|S_01|,|S_11|,|S_0r|,|S_rr| /eps^3: %.1e %.1e %.1e %.1e %.1e' % tuple(abs(x)/eps**3 for x in (Sm[0, 0], Sm[0, 1], Sm[1, 1], Sm[0, 4], Sm[4, 4])), ' S_12+pi S_02: %.1e' % (abs(Sm[1, 2]+math.pi*Sm[0, 2])/eps**3))
    # A_0=g_0 xi_0-g_1 nu, A_1=-g_1 xi_0-g_2 nu, A_2=-r xi_0-g_3 nu
    co = [[(0, 1, xi0), (1, -1, nu)], [(1, -1, xi0), (2, -1, nu)], [(4, -1, xi0), (3, -1, nu)]]
    G = np.array([[sum(ca*cb*Sm[i, j]*np.vdot(va, vb) for i, ca, va in co[p] for j, cb, vb in co[q]) for q in range(3)] for p in range(3)]); f = [eta, mu, chh]
    Y0 = sum(G[p, q]*np.outer(f[p].conj(), f[q]) for p in range(2) for q in range(2))/abs(k0)**2; ev = np.linalg.eigvalsh((Y0+Y0.conj().T)/2); print('prediction for lim 2 pi Y/lambda^6: eigenvalues', ev, ' norm', np.linalg.norm(Y0))
    np.save('out/lead_s%d_e%s.npy' % (seed, sys.argv[2]), Y0)
    # third eigenvalue: det_3 / det_2
    g3 = np.linalg.det(G)/np.linalg.det(G[:2, :2]); B = np.array(f); Gr = B@B.conj().T; print('prediction for lim 2 pi (third eigenvalue)/lambda^8:', (g3*np.linalg.det(Gr)/np.linalg.det(Gr[:2, :2])/abs(k0)**2).real)
