"""Item (h): one crossing in a small model of the slow system (10.12), same structure as in the text:
  H = |p_V|^2/2+|p_U|^2/2+10 w^2 - mu m_P(w)[1+vs(A1(p) cos f1+A2(p) cos f2)] sin^2 q - w_L(p) sin^2(2kQ),
  A1(Re) in [c,C], A2(Re)=(sin a/sin a1)^2, f_b = kap_b X_b + y_b Q,  kap_1 << kap_2 << sqrt(mu).
S_e^+(g) is computed from the stable manifold of Pi_1={Q=0,q=pi} with asymptotic momentum exactly Re
(backward integration, 1e-13), so it is the true minimal excess as long as this manifold is a graph.
Tests: (1) Lemma 10.8 with the constant 0.003, (2) the pointwise lower bound of my second derivation,
(3) upper bound (10.25)."""
import numpy as np, sys
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, brentq
R = 1/16.; E0 = R*R/2; a1 = np.pi/4
class Model:
    def __init__(s, mu=1e-3, vs=1e-6, k1=2e-7, k2=1e-5, w0=2e-3, k=2.0, y1=1.5, y2=-2.0):
        s.mu, s.vs, s.k1, s.k2, s.w0, s.k, s.y1, s.y2 = mu, vs, k1, k2, w0, k, y1, y2
    def A(s, pQ, p1, p2):
        b1 = (1+p1+0.5*pQ)/(1+R*np.cos(a1)); b2 = (p2+0.7*pQ)/(R*np.sin(a1))
        A1 = b1**4; A2 = b2**2
        d1 = 4*b1**3/(1+R*np.cos(a1)); d2 = 2*b2/(R*np.sin(a1))
        return A1, A2, (0.5*d1, d1, 0.0), (0.7*d2, 0.0, d2)
    def w(s, pQ, p1):
        b = 1+2*p1+pQ
        return s.w0*b*b, (s.w0*2*b, s.w0*4*b)
    def rhs(s, t, z, e):
        Q, X1, X2, q, pQ, p1, p2, v = z[:8]
        A1, A2, dA1, dA2 = s.A(pQ, p1, p2); w, (wQ, w1) = s.w(pQ, p1)
        f1 = s.k1*X1+s.y1*Q; f2 = s.k2*X2+s.y2*Q
        c1, c2, s1, s2 = np.cos(f1), np.cos(f2), np.sin(f1), np.sin(f2)
        mP = (1-v*v)*(1-9*v*v)**3
        dm = -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
        S2 = np.sin(q)**2; L2 = np.sin(2*s.k*Q)**2; Psi = 1+s.vs*(A1*c1+A2*c2); m = s.mu*mP*S2*s.vs
        dQ = pQ-m*(dA1[0]*c1+dA2[0]*c2)-wQ*L2
        dX1 = p1-m*dA1[1]*c1-w1*L2
        dX2 = p2-m*dA2[2]*c2
        dq = 20*v-s.mu*dm*Psi*S2
        dpQ = -m*(A1*s.y1*s1+A2*s.y2*s2)+w*2*s.k*np.sin(4*s.k*Q)
        dp1 = -m*A1*s.k1*s1; dp2 = -m*A2*s.k2*s2
        dv = s.mu*mP*Psi*np.sin(2*q)
        dS = pQ*dQ+p1*dX1+p2*dX2+v*dq-R*(e[0]*dX1+e[1]*dX2)
        return [dQ, dX1, dX2, dq, dpQ, dp1, dp2, dv, dS]
    def H(s, z):
        Q, X1, X2, q, pQ, p1, p2, v = z[:8]
        A1, A2, _, _ = s.A(pQ, p1, p2); w, _ = s.w(pQ, p1)
        return .5*(pQ**2+p1**2+p2**2)+10*v*v-s.mu*(1-v*v)*(1-9*v*v)**3*(1+s.vs*(A1*np.cos(s.k1*X1+s.y1*Q)+A2*np.cos(s.k2*X2+s.y2*Q)))*np.sin(q)**2-w*np.sin(2*s.k*Q)**2
    def Splus(s, Xf1, Xf2, dQ, al, dq0=1e-7):
        """orbit on W^s(Pi_1) with asymptotic momentum Re(al); returns g=(Q0,X1,X2) at q=pi/2 and the excess"""
        e = (np.cos(al), np.sin(al))
        A1, A2, _, _ = s.A(0, R*e[0], R*e[1]); w, _ = s.w(0, R*e[0])
        Psi = 1+s.vs*(A1*np.cos(s.k1*Xf1)+A2*np.cos(s.k2*Xf2))
        cQ = np.sqrt(8*s.k**2*w)
        v0 = np.sqrt(s.mu*Psi/10)*dq0
        z0 = [dQ, Xf1, Xf2, np.pi-dq0, -cQ*dQ, R*e[0], R*e[1], v0, 0.0]
        ev = lambda t, z, e: z[3]-np.pi/2
        ev.terminal = True
        sol = solve_ivp(s.rhs, (0, -5000), z0, args=(e,), method='DOP853', rtol=1e-13, atol=1e-18, events=ev)
        z = sol.y_events[0][0]
        tail = .5*cQ*dQ**2+.5*np.sqrt(s.mu*Psi/10)*dq0**2
        return z, -z[8]+tail, sol
    def Sf(s, f):   # S(f)/2 of the text: integral of the pendulum function over [pi/2,pi]
        def vf(q):
            g = lambda v: 10*v*v-s.mu*(1-v*v)*(1-9*v*v)**3*(1+s.vs*f)*np.sin(q)**2
            return brentq(g, 0, 1/6.) if np.sin(q) > 0 else 0.0
        return quad(vf, np.pi/2, np.pi, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
    def at(s, Q0, f1, f2, al):
        """S_e^+ at the point g with Q=Q0 and phases (f1,f2) at Q=0 (i.e. kap_b X_b=f_b): shooting"""
        x = np.array([f1/s.k1, f2/s.k2]); dQ = 0.0
        # scale of dQ from the lock rate: start with a test shot
        z, _, _ = s.Splus(f1/s.k1, f2/s.k2, 1e-12, al); z_, _, _ = s.Splus(f1/s.k1, f2/s.k2, -1e-12, al)
        g = (z[0]-z_[0])/2e-12; b = (z[0]+z_[0])/2
        u = np.array([f1, f2, (Q0-b)/g])
        for it in range(12):
            z, S, sol = s.Splus(u[0]/s.k1, u[1]/s.k2, u[2], al)
            res = np.array([z[1]*s.k1-f1, z[2]*s.k2-f2, z[0]-Q0])
            if max(abs(res[:2]).max(), abs(res[2])*1e3) < 1e-12: break
            u = u-np.array([res[0], res[1], res[2]/g])
        return S, z, sol, max(abs(res[:2]).max(), abs(res[2])*1e3)

if __name__ == '__main__':
    M = Model()
    print("rates: pendulum", np.sqrt(40*M.mu), " phases R*kap =", R*M.k1, R*M.k2, " lock", np.sqrt(8*M.k**2*M.w0))
    unit = M.vs*np.sqrt(M.mu)
    for al in (0.02, 0.1, 0.4, np.pi/4):
        e = (np.cos(al), np.sin(al))
        A1, A2, _, _ = M.A(0, R*e[0], R*e[1]); astar = min(A1, A2); fe = -(A1+A2)
        S0, z0, sol, r0 = M.at(0.0, np.pi, np.pi, al)
        ub = M.Sf(fe+0.002*astar)
        print(f"alpha={al:.3f} A1={A1:.3f} A2={A2:.5f} a*={astar:.5f}: S(g0)={S0:.12f}, S(f_e)/2={M.Sf(fe):.12f}, ub(10.25)={ub:.12f} ok={S0<=ub}, H-E={M.H(z0)-E0:.1e}")
        worst = (9, None); worst2 = (9e9, None)
        rng = np.random.default_rng(1)
        pts = [(0.0, np.pi, f) for f in np.linspace(0, 2*np.pi, 13)]+[(0.0, f, np.pi) for f in np.linspace(0, 2*np.pi, 13)]
        pts += [(rng.uniform(-1, 1)*2e-5, rng.uniform(0, 2*np.pi), rng.uniform(0, 2*np.pi)) for _ in range(30)]
        for Q0, f1, f2 in pts:
            S, z, _, res = M.at(Q0, f1, f2, al)
            if res > 1e-9: print("   no convergence", Q0, f1, f2, res); continue
            gain = (S-S0)/(astar*unit)
            hyp = max(1+np.cos(f1), 1+np.cos(f2)) >= 0.05
            # pointwise lower bound: S >= S(f_e+max_b A_b(1+cos f_b)-eta)/2 + lock part
            lb = max(M.Sf(fe+A1*(1+np.cos(f1))-1e-3*A1), M.Sf(fe+A2*(1+np.cos(f2))-1e-3*A2))
            if hyp and gain < worst[0]: worst = (gain, (Q0, f1, f2))
            d = (S-lb)/unit
            if d < worst2[0]: worst2 = (d, (Q0, f1, f2))
        print(f"   min of [S(g)-S(g0)]/(a* vs sqrt(mu)) over points with hypothesis of Lemma 10.8: {worst[0]:.4f} at {np.round(worst[1],4)};  min of [S(g)-pointwise lower bound]/(vs sqrt(mu)) = {worst2[0]:.5f}")
