"""Fast diffusion d_s lambda = (lambda^{1/2})'' with period 1 and a density with structure on all scales from delta to 1.

Mesh: y = y(x), dy/dx = rho(y) = (delta^2 + (sin(pi y)/pi)^2)^{1/2} (smooth, periodic, logarithmic near y = 0), x uniform.
Time: n = log s uniform, TR-BDF2 (L-stable, second order) for w = lambda^{1/2} = 1/c (Newton's method, tridiagonal, periodic).
alpha: linear equation d_s alpha = (c alpha' - 2 c' alpha)' = (c^3 (alpha/c^2)')', conservative, positive, same time steps.
The mesh parameter delta is doubled whenever l(0,n) > 6 delta (cubic spline interpolation), so that the mesh is never much finer than l
(otherwise second differences are only rounding errors).
"""
import numpy as np
from scipy.linalg import solve_banded
from scipy.interpolate import CubicSpline

class Mesh:
    def __init__(self, delta, per_unit):
        self.delta = delta
        rho = lambda y: np.sqrt(delta**2 + (np.sin(np.pi*y)/np.pi)**2)
        self.rho = rho
        # total length in x of [0,1/2]
        v = np.linspace(0, np.arcsinh(0.5/delta), 200001); y = delta*np.sinh(v)
        f = delta*np.cosh(v)/rho(y)
        X = np.sum((f[1:]+f[:-1])/2*np.diff(v))
        half = int(np.ceil(X*per_unit)); self.N = 2*half; self.dx = X/half
        # RK4 for y(x) at half steps, x >= 0
        h = self.dx/2; ys = [0.0]; yy = 0.0
        for _ in range(2*half):
            q = 4; hh = h/q
            for _ in range(q):
                k1 = rho(yy); k2 = rho(yy+hh/2*k1); k3 = rho(yy+hh/2*k2); k4 = rho(yy+hh*k3)
                yy += hh/6*(k1+2*k2+2*k3+k4)
            ys.append(yy)
        ys = np.array(ys); ys *= 1.0; self.end_error = ys[-1]-0.5
        ys[-1] = 0.5
        full = np.concatenate([-ys[::-1][:-1], ys])        # half steps from -1/2 to 1/2
        self.face = full[0::2]; self.y = full[1::2]        # faces (N+1), centres (N)
        self.h = np.diff(self.face)                        # cell sizes
        g = np.empty(self.N)                               # distance of the centre i to the centre i+1 (periodic)
        g[:-1] = np.diff(self.y); g[-1] = (0.5-self.y[-1])+(self.y[0]+0.5)
        self.g = g
        self.x = (np.arange(self.N)+0.5)*self.dx - X
        self.X = X
        self.glo = np.roll(g, 1)                           # distance to the left neighbour

def tri_periodic(lo, di, up, rhs):
    """solve lo_i u_{i-1} + di_i u_i + up_i u_{i+1} = rhs_i, periodic (Sherman--Morrison)"""
    n = len(di); gam = -di[0]
    d2 = di.copy(); d2[0] -= gam; d2[-1] -= up[-1]*lo[0]/gam
    ab = np.zeros((3, n)); ab[0, 1:] = up[:-1]; ab[1] = d2; ab[2, :-1] = lo[1:]
    U = np.zeros(n); U[0] = gam; U[-1] = up[-1]
    one = rhs.ndim == 1
    B = np.column_stack([rhs, U]) if one else np.concatenate([rhs, U[:, None]], axis=1)
    Z = solve_banded((1, 1), ab, B, check_finite=False)
    z = Z[:, -1]; r = Z[:, :-1]
    fac = (r[0] + lo[0]/gam*r[-1])/(1 + z[0] + lo[0]/gam*z[-1])
    out = r - np.outer(z, fac)
    return out[:, 0] if one else out

GA = 2-np.sqrt(2)
def transfer(old, new, f, logarithmic=True):
    """values at the centres of the mesh `new` of the periodic function f given on the mesh `old` (spline in asinh(y/delta_old))"""
    q = 6; y = np.concatenate([old.y[-q:]-1, old.y, old.y[:q]+1]); v = np.arcsinh(y/old.delta)
    F = np.log(f) if logarithmic else f
    F = np.concatenate([F[-q:], F, F[:q]], axis=0)
    r = CubicSpline(v, F, axis=0)(np.arcsinh(new.y/old.delta))
    return np.exp(r) if logarithmic else r

class FD:
    def __init__(self, mesh, lam0, s0, per_unit=None, coarsen=True):
        self.per = per_unit; self.coarsen = coarsen and per_unit is not None
        self.w = np.sqrt(lam0); self.s = s0; self.al = np.ones(mesh.N); self.xm = np.zeros(mesh.N)
        self.setmesh(mesh); self.mc = self.flux0()*s0; self.fprev = self.flux0()
    def setmesh(self, mesh):
        self.m = mesh; self.lap_lo = 1/(mesh.h*mesh.glo); self.lap_up = 1/(mesh.h*mesh.g)
    def l0(self):
        i = self.m.N//2; return np.sqrt(self.s/self.w[i])
    def maybe_coarsen(self):
        if self.coarsen and self.l0() > 6*self.m.delta and self.m.delta < 0.05:
            new = Mesh(2*self.m.delta, self.per); lold = np.sqrt(self.s/self.w)
            self.w = transfer(self.m, new, self.w); self.al = transfer(self.m, new, self.al)
            self.xm = transfer(self.m, new, self.xm/lold, False)*np.sqrt(self.s/self.w); self.setmesh(new)
            self.fprev = self.flux0(); return True
        return False
    def flux0(self):
        """d_s (m - y) = c alpha' - 2 c' alpha at the face y = 0"""
        i = self.m.N//2; c = 1/self.w; al = self.al
        return np.sqrt(c[i]*c[i-1])**3*(al[i]/c[i]**2-al[i-1]/c[i-1]**2)/self.m.g[i-1]
    def lap(self, w):
        return self.lap_up*(np.roll(w, -1)-w) - self.lap_lo*(w-np.roll(w, 1))
    def solve_w(self, r, beta, w):
        """w^2 - beta Lap w = r"""
        for it in range(50):
            res = r - w*w + beta*self.lap(w)
            dw = tri_periodic(-beta*self.lap_lo, 2*w + beta*(self.lap_lo+self.lap_up), -beta*self.lap_up, res)
            wn = w + dw
            wn = np.where(wn > 0, wn, w/2)
            err = np.max(np.abs(wn-w)/wn); w = wn
            if err < 1e-13 or (it > 6 and err < 1e-11): break
        return w
    # alpha: flux at the face i+1/2: c^3 ((alpha/c^2)_{i+1} - (alpha/c^2)_i)/g
    def al_coef(self, w):
        c = 1/w; cf = np.sqrt(c*np.roll(c, -1))**3          # geometric mean at the face to the right
        up = cf/self.m.g/self.m.h; lo = np.roll(cf/self.m.g, 1)/self.m.h
        return up, lo, w*w
    def al_apply(self, al, w):
        up, lo, q = self.al_coef(w); v = al*q
        return up*(np.roll(v, -1)-v) - lo*(v-np.roll(v, 1))
    def al_solve(self, r, beta, w):
        up, lo, q = self.al_coef(w)
        return tri_periodic(-beta*lo*np.roll(q, 1), 1 + beta*(up+lo)*q, -beta*up*np.roll(q, -1), r)
    # x = m - y solves d_s x = c^3 (c^{-2} (1 + x'))' ; this scheme has a maximum principle, its errors are local
    def xm_coef(self, w):
        lf = w*np.roll(w, -1); c3 = w**-3.0                  # lambda at the face to the right (geometric mean)
        up = c3*lf/self.m.g/self.m.h; lo = c3*np.roll(lf/self.m.g, 1)/self.m.h
        src = c3*(lf-np.roll(lf, 1))/self.m.h
        return up, lo, src
    def xm_apply(self, x, w):
        up, lo, src = self.xm_coef(w); return up*(np.roll(x, -1)-x)-lo*(x-np.roll(x, 1))+src
    def xm_solve(self, r, beta, w):
        up, lo, src = self.xm_coef(w); return tri_periodic(-beta*lo, 1+beta*(up+lo), -beta*up, r+beta*src)
    def step(self, s1):
        h = s1-self.s; w0 = self.w
        r = w0*w0 + GA*h/2*self.lap(w0); wg = self.solve_w(r, GA*h/2, w0)
        a0, a1, a2 = 1/(GA*(2-GA)), -(1-GA)**2/(GA*(2-GA)), (1-GA)/(2-GA)
        w1 = self.solve_w(a0*wg*wg + a1*w0*w0, a2*h, wg)
        al0 = self.al
        alg = self.al_solve(al0 + GA*h/2*self.al_apply(al0, w0), GA*h/2, wg)
        self.al = self.al_solve(a0*alg + a1*al0, a2*h, w1)
        x0 = self.xm; xg = self.xm_solve(x0 + GA*h/2*self.xm_apply(x0, w0), GA*h/2, wg)
        self.xm = self.xm_solve(a0*xg + a1*x0, a2*h, w1)
        self.w = w1; self.s = s1
        f1 = self.flux0(); self.mc += h*(f1+self.fprev)/2; self.fprev = f1
    # geometry
    def dyc(self, f):                                      # central difference
        return (np.roll(f, -1)-np.roll(f, 1))/(self.m.g+self.m.glo)
    def geo(self):
        s = self.s; c = 1/self.w; l = np.sqrt(s*c)
        a = l*self.dyc(c)/c; k = s*self.lap(c)
        e = 4/3-a*a; p = 2/3-k
        return dict(c=c, l=l, a=a, k=k, e=e, p=p, V=(e+p)/2, gam=e-p/2)
    def m_minus_y(self):
        """m - y at the centres: value mc at the face y = 0 plus the integral of alpha - 1"""
        i = self.m.N//2; F = np.concatenate([[0], np.cumsum((self.al-1)*self.m.h)])
        # accumulate from the middle outwards (small cells first), so that the error near 0 is relative to |y|
        inc = (self.al-1)*self.m.h
        R = np.concatenate([[0], np.cumsum(inc[i:])]); L = np.concatenate([[0], -np.cumsum(inc[:i][::-1])])
        F = np.concatenate([L[::-1], R[1:]])
        return self.mc + 0.5*(F[1:]+F[:-1])

def random_density(mesh, amp, corr, seed, floor=None):
    """lambda_0 = exp(g(x)), g = smooth random function of the logarithmic coordinate x (structure at every scale), periodic"""
    rng = np.random.default_rng(seed); L = 2*mesh.X; K = int(L/corr*1.5)+2
    g = np.zeros(mesh.N); tot = 0
    for j in range(1, K+1):
        wgt = np.exp(-0.5*(2*np.pi*j/L*corr)**2)
        a, b = rng.normal(size=2); g += wgt*(a*np.cos(2*np.pi*j*mesh.x/L)+b*np.sin(2*np.pi*j*mesh.x/L)); tot += wgt**2
    g *= amp/np.sqrt(tot)
    lam = np.exp(g); lam /= np.sum(lam*mesh.h)
    if floor: lam += floor
    return lam

def poles_density(mesh, ratio, width, masses, floor, seed=0):
    """point masses (width relative to the distance from 0) at y = +- ratio^j, masses = function(j, rng): gaps at all scales"""
    rng = np.random.default_rng(seed); lam = np.full(mesh.N, floor); y = mesh.y
    j = 0
    while True:
        r = 0.4*ratio**j
        if r < 20*mesh.delta: break
        for sg in (-1, 1):
            q = r*np.exp(0.25*np.log(1/ratio)*rng.uniform(-1, 1)); M = masses(j, rng)
            sig = width*q
            for im in (-1, 0, 1):                          # periodic images (without them the density jumps at y = +-1/2)
                lam += M/(np.sqrt(2*np.pi)*sig)*np.exp(-0.5*((y-sg*q-im)/sig)**2)
        j += 1
    return lam
