"""Independent numerical test of the leaf formulas (1.1), (8.1)-(8.4), (8.7) of RESULT.md with random matrices.
Conventions: G = SL_2(R) acts on the upper half plane, a_t = diag(e^{t/2},e^{-t/2}), N lower, H upper unipotent,
g^+ = g(infinity), g^- = g(0), o = i, exp(beta_xi(o,y)) = (1+xi^2) Im y / |y-xi|^2."""
import numpy as np, math
rng = np.random.default_rng(5)
a = lambda t: np.array([[math.exp(t/2), 0], [0, math.exp(-t/2)]])
n = lambda s: np.array([[1, 0], [s, 1.0]])
h = lambda s: np.array([[1, s], [0, 1.0]])
def mob(g, z): return (g[0, 0]*z+g[0, 1])/(g[1, 0]*z+g[1, 1])
plus = lambda g: g[0, 0]/g[1, 0]
minus = lambda g: g[0, 1]/g[1, 1]
def beta(xi, g): y = mob(g, 1j); return math.log((1+xi*xi)*y.imag/abs(y-xi)**2)
def rand():
    return h(rng.normal())@a(rng.normal())@n(rng.normal())@h(rng.normal())
err = {}
def rec(k, v): err[k] = max(err.get(k, 0.0), abs(v))
for _ in range(20000):
    s, t, v, s2 = rng.normal(size=4); g = rand(); z = rand()
    rec("(1.1) n_s a_t = a_t n_{e^t s}", np.abs(n(s)@a(t)-a(t)@n(math.exp(t)*s)).max())
    rec("(1.1) h_s a_t = a_t h_{e^-t s}", np.abs(h(s)@a(t)-a(t)@h(math.exp(-t)*s)).max())
    rec("(8.2) beta_{x+}(x,xa_t) = t", beta(plus(g), g@a(t))-beta(plus(g), g)-t)
    rec("(8.2) beta_{x-}(x,xa_t) = -t", beta(minus(g), g@a(t))-beta(minus(g), g)+t)
    p = h(s)@a(v); w = z@p@n(s2)
    rec("(8.3) (zpn)^- = (zp)^-  [angle]", math.atan(minus(w))-math.atan(minus(z@p)))
    rec("(8.3) beta_{g-}(o,zpn) = beta_{g-}(o,zp)", beta(minus(z@p), w)-beta(minus(z@p), z@p))
    w = z@n(s)@a(v)@h(s2); xi = plus(z@n(s))
    rec("(8.4) (xna_vh)^+ = (xn)^+  [angle]", math.atan(plus(w))-math.atan(xi))
    rec("(8.4) beta_{g+}(o,xna_vh) = beta_{g+}(o,xn)+v", beta(xi, w)-beta(xi, z@n(s))-v)
    # fixed n and fixed g^-: h depends on v; beta_{g-}(o,g) = const - v
    m = minus(w); dv = 0.3; X = z@n(s)@a(v+dv); s3 = mob(np.linalg.inv(X), m); w2 = X@h(s3)
    rec("(8.4) |ds| = dv along the geodesic", beta(m, w2)-beta(m, w)+dv)
    # leaf measure for theta = 1 is a constant multiple of ds, constant independent of g
    e = 1e-5; q = g@n(s); x1 = math.atan(plus(g@n(s+e))); x0 = math.atan(plus(g@n(s-e))); d = abs(x1-x0); d = min(d, math.pi-d)
    dens = math.exp(beta(plus(q), q))*d/(2*e)/math.pi
    if abs(q[1, 0]) > 0.05 and abs(q[0, 0]) > 0.05 and np.abs(q).max() < 20: rec("(8.1) lambda^1_{gN} = ds/pi", dens*math.pi-1)
    q = g@h(s); x1 = math.atan(minus(g@h(s+e))); x0 = math.atan(minus(g@h(s-e))); d = abs(x1-x0); d = min(d, math.pi-d)
    dens = math.exp(beta(minus(q), q))*d/(2*e)/math.pi
    if abs(q[1, 1]) > 0.05 and abs(q[0, 1]) > 0.05 and np.abs(q).max() < 20: rec("(8.1) lambda^1_{gH} = ds/pi", dens*math.pi-1)
    # (8.7): gamma^-1 z p n_s a_{-t} = (gamma^-1 z p a_{-t}) n_{e^-t s}
    rec("(8.7) y_gamma n_{e^-t s}", np.abs(g@z@p@n(s)@a(-t)-g@z@p@a(-t)@n(math.exp(-t)*s)).max()/np.abs(g@z@p@n(s)@a(-t)).max())
for k, v in err.items(): print("%-52s max error %.1e" % (k, v))
