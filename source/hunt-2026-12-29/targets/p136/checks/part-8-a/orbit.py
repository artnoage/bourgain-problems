# Small numerical test of the reduced system (34.2)/(34.3) with P-dependent amplitudes and a non-quadratic h,
# of the structure of (45.6): orbit from g_0=0 to g_{N+1} on the energy level 1/2 that follows the lines g_i+R v_i.
# Step 1: minimise the (discrete) energy of the Jacobi metric for h=|P|^2/2, constant amplitudes.
# Step 2: Newton for the boundary value problem of the full Hamiltonian system (implicit midpoint rule), by continuation.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, scipy.optimize as so, sys, time

m = int(sys.argv[1]) if len(sys.argv) > 1 else 3
u = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
w = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
dtarget = 0.25
n = 2*m+3; N = 2**(m-1); K = m+2
D = lambda j: j
Y = lambda j: m+1+j
rhoj = np.array([2.0**(-j) for j in range(m+1)]+[2.0**(-j) for j in range(m+2)])

# linear forms
F_e = np.zeros((m+1, n)); F_A = np.zeros((m+1, n)); F_B = np.zeros((m+1, n))
for j in range(m): F_e[j, D(j)] = 1; F_e[j, D(j+1)] = -2
F_e[m, Y(m+1)] = 1
for j in range(m+1):
    F_A[j, Y(j+1)] = 1; F_A[j, Y(j)] = -1
    F_B[j, Y(j+1)] = 1; F_B[j, Y(j)] = 1; F_B[j, D(j)] = -1

def theta(x):
    t = [x]
    for j in range(m+1): t.append(min(t[-1], 2.0**(-j)-t[-1]))
    return np.array(t)
xs = [i*2.0**(-m) for i in range(N+1)]
v = np.array([np.concatenate([2.0**(-np.arange(m+1)), theta(x)]) for x in xs])
g = np.zeros((N+2, n))
for i in range(N+1): g[i+1] = g[i]+2*np.pi*2**m*v[i]

def Vconst(X):
    e = X@F_e.T; A = X@F_A.T; Bf = X@F_B.T
    val = u*(1-np.cos(e)).sum(-1)+w*((1-np.cos(A))*(1-np.cos(Bf))).sum(-1)
    gr = (u*np.sin(e))@F_e+(w*np.sin(A)*(1-np.cos(Bf)))@F_A+(w*(1-np.cos(A))*np.sin(Bf))@F_B
    return val, gr

# --- step 1
pts = []; seg = []
for i in range(N+1):
    k = int(np.ceil(np.linalg.norm(g[i+1]-g[i])/dtarget))
    for q in range(k): pts.append(g[i]+(g[i+1]-g[i])*q/k); seg.append(i)
pts.append(g[N+1]); X0 = np.array(pts); Nt = len(X0)-1
def energy(z):
    X = X0.copy(); X[1:-1] = z.reshape(-1, n)
    d = np.diff(X, axis=0); mid = (X[1:]+X[:-1])/2
    V, G = Vconst(mid)
    s2 = (d*d).sum(1); c = 1+2*V
    E = (c*s2).sum()/2
    gr = np.zeros_like(X)
    gr[1:] += c[:, None]*d; gr[:-1] -= c[:, None]*d
    h = (s2[:, None]*G)/2
    gr[1:] += h; gr[:-1] += h
    return E, gr[1:-1].ravel()
t0 = time.time()
res = so.minimize(energy, X0[1:-1].ravel(), jac=True, method='L-BFGS-B', options=dict(maxiter=20000, maxfun=40000, ftol=1e-15, gtol=1e-9, maxcor=30))
X = X0.copy(); X[1:-1] = res.x.reshape(-1, n)
print("m=%d n=%d N=%d u=%g w=%g r_e=%.3f  points %d  L-BFGS: %s iter %d |grad|=%.1e  %.1fs"
      % (m, n, N, u, w, (w/u)**.25, Nt+1, res.message, res.nit, np.abs(res.jac).max(), time.time()-t0))
d = np.diff(X, axis=0); mid = (X[1:]+X[:-1])/2; V, G = Vconst(mid)
s = np.linalg.norm(d, axis=1)
P = np.sqrt(1+2*V)[:, None]*d/s[:, None]              # momentum for H=|P|^2/2-V=1/2
# distance to the lattice points
for i in range(1, N+1):
    k = np.argmin(np.linalg.norm(X-g[i], axis=1)); print("   closest approach to g_%d: |xi| = %.4f" % (i, np.linalg.norm(X[k]-g[i])))
print("   P_y0 start %.4f end %.4f ; sqrt(6/11)/2 = %.4f ; |P| start %.4f end %.4f" % (P[0, Y(0)], P[-1, Y(0)], np.sqrt(6/11)/2, np.linalg.norm(P[0]), np.linalg.norm(P[-1])))

# --- step 2: full Hamiltonian with P-dependence, continuation parameter lam in [0,1]
eps3 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.03
def ham(P, X, lam):
    """returns H, H_P, H_X, H_PP, H_PX, H_XX  (one point)"""
    # h(P) = |P|^2/2 + lam*Phi, Phi = eps3*sum rho_k^2 sin(P_k/rho_k) + eps3*(q.P)^2/2 *..., a toy V_3 term with dPhi/dP_k = O(eps3 rho_k)
    r = rhoj
    HP = P+lam*eps3*r*np.cos(P/r)
    H = 0.5*P@P+lam*eps3*(r**2*np.sin(P/r)).sum()
    HPP = np.eye(n)-lam*np.diag(eps3*np.sin(P/r))
    q = r*np.cos(np.arange(n)); c = q@P
    H += lam*eps3*c**3/3; HP = HP+lam*eps3*c**2*q; HPP = HPP+lam*eps3*2*c*np.outer(q, q)
    # amplitude factors: f_k = 1-Y(P_k/r_k)^2/9 , from prod (6 rho_j +- 2 P~_k), P~_k = r_k Y(P_k/r_k), |Y|<=3/2 as in (45.4)
    z_ = P/r; Y0 = 1.5*np.sin(np.arctan(z_/1.5)); den = (1+(z_/1.5)**2)
    Y1 = den**-1.5; Y2 = -3*z_/2.25*den**-2.5
    f = 1-Y0**2/9; f1 = -2*Y0*Y1/9/r; f2 = -2*(Y1**2+Y0*Y2)/9/r**2
    lf1 = f1/f; lf2 = f2/f-lf1**2
    HX = np.zeros(n); HXX = np.zeros((n, n)); HPX = np.zeros((n, n))
    def term(coef, exps, form_list):
        nonlocal H, HP, HPP, HX, HXX, HPX
        a = coef*np.prod(f**(lam*exps)); da = lam*exps*lf1; dda = np.diag(lam*exps*lf2)+np.outer(da, da)
        if len(form_list) == 1:
            x = form_list[0]@X; val = 1-np.cos(x); gr = np.sin(x)*form_list[0]; he = np.cos(x)*np.outer(form_list[0], form_list[0])
        else:
            A, Bf = form_list; xa, xb = A@X, Bf@X
            ca, sa, cb, sb = 1-np.cos(xa), np.sin(xa), 1-np.cos(xb), np.sin(xb)
            val = ca*cb; gr = sa*cb*A+ca*sb*Bf
            he = np.cos(xa)*cb*np.outer(A, A)+ca*np.cos(xb)*np.outer(Bf, Bf)+sa*sb*(np.outer(A, Bf)+np.outer(Bf, A))
        # contribution  a(P)*(1-val) - a(0)  (as U_j-U_j(0)-U_j(1-cos))
        H += lam*(a-coef)-a*val
        HP = HP+(lam-val)*a*da; HPP = HPP+(lam-val)*a*dda
        HX = HX-a*gr; HXX = HXX-a*he; HPX = HPX-a*np.outer(da, gr)
    for j in range(m+1):
        ex = np.zeros(n)
        if j < m: ex[D(j)] += 2; ex[D(j+1)] += 4
        else: ex[Y(m+1)] += 2
        term(u, ex, [F_e[j]])
        ex = np.zeros(n); ex[D(j)] += 2; ex[Y(j)] += 4; ex[Y(j+1)] += 4
        term(w, ex, [F_A[j], F_B[j]])
    return H, HP, HX, HPP, HPX, HXX

def newton(P, X, T, lam, tol=1e-10, itmax=25):
    """unknowns P_0..P_Nt, X_0..X_Nt, T ; midpoint rule; X_0=0, X_Nt=g_{N+1}; mean energy at the first midpoint = 1/2"""
    for it in range(itmax):
        rows, cols, vals = [], [], []; F = np.zeros(2*n*(Nt+1)+1)
        h = T/Nt
        def put(r, c, M):
            rr, cc = np.indices(M.shape); rows.append((r+rr).ravel()); cols.append((c+cc).ravel()); vals.append(M.ravel())
        iP = lambda k: 2*n*k
        iX = lambda k: 2*n*k+n
        iT = 2*n*(Nt+1); I = np.eye(n)
        F[:n] = X[0]; put(0, iX(0), I)
        for k in range(Nt):
            Pm = (P[k]+P[k+1])/2; Xm = (X[k]+X[k+1])/2
            H, HP, HX, HPP, HPX, HXX = ham(Pm, Xm, lam)
            r = n+2*n*k
            F[r:r+n] = X[k+1]-X[k]-h*HP
            F[r+n:r+2*n] = P[k+1]-P[k]+h*HX
            put(r, iX(k+1), I-h/2*HPX); put(r, iX(k), -I-h/2*HPX)
            put(r, iP(k+1), -h/2*HPP); put(r, iP(k), -h/2*HPP)
            put(r+n, iP(k+1), I+h/2*HPX.T); put(r+n, iP(k), -I+h/2*HPX.T)
            put(r+n, iX(k+1), h/2*HXX); put(r+n, iX(k), h/2*HXX)
            put(r, iT, -(HP/Nt)[:, None]); put(r+n, iT, (HX/Nt)[:, None])
            if k == 0:
                rl = n+2*n*Nt+n
                F[rl] = H-0.5
                put(rl, iP(0), HP[None, :]/2); put(rl, iP(1), HP[None, :]/2)
                put(rl, iX(0), HX[None, :]/2); put(rl, iX(1), HX[None, :]/2)
        rl = n+2*n*Nt
        F[rl:rl+n] = X[Nt]-g[N+1]; put(rl, iX(Nt), I)
        J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(F), len(F)))
        nF = np.abs(F).max()
        if nF < tol: return P, X, T, nF, it
        dz = spl.spsolve(J, -F)
        st = min(1.0, 0.5/np.abs(dz[:-1]).max())
        Z = np.stack([P, X], 1).reshape(-1)+st*dz[:-1]
        Z = Z.reshape(Nt+1, 2, n); P = Z[:, 0].copy(); X = Z[:, 1].copy(); T = T+st*dz[-1]
    return P, X, T, nF, itmax

Pn = np.zeros((Nt+1, n)); Pn[1:-1] = (P[1:]+P[:-1])/2; Pn[0] = P[0]; Pn[-1] = P[-1]
# equal steps in sigma: |X'| = |P| = sqrt(1+2V); reparametrise
sig = np.concatenate([[0], np.cumsum(s/np.sqrt(1+2*V))]); T = sig[-1]
grid = np.linspace(0, T, Nt+1)
X = np.stack([np.interp(grid, sig, X[:, q]) for q in range(n)], 1); Pn = np.stack([np.interp(grid, sig, Pn[:, q]) for q in range(n)], 1)
X[0] = 0; X[-1] = g[N+1]
P = Pn
lam = 0.0; step = 0.1; P, X, T, nF, it = newton(P, X, T, 0.0)
print("   lam=0 residual %.1e T=%.4f" % (nF, T))
while lam < 1-1e-12:
    l2 = min(1.0, lam+step)
    try:
        with np.errstate(all='raise'): P2, X2, T2, nF, it = newton(P, X, T, l2, itmax=12)
    except (FloatingPointError, RuntimeError): nF = np.inf
    if nF < 1e-9: P, X, T, lam = P2, X2, T2, l2; step *= 1.5; print("   lam=%.3f it %d residual %.1e T=%.4f" % (lam, it, nF, T)); sys.stdout.flush()
    else:
        step /= 2
        if step < 1e-4: print("   continuation stopped at lam=%.4f" % lam); break
en = np.array([ham((P[k]+P[k+1])/2, (X[k]+X[k+1])/2, lam)[0] for k in range(0, Nt, 7)])
print("   energy along the orbit: min %.8f max %.8f" % (en.min(), en.max()))
# reference momenta P_i : grad h(P_i) = mu v_i, h(P_i)=1/2 ; h from ham at X=0
def Pref(vi):
    z = np.concatenate([vi/np.linalg.norm(vi), [1/np.linalg.norm(vi)]])
    f = lambda z: np.concatenate([ham(z[:-1], np.zeros(n), lam)[1]-z[-1]*vi, [ham(z[:-1], np.zeros(n), lam)[0]-0.5]])
    sol = so.fsolve(f, z, xtol=1e-13); return sol[:-1], sol[-1]
zc = X[:, 0]; ok = True
for i in range(N+1):
    Pi, mui = Pref(v[i])
    a, b_ = g[i][0], g[i+1][0]
    mask = (zc > a+0.3*(b_-a)) & (zc < b_-0.3*(b_-a)); full = (zc >= a) & (zc <= b_)
    dm = np.abs(P[mask]-Pi).max(0); df = np.abs(P[full]-Pi).max(0)
    grad_dev = np.max(np.abs(Pi-mui*v[i])/rhoj)
    xi = np.linalg.norm(X[np.argmin(np.linalg.norm(X-g[i], axis=1))]-g[i])
    print("   line %d: mu_i=%.4f  max_k|(P_i)_k-mu_i(v_i)_k|/rho_k=%.3f  max|P-P_i| middle 40%% %.2e, whole piece %.3f   |xi_i|=%.3f" % (i, mui, grad_dev, dm.max(), df.max(), xi))
print("   P_y0: start %.4f  end %.4f  -> action change 2*(dP) = %.4f (limit for kappa->0: %.4f)" % (P[0, Y(0)], P[-1, Y(0)], 2*(P[-1, Y(0)]-P[0, Y(0)]), np.sqrt(6/11)))
print("   max_k,sigma |P_k|/rho_k = %.3f" % (np.abs(P)/rhoj).max())
