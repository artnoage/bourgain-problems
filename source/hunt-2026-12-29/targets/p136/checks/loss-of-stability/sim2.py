"""Sanity simulation (not part of the proof): pulses |<u,c_i>/r^2|^D * l_i(y,v),
clock frequencies in [Lam,2Lam], optional absorbers with odd interpolation."""
import numpy as np
from scipy.integrate import solve_ivp

def run(k, Lam, om_star, m=80, D=20, M=150, epsP=0.05, seed=5, lam1=0.3, a=1.0, R=1.0):
    rng = np.random.default_rng(seed)
    mu = 0.5; tau = 8/(mu*Lam); r = R/4
    nu = rng.uniform(Lam, 2*Lam, m); sig0 = r/np.sqrt(m); lam = nu - a*sig0**2
    beta = r/np.sqrt(k) if k else 0.0
    p = np.arange(1, k+1)
    K = lambda t: np.exp(-1j*np.outer(np.atleast_1d(t), nu)).mean(axis=1)
    grid = np.arange(tau/2, (M+1)*tau, 0.1/Lam)
    offpeak = np.abs(K(grid)).max()
    x = np.linspace(-tau/2, tau/2, 4001); I = np.trapezoid(np.abs(K(x))**D, x)
    y = 0.25+0j; v = np.full(k, beta, complex); u = np.full(m, sig0, complex)
    pack = lambda y, v, u: np.concatenate([[y.real, y.imag], v.real, v.imag, u.real, u.imag])
    def unpack(s):
        return s[0]+1j*s[1], s[2:2+k]+1j*s[2+k:2+2*k], s[2+2*k:2+2*k+m]+1j*s[2+2*k+m:]
    C, TH, THP, BB = [], [], [], []
    def centres(y, v, u):
        w0 = lam1+a*abs(y)**2; wp = om_star*p+a*np.abs(v)**2
        C.append(np.exp(-1j*(lam+a*np.abs(u)**2)*tau/2)*u)
        TH.append(-np.angle(y)+w0*tau/2); THP.append(-np.angle(v)+wp*tau/2)
        b = np.zeros(k)
        for q in range(k):
            c = -np.prod([(wp[l]**2-w0**2)/(wp[l]**2-wp[q]**2) for l in range(k) if l != q])
            b[q] = c*abs(y)*w0/(abs(v[q])*wp[q])
        BB.append(b)
    def rhs(t, s, C, TH, THP, BB):
        y, v, u = unpack(s); q = np.conj(C)@u/r**2; aq = np.abs(q)
        l = np.imag(np.exp(1j*TH)*y) + (np.sum(BB*np.imag(np.exp(1j*THP)*v), axis=1) if k else 0)
        g = 0.5*epsP*aq**D
        dy = -1j*(lam1+a*abs(y)**2)*y + np.sum(g*np.exp(-1j*TH))
        dv = -1j*(om_star*p+a*np.abs(v)**2)*v + (np.sum(g[:, None]*BB*np.exp(-1j*THP), axis=0) if k else 0)
        du = -1j*(lam+a*np.abs(u)**2)*u - 1j*epsP*(D/2)/r**2*((aq**(D-2)*q*l)@C)
        return pack(dy, dv, du)
    s = pack(y, v, u); s0 = s.copy()
    for i in range(M):
        centres(*unpack(s))
        arr = tuple(np.array(z) for z in (C, TH, THP, BB))
        s = solve_ivp(rhs, (0, tau), s, args=arr, rtol=1e-10, atol=1e-12, method="DOP853").y[:, -1]
    y1, v1, u1 = unpack(s)
    print(f"k={k} Lam={Lam} offpeak={offpeak:.3f} |y|: 0.25 -> {abs(y1):.6f} predicted {0.25+M*0.5*epsP*I:.6f}")
    print("   max rel. change of clock actions", np.abs(np.abs(u1)**2/sig0**2-1).max())
    if k: print("   absorber amplitudes", np.abs(v1), "start", beta)
    sf = solve_ivp(rhs, (0, M*tau), s0, args=arr, rtol=1e-10, atol=1e-12, method="DOP853").y[:, -1]
    print("   one autonomous system, final |y| =", abs(unpack(sf)[0]))

run(0, 100.0, 0.0); run(0, 400.0, 0.0)
run(1, 100.0, 5.0); run(2, 100.0, 5.0); run(2, 400.0, 5.0)
