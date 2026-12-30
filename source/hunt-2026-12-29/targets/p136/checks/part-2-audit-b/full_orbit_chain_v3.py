"""Item (e)/(h), test with the differential equation itself (no reduced energy), version 3.
(Version 1: one collocation problem for the whole time, did not converge.  Version 2: all windows in one collocation problem; no result
 within 40 minutes, numerical Jacobian too expensive.)
Crossing number l is a connecting orbit from Pi_l with asymptotic momentum R e(th_{l-1}) to Pi_{l+1} with asymptotic direction th_l,
computed by collocation on a window +-W, W*rate=20, with projected boundary conditions (error exp(-40)).  Between the windows Q=0, q=pi j,
p_U=const, X'=p_U hold exactly.  The angles th_l are determined by the gluing conditions
      X_{l+1}°+xi_{l+1}(start) - X_l° - xi_l(end)  parallel to  e(th_l).
The union is then ONE orbit of the differential equation on H=E through all crossings, without corner.
Predictions fixed before the run (picture of 10.9):
 (1) phases psi_b=phi_b-phi_b° at the crossings from the balance of forces
        R(e_{l-1}-e_l)_b + vs sqrt(mu/10) A_b kap_b sin psi_b = 0      (relative error O(vs+mu+kap R/rate), about 5 percent),
 (2) p_U turns with the lattice directions (for vs=0 it is constant),
 (3) force ratio > 1: no such orbit inside the gates |psi_b|<=1."""
import numpy as np, sys
from scipy.integrate import solve_bvp
R = 1/16.; a1 = np.pi/4
class P: mu, vs, k1, k2, w0, k, y1, y2 = 0.02, 0.05, 0.05, 0.2, 0.05, 1.0, 0.5, -0.7
def A(pQ, p1, p2):
    b1 = (1+p1+0.5*pQ)/(1+R*np.cos(a1)); b2 = (p2+0.7*pQ)/(R*np.sin(a1))
    d1 = 4*b1**3/(1+R*np.cos(a1)); d2 = 2*b2/(R*np.sin(a1))
    return b1**4, b2**2, (0.5*d1, d1), (0.7*d2, d2)
def mPd(v): return (1-v*v)*(1-9*v*v)**3, -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
def field(z):
    """z=(Q,xi1,xi2,y,pQ,p1,p2,w), xi=X-X_l° (phases of X_l° are pi), y=q-pi l"""
    Q, X1, X2, q, pQ, p1, p2, v = z
    A1, A2, d1, d2 = A(pQ, p1, p2); b = 1+2*p1+pQ; w = P.w0*b*b
    f1, f2 = np.pi+P.k1*X1+P.y1*Q, np.pi+P.k2*X2+P.y2*Q; c1, c2, s1, s2 = np.cos(f1), np.cos(f2), np.sin(f1), np.sin(f2)
    mP, dm = mPd(v); S2 = np.sin(q)**2; L2 = np.sin(2*P.k*Q)**2; Psi = 1+P.vs*(A1*c1+A2*c2); m = P.mu*mP*S2*P.vs
    return np.array([pQ-m*(d1[0]*c1+d2[0]*c2)-2*P.w0*b*L2, p1-m*d1[1]*c1-4*P.w0*b*L2, p2-m*d2[1]*c2, 20*v-P.mu*dm*Psi*S2,
                     -m*(A1*P.y1*s1+A2*P.y2*s2)+w*2*P.k*np.sin(4*P.k*Q), -m*A1*P.k1*s1, -m*A2*P.k2*s2, P.mu*mP*Psi*np.sin(2*q)])
def rates(z):
    Q, X1, X2, q, pQ, p1, p2, v = z; A1, A2, _, _ = A(0., p1, p2)
    Psi = 1+P.vs*(A1*np.cos(np.pi+P.k1*X1)+A2*np.cos(np.pi+P.k2*X2)); return np.sqrt(8*P.k**2*P.w0)*(1+2*p1), np.sqrt(P.mu*Psi/10)
def H(z):
    Q, X1, X2, q, pQ, p1, p2, v = z; A1, A2, _, _ = A(pQ, p1, p2)
    return .5*(pQ**2+p1**2+p2**2)+10*v*v-P.mu*mPd(v)[0]*(1+P.vs*(A1*np.cos(np.pi+P.k1*X1+P.y1*Q)+A2*np.cos(np.pi+P.k2*X2+P.y2*Q)))*np.sin(q)**2-P.w0*(1+2*p1+pQ)**2*np.sin(2*P.k*Q)**2
def rate(): return np.sqrt(40*P.mu)
XG, WG = np.polynomial.legendre.leggauss(8)
def window(kind, thi, tho, g=(0., 0., 0.), psi=(0., 0.), tol=1e-10, W20=20.):
    """kind 'mid': Pi_l(th_i) -> Pi_{l+1}(th_o); 'start': point g=(Q,xi1,xi2,pi/2) -> Pi_{l+1}(th_o); 'end': Pi_l(th_i) -> g"""
    W = W20/rate(); sa, len_ = {'mid': (-W, 2*W), 'start': (0., W), 'end': (-W, W)}[kind]
    t = np.linspace(0, 1, 201 if kind == 'mid' else 101); s = sa+len_*t; a = 2*np.arctan(np.exp(rate()*s)); y0 = 2*np.arctan(np.exp(-W20))
    ei, eo = np.array([np.cos(thi), np.sin(thi)]), np.array([np.cos(tho), np.sin(tho)]); z = np.zeros((8, t.size))
    z[1:3] = np.where(s < 0, s, 0)*R*ei[:, None]+np.where(s >= 0, s, 0)*R*eo[:, None]; z[1] += psi[0]/P.k1+g[1]; z[2] += psi[1]/P.k2+g[2]
    z[3] = a; z[7] = np.sqrt(P.mu/10)*np.sin(a); z[5:7] = np.where(s < 0, ei[:, None], eo[:, None])*R; z[0] = g[0]*np.exp(-np.sqrt(8*P.w0)*np.abs(s))
    def bc(za, zb):
        r = []
        if kind == 'start': r += [za[0]-g[0], za[1]-g[1], za[2]-g[2], za[3]-np.pi/2]
        else:
            cQ, cq = rates(za); r += [za[4]-cQ*za[0], za[7]-cq*za[3], za[5]-R*ei[0], za[6]-R*ei[1]]
        if kind == 'end': r += [zb[0]-g[0], zb[1]-g[1], zb[2]-g[2], zb[3]-np.pi/2]
        else:
            cQ, cq = rates(zb); r += [zb[4]+cQ*zb[0], zb[7]+cq*(zb[3]-np.pi)]
            r += [zb[5]*eo[1]-zb[6]*eo[0]] if kind == 'mid' else [zb[5]-R*eo[0], zb[6]-R*eo[1]]
            if kind == 'mid': r += [za[3]-y0]
        return np.array(r)
    s_ = solve_bvp(lambda tt, Y: len_*field(Y), bc, t, z, tol=tol, max_nodes=30000)
    if s_.status: return None
    y = s_.y; o = dict(z0=y[:, 0], z1=y[:, -1], Herr=np.max(np.abs(H(y)-R*R/2)), res=np.max(s_.rms_residuals), sol=s_)
    gr = s_.x; mid = .5*(gr[1:]+gr[:-1])[:, None]; h = .5*np.diff(gr)[:, None]; nodes = (mid+h*XG).ravel(); ww = (h*WG).ravel(); Y = s_.sol(nodes); f = field(Y)*len_
    o['act'] = np.dot(ww, Y[4]*f[0]+Y[5]*f[1]+Y[6]*f[2]+Y[7]*f[3])
    if kind == 'mid':
        gg = np.linspace(0, 1, 4001); v = s_.sol(gg)[3]-np.pi/2; i = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]; o['ncross'] = int(np.sum(v[:-1]*v[1:] <= 0)); lo, hi = gg[i[0]], gg[i[0]+1]
        for _ in range(60):
            c = .5*(lo+hi); lo, hi = (c, hi) if s_.sol(c)[3] < np.pi/2 else (lo, c)
        zc = s_.sol(lo); o['psi'] = (P.k1*zc[1], P.k2*zc[2]); o['Q'] = zc[0]
    return o
def ratio(e0, e1, vs=None): return [-R*(e0[b]-e1[b])/((vs or P.vs)*np.sqrt(P.mu/10)*.5*(A(0, *(R*e0))[b]+A(0, *(R*e1))[b])*(P.k1, P.k2)[b]) for b in (0, 1)]
def chain(steps, name, itmax=12):
    D = np.array([(2*np.pi/P.k1*a, 2*np.pi/P.k2*b) for a, b in steps]); N = len(D); th = np.arctan2(D[:, 1], D[:, 0]); lat = th.copy(); e = lambda t: np.array([np.cos(t), np.sin(t)])
    psi = [np.arcsin(np.clip(ratio(e(th[l-1]), e(th[l])), -.95, .95)) for l in range(1, N)]
    print(f"{name}: N={N}, lattice angles {lat[0]:.6f} -> {lat[-1]:.6f}", flush=True)
    for it in range(itmax):
        w = [window('start', th[0], th[0])]+[window('mid', th[l-1], th[l], psi=psi[l-1]) for l in range(1, N)]+[window('end', th[-1], th[-1])]
        if any(x is None for x in w): print(f"   iteration {it}: no connecting orbit found at crossing(s) {[i for i,x in enumerate(w) if x is None]};  force ratios {np.round([ratio(e(th[l-1]),e(th[l])) for l in range(1,N)],3).tolist()}", flush=True); return None
        new = np.array([np.arctan2(*(D[l]+w[l+1]['z0'][1:3]-w[l]['z1'][1:3])[::-1]) for l in range(N)]); ch = np.max(np.abs(new-th)); th = new; psi = [x['psi'] for x in w[1:-1]]
        if ch < 1e-15: break
    pr = [np.arcsin(np.clip(ratio(e(th[l-1]), e(th[l])), -1, 1)) for l in range(1, N)]; psi = np.array(psi); pr = np.array(pr)
    for l in range(N-1):
        if N <= 7 or l in (0, N//2, N-2): print(f"   crossing {l+1}: psi=({psi[l,0]:+.5f},{psi[l,1]:+.5f}) predicted ({pr[l,0]:+.5f},{pr[l,1]:+.5f})  Q={w[l+1]['Q']:+.1e}  passages through q=pi(l+1/2): {w[l+1]['ncross']}")
    corner = max(max(abs(np.hypot(*x['z1'][5:7])-R) for x in w[:-1]), max(abs(np.hypot(*x['z0'][5:7])-R) for x in w[1:]))
    print(f"   gluing iterations {it+1}, last change of angles {ch:.1e}; max|psi|={np.max(np.abs(psi)):.4f}, max|psi-predicted|={np.max(np.abs(psi-pr)):.1e}; final angles {th[0]:.6f} -> {th[-1]:.6f} (minus lattice: {np.max(np.abs(th-lat)):.1e}); |H-E|<={max(x['Herr'] for x in w):.1e}, | |p_U|-R | in the gaps <={corner:.1e}, residual<={max(x['res'] for x in w):.1e}", flush=True)
    return th, w
if __name__ == '__main__':
    print(f"model: mu={P.mu}, varsigma={P.vs}, kap=({P.k1},{P.k2}); pendulum rate {rate():.3f}, phase rates {R*P.k1:.4f},{R*P.k2:.4f}; lattice units {2*np.pi/P.k1:.2f},{2*np.pi/P.k2:.2f}", flush=True)
    b = 900
    chain([(b, 3*b)]*4, 'control, constant direction')
    chain([(b, 3*b+j) for j in range(6)], 'slow turning')
    chain([(b, 3*b+4*j) for j in range(6)], 'faster')
    chain([(b, 3*b+8*j) for j in range(6)], 'still faster')
    chain([(b, 3*b+4*j) for j in range(16)], 'longer chain')
    chain([(b, 3*b+16*j) for j in range(5)], 'force ratio above 1')
