"""Own test 8 (auditor 2): the decomposition used in my second derivation of (d'):
 l_i(t) = -f_i(t-t_i) + [force part] + [frequency-shift part]   (variation of constants with frozen frequencies omega_{i,q}),
 force part  = -(eps P/2) sum_q W_q B_q int |q_i|^D B_q sin(om_q (t-t')) dt' (i'=i) + other pulses,
 shift part  = sum_q B_q int Im[-i e^{i vartheta_q - i om_q (t-t')} Delta_q(t') w_q(t')] dt'.
One segment of a toy block with 3 pulses, high order integration (mpmath odefun is slow; use fine Gauss steps in long arithmetic via numpy longdouble)."""
import numpy as np
ld = np.longdouble; cl = np.clongdouble
rng = np.random.default_rng(4)
m, k, D, s, R, lam1 = 40, 2, 16, 0.2, 1.0, 0.3
r = R/4; G = np.arange(2*m, 3*m); N = 3*m+np.arange(k); wG = ld(G)**(2*s); wN = ld(N)**(2*s); a = lambda n: ld(n)**(0.2)
Lam, oms, mu = 200.0, 6.0, 0.5; tau = ld(8/(mu*Lam)); nu = ld(rng.uniform(Lam, 2*Lam, m)); sig = ld(r)/np.sqrt(ld(m)); aG = a(G)/wG; aN = a(N)/wN
lam = nu-aG*sig**2; lamN = ld(oms)*np.arange(1, k+1); beta = ld(r)/np.sqrt(ld(k)); epsP = ld(0.4); M = 3; seg = 1
def fam(y, v, u):
    w0 = lam1+abs(y)**2; wp = lamN+aN*abs(v)**2; chi = [-np.prod([(wp[q]**2-w0**2)/(wp[q]**2-wp[p]**2) for q in range(k) if q != p]) for p in range(k)]
    return dict(th=-np.angle(y)+w0*tau/2, thp=-np.angle(v)+wp*tau/2, b=np.array([chi[p]*abs(y)*w0/(abs(v[p])*wp[p]) for p in range(k)]), c=u*np.exp(-1j*(lam+aG*abs(u)**2)*tau/2), w0=w0, wp=wp)
def force(y, v, u, A):
    q = np.array([(u*np.conj(f['c'])).sum()/r**2 for f in A]); g = abs(q)**(D-2)
    l = np.array([(np.exp(1j*f['th'])*y).imag+(f['b']*(np.exp(1j*f['thp'])*v).imag).sum() for f in A])
    k0 = epsP/2*sum(g[i]*abs(q[i])**2*np.exp(-1j*A[i]['th']) for i in range(len(A)))
    h = epsP/2*wN*sum(g[i]*abs(q[i])**2*A[i]['b']*np.exp(-1j*A[i]['thp']) for i in range(len(A)))
    kn = -1j*epsP*(D/2)*wG/r**2*sum(g[i]*q[i]*l[i]*A[i]['c'] for i in range(len(A)))
    return k0, h, kn, q, l
def rhs(Y, A):
    y, v, u = Y[0], Y[1:1+k], Y[1+k:]; k0, h, kn, q, l = force(y, v, u, A)
    return np.concatenate([[-1j*(lam1+abs(y)**2)*y+k0], -1j*(lamN+aN*abs(v)**2)*v+h, -1j*(lam+aG*abs(u)**2)*u+kn])
def rk(Y, A, H, n):       # RK4 with small steps, long double, plus values on the grid
    out = [Y]; 
    for j in range(n):
        a1 = rhs(Y, A); a2 = rhs(Y+H/2*a1, A); a3 = rhs(Y+H/2*a2, A); a4 = rhs(Y+H*a3, A); Y = Y+H/6*(a1+2*a2+2*a3+a4); out.append(Y)
    return np.array(out)
Y0 = np.concatenate([[cl(r)], np.full(k, beta, cl), np.full(m, sig, cl)]); n = 4000; H = tau/n
A = []; Y = Y0
for i in range(M):                      # centres along the orbit (first pass), then recompute with the full family
    A.append(fam(Y[0], Y[1:1+k], Y[1+k:])); Y = rk(Y, A, tau/800, 800)[-1]
Y = Y0
for i in range(seg): Y = rk(Y, A, tau/2000, 2000)[-1]
A[seg] = fam(Y[0], Y[1:1+k], Y[1+k:])   # family with exact centre for this segment (x_i := actual state)
tr = rk(Y, A, H, n); f = A[seg]; t = np.arange(n+1)*H; B = np.concatenate([[ld(1)], f['b']]); om = np.concatenate([[f['w0']], f['wp']]); vt = np.concatenate([[f['th']], f['thp']]); W = np.concatenate([[ld(1)], wN])
K = [force(z[0], z[1:1+k], z[1+k:], A) for z in tr]; ell = np.array([z[4][seg] for z in K]); rho0 = np.abs(tr[0][:1+k])
fi = lambda x: sum(B[q]*rho0[q]*np.sin(om[q]*x) for q in range(1+k))
freqs = np.array([np.concatenate([[lam1+abs(z[0])**2], lamN+aN*abs(z[1:1+k])**2]) for z in tr]); Dl = freqs-om
kap = np.array([np.concatenate([[z[0]], z[1]]) for z in K]); w = tr[:, :1+k]
def simpson(v, h): return h/3*(v[0]+v[-1]+4*v[1:-1:2].sum()+2*v[2:-1:2].sum())
print("epsP=%g tau=%g epsP tau^2=%.4g" % (epsP, tau, epsP*tau**2))
for j in (n//4, n//2, 3*n//4, n):
    tt = t[:j+1]; ph = lambda q: np.exp(1j*(vt[q]-om[q]*(t[j]-tt)))
    forcep = sum(B[q]*simpson((ph(q)*kap[:j+1, q]).imag, H) for q in range(1+k)); shift = sum(B[q]*simpson((ph(q)*(-1j)*Dl[:j+1, q]*w[:j+1, q]).imag, H) for q in range(1+k))
    own = -epsP/2*sum(W[q]*B[q]**2*simpson(np.array([abs(K[a][3][seg])**D for a in range(j+1)])*np.sin(om[q]*(t[j]-tt)), H) for q in range(1+k))
    x = t[j]-tau/2
    print(f" x/tau={float(x/tau):+.2f}: l_i={float(ell[j]): .6e}  -f_i+force+shift={float(-fi(x)+forcep+shift): .6e}  diff {float(ell[j]+fi(x)-forcep-shift): .1e} | -f_i={float(-fi(x)): .2e} force={float(forcep): .3e} (pulse i alone {float(own): .3e}) shift={float(shift): .3e} | l_i/(epsP tau^2)={float(ell[j]/(epsP*tau**2)): .4f}")
