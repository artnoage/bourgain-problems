"""Schottky groups in PSL_2(C) (d=2), infinity in the domain of discontinuity.  Floating point; evidence, no proof.
enumerate_orbit: all g != 1 with eta(g o') >= eta_min, rigorous pruning by nested discs (up to rounding)."""
import numpy as np
class Schottky:
    def __init__(s, pairs):
        # pairs: (A, R, B, R', theta): g(z) = B + R R' e^{i theta}/(z-A) maps the outside of D(A,R) to the inside of D(B,R')
        s.mats, s.target = [], []
        for A, R, B, Rp, th in pairs:
            q = R*Rp*np.exp(1j*th)
            M = np.array([[B, q-A*B], [1, -A]], complex)
            M = M/np.sqrt(np.linalg.det(M)+0j)
            s.mats += [M, np.linalg.inv(M)]
            s.target += [(B, Rp), (A, R)]
        s.mats = np.array(s.mats); s.c = np.array([t[0] for t in s.target], complex); s.r = np.array([t[1] for t in s.target], float)
        n = len(s.r)
        gap = min(abs(s.c[i]-s.c[j])-s.r[i]-s.r[j] for i in range(n) for j in range(i))
        assert gap > 0, gap
        s.gap = gap
    def discs(s, M, l):
        """disc M(target(l)), M array of matrices, l array of letters"""
        a, b, c, d = M[:, 0, 0], M[:, 0, 1], M[:, 1, 0], M[:, 1, 1]
        c0, r0 = s.c[l], s.r[l]
        den = np.abs(c*c0+d)**2-np.abs(c)**2*r0**2
        cen = ((a*c0+b)*np.conj(c*c0+d)-a*np.conj(c)*r0**2)/den
        return cen, r0/np.abs(den)
    def orbit(s, o1, eta_min, ball=None, o=None):
        """points g o', g != 1, with eta >= eta_min [in the ball (center, radius) of C if given]. Returns Z, eta, last matrices"""
        n = len(s.r); z1, h1 = o1
        assert all(abs(z1-s.c[i])**2+h1**2 > s.r[i]**2 for i in range(n))
        M = np.repeat(np.eye(2, dtype=complex)[None], n, 0); L = np.arange(n)
        Zs, Es, Ms = [], [], []
        while len(L):
            cen, rad = s.discs(M, L)
            ok = rad >= eta_min
            if ball: ok &= np.abs(cen-ball[0]) <= ball[1]+rad
            M, L = M[ok], L[ok]
            if not len(L): break
            G = M@s.mats[L]                                   # the element g = word
            a, b, c, d = G[:, 0, 0], G[:, 0, 1], G[:, 1, 0], G[:, 1, 1]
            den = np.abs(c*z1+d)**2+np.abs(c)**2*h1**2
            Z = ((a*z1+b)*np.conj(c*z1+d)+a*np.conj(c)*h1**2)/den; E = h1/den
            k = E >= eta_min
            if ball: k &= np.abs(Z-ball[0]) <= ball[1]
            Zs.append(Z[k]); Es.append(E[k]); Ms.append(G[k])
            m = len(L)
            M = np.repeat(G, n, 0); Lold = np.repeat(L, n); L = np.tile(np.arange(n), m)
            red = L != (Lold ^ 1)
            M, L = M[red], L[red]
        return np.concatenate(Zs), np.concatenate(Es), np.concatenate(Ms)
def coshd(P, Q):
    return (np.abs(P[0]-Q[0])**2+P[1]**2+Q[1]**2)/(2*P[1]*Q[1])
def act(M, P):
    z, h = P
    a, b, c, d = M[..., 0, 0], M[..., 0, 1], M[..., 1, 0], M[..., 1, 1]
    den = np.abs(c*z+d)**2+np.abs(c)**2*h**2
    return ((a*z+b)*np.conj(c*z+d)+a*np.conj(c)*h**2)/den, h/den
def example(gen, rad=0.97):
    w = np.exp(1j*np.pi/3)
    hexa = [2*w**k for k in range(6)]
    th = [0.3, 1.1, 2.0, 0.7]
    if gen == 2: C = [hexa[0], hexa[2], hexa[1], hexa[4]]
    if gen == 3: C = [hexa[0], hexa[2], hexa[1], hexa[4], hexa[3], hexa[5]]
    if gen == 4: C = [hexa[0], hexa[2], hexa[1], hexa[4], hexa[3], hexa[5], 0, 2*np.sqrt(3)*np.exp(1j*np.pi/6)]
    return Schottky([(C[2*i], rad*(1-0.01*i), C[2*i+1], rad*(1-0.013*i), th[i]) for i in range(gen)])
if __name__ == "__main__":
    o, o1 = (0.2+1.0j, 1.3), (-0.4+0.3j, 1.6)
    for gen in (2, 3, 4):
        S = example(gen)
        Xs = [30, 100, 300, 1000, 3000]
        # D >= h0/(2 eta) for every point, so eta >= h0/(2 X) contains all D <= X
        Z, E, M = S.orbit(o1, o[1]/(2*Xs[-1]))
        D = coshd(o, (Z, E))
        N = [int((D <= X).sum()) for X in Xs]
        sl = [np.log(N[i+1]/N[i])/np.log(Xs[i+1]/Xs[i]) for i in range(len(N)-1)]
        print("generators", gen, "gap %.3f" % S.gap, "N(X)", N, "slopes", np.round(sl, 3))
        # (6.1): D_{v g} = cosh d(v^{-1} o, g o')
        rng = np.random.default_rng(0)
        i, j = rng.integers(0, len(D), 2000), rng.integers(0, len(D), 2000)
        k = (E[i] > 1e-2) & (E[j] > 1e-2); i, j = i[k], j[k]
        w = act(np.linalg.inv(M[i]), o); g = (Z[j], E[j])
        lhs = coshd(o, act(M[i]@M[j], o1)); rhs = (np.abs(g[0]-w[0])**2+w[1]**2+g[1]**2)/(2*w[1]*g[1])
        print("   (6.1), largest relative error %.1e in %d cases" % (np.max(np.abs(lhs/rhs-1)), len(i)))
