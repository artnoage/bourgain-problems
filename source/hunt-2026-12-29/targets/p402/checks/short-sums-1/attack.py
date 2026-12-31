"""Attempt to break Theorem S numerically.  Cells C=Z(T^-kappa) of a Schottky group, nu = measure on points w_l, one in each window of
length ~T^-kappa of a Cantor set.  We maximise  | sum_a mu(I_a) alpha_a sum_l nu_l beta_l exp(iT log|z_a-w_l|) |  over
 (0) alpha, beta;  (1) alpha, beta and z_a in its window;  (2) alpha, beta, z_a and w_l in their windows,
by alternating maximisation with several random starts.  Lower bounds for the supremum; evidence only."""
import numpy as np, sys
from schottky import G1, G2, Schottky
rng = np.random.default_rng(11)

def best_in_window(centre, h, T, pts, coef, K, im=None):
    """maximise |sum coef_l exp(iT log|z-pts_l|)| over z in [centre-h/2,centre+h/2] by a random sample of size K + local refinement"""
    z = centre+h*(rng.random(K)-0.5)
    best = -1; zb = centre
    for z0 in np.array_split(z, max(1, K*len(pts)//4000000)):
        D = z0[:, None]-pts.real[None, :]
        ph = 0.5*T*np.log(D*D+pts.imag[None, :]**2)
        v = np.abs(np.exp(1j*ph)@coef); i = v.argmax()
        if v[i] > best: best = v[i]; zb = z0[i]
    st = 1.0/T
    for _ in range(12):
        zz = np.clip(zb+st*np.linspace(-1, 1, 9), centre-h/2, centre+h/2)
        D = zz[:, None]-pts.real[None, :]; v = np.abs(np.exp(0.5j*T*np.log(D*D+pts.imag[None, :]**2))@coef); i = v.argmax()
        if v[i] > best: best = v[i]; zb = zz[i]
        st *= 0.5
    return zb

def attack(zc, hz, mu, wc, hw, nu, T, mode, starts, iters, K):
    out = 0
    for s in range(starts):
        z = zc+hz*(rng.random(len(zc))-0.5)*(mode >= 1); w = wc+hw*(rng.random(len(wc))-0.5)*(mode >= 2)
        be = np.exp(2j*np.pi*rng.random(len(w))); last = 0
        E = lambda z, w: np.exp(0.5j*T*np.log((z[:, None]-w.real[None, :])**2+w.imag[None, :]**2))
        for it in range(iters):
            if mode >= 1:
                z = np.array([best_in_window(zc[a], hz[a], T, w, nu*be, K) for a in range(len(z))])
            M = E(z, w); v = M@(nu*be); al = np.exp(-1j*np.angle(v))
            if mode >= 2:
                w = np.array([best_in_window(wc[l].real, hw[l], T, z+0j, mu*al, K)+0j for l in range(len(w))]); M = E(z, w)
            u = (mu*al)@M; be = np.exp(-1j*np.angle(u)); val = (nu*np.abs(u)).sum()
            if val < last*(1+1e-4): break
            last = val
        out = max(out, last, val)
    return out

def setup(G, tau, a_z, a_w):
    """z-cells: cells of Z(tau) with first letter in a_z; w-cells: those with first letter in a_w (distance is then bounded below)"""
    Z = G.Z(tau); zc = []; hz = []; mu = []; wc = []; hw = []; nu = []
    for c in Z:
        m = G.mu_cell(c)[1].sum(); ce = (c[3]+c[4])/2; h = c[4]-c[3]
        if c[0][0] in a_z: zc.append(ce); hz.append(h); mu.append(m)
        if c[0][0] in a_w: wc.append(ce); hw.append(h); nu.append(m)
    zc, hz, mu, wc, hw, nu = map(np.array, (zc, hz, mu, wc, hw, nu))
    return zc, hz, mu/mu.sum(), wc+0j, hw, nu/nu.sum()

if __name__ == '__main__':
    G = {'G1': G1, 'G2': G2}[sys.argv[1]]; ka = float(sys.argv[2]); Ts = [float(x) for x in sys.argv[3].split(',')]
    print('# group %s delta=%.4f kappa=%g ; window = the whole cell (length <= T^-kappa)' % (sys.argv[1], G.delta, ka))
    res = []
    for T in Ts:
        zc, hz, mu, wc, hw, nu = setup(G, T**-ka, (0, 1), (2, 3))
        K = int(min(60000, max(200, 6*T**(1-ka))))
        s0 = attack(zc, hz, mu, wc, hw, nu, T, 0, 12, 60, K)
        M = np.sqrt(mu)[:, None]*np.exp(1j*T*np.log(np.abs(zc[:, None]-wc[None, :])))*np.sqrt(nu)[None, :]
        op = np.linalg.norm(M, 2)
        s1 = attack(zc, hz, mu, wc, hw, nu, T, 1, 3, 12, K)
        s2 = attack(zc, hz, mu, wc, hw, nu, T, 2, 3, 12, K)
        # reference: one atom / one cell
        ref = max(nu.max(), mu.max())
        res.append((T, s0, s1, s2, op))
        print('T=%.0e cells=%d points=%d K=%d | adapted alpha,beta: %.4f (op.norm %.4f) | +z: %.4f | +z,w: %.4f | max atom %.4f | sqrt(logT/N)=%.3f' % (T, len(zc), len(wc), K, s0, op, s1, s2, ref, np.sqrt(np.log(T)/len(wc))), flush=True)
    r = np.array(res); lt = np.log(r[:, 0])
    print('# slopes in T: alpha,beta %.3f ; +z %.3f ; +z,w %.3f ; op.norm %.3f ; kappa*delta=%.3f' % tuple([np.polyfit(lt, np.log(r[:, i]), 1)[0] for i in (1, 2, 3, 4)]+[ka*G.delta]))
