"""Item (e)/(h), test with the differential equation itself (no reduced energy), version 4 = version 3 with
 * two half windows glued at q=pi(l+1/2), exact (complex step) Jacobian          (version 3: 'no connecting orbit found' even in the
   control case; reason: phase condition at the far end of the window, scaled 1e-9, and finite-difference Jacobian),
 * varsigma=1e-3 besides 0.05, because 0.05 violates (10.17) in this model: mu*vs*|dA_b/dp|^2 = 1.4, not small.
Crossing l is a connecting orbit from Pi_l with asymptotic momentum R e(th_{l-1}) to Pi_{l+1} with asymptotic direction th_l; between the
windows Q=0, q=pi j, p_U=const, X'=p_U hold exactly; the angles th_l follow from the gluing conditions
      X_{l+1}°+xi_{l+1}(start) - X_l° - xi_l(end)  parallel to  e(th_l).
The union is ONE orbit on H=E through all crossings, without corner (error of the projected boundary conditions exp(-2*W20)).
Predictions fixed before the run (picture of 10.9):
 (1) R(e_{l-1}-e_l)_b + vs sqrt(mu/10) A_b kap_b sin psi_b = 0 at the crossings, relative error O(mu+vs+kap R/rate+mu vs |dA|^2),
 (2) p_U turns with the lattice directions,   (3) force ratio > 1: no orbit inside the gates |psi_b|<=1.
 (4) Lemma 10.7(c): d(g,g')-R l'-S_e^+(g)-S_e^-(g') -> 0 as l' -> infinity."""
import numpy as np, sys
from scipy.integrate import solve_bvp
import full_orbit_chain_v3 as F
P, R = F.P, F.R
XG, WG = np.polynomial.legendre.leggauss(8)
def fjac(Y, h=1e-30):
    n, m = Y.shape; out = np.zeros((n, n, m))
    for j in range(n):
        Z = Y.astype(complex); Z[j] += 1j*h; out[:, j, :] = F.field(Z).imag/h
    return out
e_ = lambda t: np.array([np.cos(t), np.sin(t)])
def action(s, W, off):
    gr = s.x; mid = .5*(gr[1:]+gr[:-1])[:, None]; h = .5*np.diff(gr)[:, None]; nodes = (mid+h*XG).ravel(); ww = (h*WG).ravel(); Y = s.sol(nodes)[off:off+8]; f = F.field(Y)*W
    return np.dot(ww, Y[4]*f[0]+Y[5]*f[1]+Y[6]*f[2]+Y[7]*f[3])
def mid(thi, tho, psi=(0., 0.), tol=1e-10, W20=16.):
    W = W20/F.rate(); t = np.linspace(0, 1, 161); ei, eo = e_(thi), e_(tho); Z = np.zeros((16, t.size))
    for h, s, e in ((0, -W+W*t, ei), (8, W*t, eo)):
        a = 2*np.arctan(np.exp(F.rate()*s)); Z[h+1] = s*R*e[0]+psi[0]/P.k1; Z[h+2] = s*R*e[1]+psi[1]/P.k2; Z[h+3] = a; Z[h+7] = np.sqrt(P.mu/10)*np.sin(a); Z[h+5] = R*e[0]; Z[h+6] = R*e[1]
    fun = lambda tt, Y: np.vstack([W*F.field(Y[:8]), W*F.field(Y[8:])])
    def jac(tt, Y): J = np.zeros((16, 16, Y.shape[1])); J[:8, :8] = W*fjac(Y[:8]); J[8:, 8:] = W*fjac(Y[8:]); return J
    def bc(ya, yb):
        za, zc, zd, zb = ya[:8], yb[:8], ya[8:], yb[8:]; cQ, cq = F.rates(za); r = [za[4]-cQ*za[0], za[7]-cq*za[3], za[5]-R*ei[0], za[6]-R*ei[1]]
        cQ, cq = F.rates(zb); return np.array(r+[zb[4]+cQ*zb[0], zb[7]+cq*(zb[3]-np.pi), zb[5]*eo[1]-zb[6]*eo[0]]+list(zc-zd)+[zc[3]-np.pi/2])
    s = solve_bvp(fun, bc, t, Z, fun_jac=jac, tol=tol, max_nodes=40000)
    if s.status: return None
    q = np.concatenate([s.y[3], s.y[11]])
    return dict(z0=s.y[:8, 0], z1=s.y[8:, -1], psi=(P.k1*s.y[9, 0], P.k2*s.y[10, 0]), Q=s.y[8, 0], mono=bool(np.all(np.diff(q[np.concatenate([[True], np.diff(q) != 0])]) > 0)),
                Herr=max(np.max(np.abs(F.H(s.y[:8])-R*R/2)), np.max(np.abs(F.H(s.y[8:])-R*R/2))), act=action(s, W, 0)+action(s, W, 8), res=np.max(s.rms_residuals))
def half(sign, th, g, tol=1e-10, W20=16.):
    """sign +1: from g=(Q,xi1,xi2) at q=pi/2 to Pi_1 with asymptotic momentum R e(th); sign -1: from Pi_0 to g"""
    W = W20/F.rate(); t = np.linspace(0, 1, 161); e = e_(th); s = W*t if sign > 0 else -W+W*t; a = 2*np.arctan(np.exp(F.rate()*s)); Z = np.zeros((8, t.size))
    Z[0] = g[0]*np.exp(-np.sqrt(8*P.w0)*np.abs(s)); Z[1] = g[1]+s*R*e[0]; Z[2] = g[2]+s*R*e[1]; Z[3] = a; Z[7] = np.sqrt(P.mu/10)*np.sin(a); Z[5] = R*e[0]; Z[6] = R*e[1]
    def bc(ya, yb):
        zg, zi = (ya, yb) if sign > 0 else (yb, ya); cQ, cq = F.rates(zi)
        return np.array([zg[0]-g[0], zg[1]-g[1], zg[2]-g[2], zg[3]-np.pi/2, zi[4]+sign*cQ*zi[0], zi[7]+cq*(zi[3]-np.pi) if sign > 0 else zi[7]-cq*zi[3], zi[5]-R*e[0], zi[6]-R*e[1]])
    s_ = solve_bvp(lambda tt, Y: W*F.field(Y), bc, t, Z, fun_jac=lambda tt, Y: W*fjac(Y), tol=tol, max_nodes=40000)
    if s_.status: return None
    y = s_.y; act = action(s_, W, 0); dX = y[1:3, -1]-y[1:3, 0]
    return dict(z0=y[:, 0], z1=y[:, -1], Herr=np.max(np.abs(F.H(y)-R*R/2)), act=act, exc=act-R*np.dot(e, dX), res=np.max(s_.rms_residuals))
def chain(steps, name, itmax=12):
    D = np.array([(2*np.pi/P.k1*a, 2*np.pi/P.k2*b) for a, b in steps]); N = len(D); th = np.arctan2(D[:, 1], D[:, 0]); lat = th.copy(); O = (0., 0., 0.)
    rat = np.array([F.ratio(e_(th[l-1]), e_(th[l])) for l in range(1, N)]); psi = np.arcsin(np.clip(rat, -.95, .95))
    print(f"{name}: N={N} gaps, lattice angles {lat[0]:.7f} -> {lat[-1]:.7f}, force ratios up to {np.max(np.abs(rat)):.3f}", flush=True)
    for it in range(itmax):
        w = [half(1, th[0], O)]+[mid(th[l-1], th[l], psi[l-1]) for l in range(1, N)]+[half(-1, th[-1], O)]
        if any(x is None for x in w): print(f"   iteration {it}: solver found no connecting orbit at crossing(s) {[i for i,x in enumerate(w) if x is None]}", flush=True); return None
        new = np.array([np.arctan2(*(D[l]+w[l+1]['z0'][1:3]-w[l]['z1'][1:3])[::-1]) for l in range(N)]); ch = np.max(np.abs(new-th)); th = new; psi = [x['psi'] for x in w[1:-1]]
        if ch < 1e-13: break
    psi = np.array(psi); rat = np.array([F.ratio(e_(th[l-1]), e_(th[l])) for l in range(1, N)]); pr = np.arcsin(np.clip(rat, -1, 1))
    for l in range(N-1):
        if N <= 7 or l in (0, N//2, N-2): print(f"   crossing {l+1}: psi=({psi[l,0]:+.5f},{psi[l,1]:+.5f}) predicted ({pr[l,0]:+.5f},{pr[l,1]:+.5f})  Q={w[l+1]['Q']:+.1e}  q increasing: {w[l+1]['mono']}")
    pm = max(max(abs(np.hypot(*x['z1'][5:7])-R) for x in w[:-1]), max(abs(np.hypot(*x['z0'][5:7])-R) for x in w[1:]))
    print(f"   gluing iterations {it+1} (last change {ch:.0e}); max|psi|={np.max(np.abs(psi)):.4f}, inside |psi|<1/2: {bool(np.max(np.abs(psi))<.5)}; max|psi-pred|={np.max(np.abs(psi-pr)):.1e}; direction of p_U {th[0]:.7f} -> {th[-1]:.7f} (minus lattice angle <= {np.max(np.abs(th-lat)):.0e}); |H-E|<={max(x['Herr'] for x in w):.0e}, ||p_U|-R| in gaps <={pm:.0e}, residual<={max(x['res'] for x in w):.0e}", flush=True)
    return th, w
def info(): print(f"--- model: mu={P.mu}, varsigma={P.vs}, kap=({P.k1},{P.k2}); rates: pendulum {F.rate():.3f}, phases {R*P.k1:.4f},{R*P.k2:.4f}; mu*vs*|dA/dp|^2 about {P.mu*P.vs*38**2:.3f}", flush=True)
if __name__ == '__main__':
    P.vs = 1e-3; info(); b = 36000
    chain([(b, 3*b)]*4, 'control, constant direction')
    chain([(b, 3*b+j) for j in range(6)], 'slow turning')
    chain([(b, 3*b+4*j) for j in range(6)], 'faster')
    chain([(b, 3*b+6*j) for j in range(6)], 'still faster')
    chain([(b, 3*b+4*j) for j in range(21)], 'longer chain')
    chain([(b, 3*b+20*j) for j in range(5)], 'force ratio above 1')
    P.vs = 0.05; info(); b = 900
    chain([(b, 3*b+j) for j in range(6)], 'coupling too strong for (10.17), slow turning')
    P.vs = 1e-3; info(); print("Lemma 10.7(c): g=(Q0,X0), g'=(Q1,X1) with phases away from pi; value of d(g,g')-R l'-S_e^+(g)-S_e^-(g')")
    g, g1 = (1e-3, 0.4/P.k1, -0.3/P.k2), (-2e-3, -0.7/P.k1, 0.5/P.k2); al = 0.65; e = e_(al); Sp, Sm = half(1, al, g), half(-1, al, g1); print(f"   S_e^+(g)={Sp['exc']:.12f}, S_e^-(g')={Sm['exc']:.12f}, unit vs*sqrt(mu)={P.vs*np.sqrt(P.mu):.2e}")
    for l_ in (3e2, 1e3, 1e4, 1e5):
        th = al
        for _ in range(8):
            a, c = half(1, th, g), half(-1, th, g1); gap = l_*e-(a['z1'][1:3]-a['z0'][1:3])-(c['z1'][1:3]-c['z0'][1:3]); th = np.arctan2(gap[1], gap[0])
        d = a['act']+c['act']+R*np.hypot(*gap); print(f"   l'={l_:.0e}: {d-R*l_-Sp['exc']-Sm['exc']:+.3e}   (times l': {(d-R*l_-Sp['exc']-Sm['exc'])*l_:+.3e})", flush=True)
