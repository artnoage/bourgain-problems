# Attack on Sections 3+5 together.  For an exterior (Theta, rho) of Q and potentials v_R in [E-5,E+5] on the front f of one corner let
#   J_Q = log E|t|^2/|r|^2   (cell Q),       J_V' = log E|t|^2/|r'|^2   (cell V' = Q minus f, exterior (Theta',rho') with v_R),
# E = mean over the cell potentials with the law of 6.4.  Prop. 5.3 is false for a cell with a closed corner (J can be -infinity), but
# Section 3 says that the corner cannot be closed for both.  So  min over (Theta,rho,v_R) of max(J_Q, J_V')  has to stay bounded from
# below (like -C(log L)^2), whereas min J_Q alone and min J_V' alone run to -infinity.  Gradient descent, own code.
# usage: a9_twoshape.py L K nu nsamp steps seeds [local]
import sys, time, numpy as np
import jax, jax.numpy as jnp
jax.config.update('jax_enable_x64', True)
from pool import Design, make_pool
from geom import Shape, nb, CORN
L, K, nu, ns, steps, seeds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
local = len(sys.argv) > 7
c = (1, 1)
D = Design(L, K, nu, g0=0.0)
D2 = Design(L, K, nu, g0=0.0, ks={cc: K+(cc == c) for cc in CORN}, us=[D.u])
sh, sh2 = D.sh, D2.sh
P1, P2 = make_pool(D, 2*ns, seed=1, procs=6), make_pool(D2, 2*ns, seed=2, procs=6)
S1, b1, k1 = map(jnp.array, P1[:3]); S2, b2, k2 = map(jnp.array, P2[:3])
Z, Z2 = sh.Z, sh2.Z
iz = {z: i for i, z in enumerate(Z)}; R = sh.front[c]
ir = np.array([iz[x] for x in R]); nz, n2, nr = len(Z), len(Z2), len(R)
AC = np.array([[1.0 if y in nb(z) else 0.0 for y in R] for z in Z2])
E2 = np.zeros((n2, nz))                         # embedding of Z' cap Z
for i, z in enumerate(Z2):
    if z in iz: E2[i, iz[z]] = 1
AC, E2 = jnp.array(AC), jnp.array(E2)
ER = jnp.array(np.eye(nz)[:, ir])
m = nz//3
near = np.array([1.0 if (z in R or min(abs(z[0]-x[0])+abs(z[1]-x[1]) for x in R) <= 6) else 0.0 for z in Z])
mask = jnp.array(near) if local else jnp.ones(nz)
def ext(p):
    R0 = (p['R']+p['R'].T)/2*jnp.outer(mask, mask)
    al, be, B = p['al']*mask, p['be']*mask, p['B']*mask[:, None]
    Th = R0+1j*(2*(jnp.outer(al, al)+jnp.outer(be, be))+B@B.T)
    return Th, al+1j*be
def cut(Th, rho, vr):
    DR = jnp.diag(vr)-ER.T@Th@ER                # front sites are not neighbours of each other
    C = AC-E2@Th@ER
    X = jnp.linalg.solve(DR, jnp.concatenate([C.T, (ER.T@rho)[:, None]], 1))
    return E2@Th@E2.T+C@X[:, :-1], E2@rho-C@X[:, -1]
def J(Th, rho, S, b, k):
    r = jnp.linalg.solve(jnp.eye(len(rho))-1j*Th, rho)
    x = jnp.linalg.solve(S-Th[None], b.astype(complex)[..., None])[..., 0]
    X = k+(b*x).sum(1); t = (x@rho)/(X+1j)
    return jnp.log((abs(t)**2).mean())-jnp.log((abs(r)**2).sum()), jnp.log(jnp.median(abs(t)**2))-jnp.log((abs(r)**2).sum())
def both(p, sl):
    Th, rho = ext(p); vr = 5*jnp.tanh(p['v'])
    Th2, rho2 = cut(Th, rho, vr)
    return J(Th, rho, S1[sl], b1[sl], k1[sl]), J(Th2, rho2, S2[sl], b2[sl], k2[sl])
TR, TE = slice(0, ns), slice(ns, 2*ns)
def loss(p, mode):
    (a, _), (b, _) = both(p, TR)
    return jnp.where(mode == 0, 0.5*jnp.logaddexp(2*a, 2*b), jnp.where(mode == 1, a, b))
vg = jax.jit(jax.value_and_grad(loss)); ev = jax.jit(lambda p: both(p, TE))
print('L %d K %d nu %.2f |Z| %d |Z\'| %d eps %.1e samples %d local %d; (log L)^2 = %.1f' % (L, K, nu, nz, n2, D.eps, ns, local, np.log(L)**2), flush=True)
def start(rng, kind):
    p = dict(R=rng.normal(size=(nz, nz)), B=rng.normal(size=(nz, m))*0.1, al=rng.normal(size=nz)*0.3, be=rng.normal(size=nz)*0.3, v=rng.normal(size=nr)*0.4)
    if kind == 'closed':
        cols = []
        for i in range(nr-1):
            q = np.zeros(nz); q[iz[R[i]]] = q[iz[R[i+1]]] = 1; cols.append(q)
        U, _ = np.linalg.qr(np.array(cols).T)
        alt = np.zeros(nz)
        for i, x in enumerate(R): alt[iz[x]] = (-1)**i
        p['R'] = 1e4*U@U.T+0.1*p['R']; p['B'] = 0.01*p['B']; p['al'] = 0.3*alt+0.01*p['al']; p['be'] = 0.01*p['be']
    return {k: jnp.array(v) for k, v in p.items()}
for mode, name in ((0, 'max(J_Q,J_V\')'), (1, 'J_Q alone   '), (2, 'J_V\' alone  ')):
    for sd in range(seeds):
        kind = 'closed' if sd % 2 else 'rand'
        p = start(np.random.default_rng(100+sd), kind)
        ms = {k: jnp.zeros_like(v) for k, v in p.items()}; vs = dict(ms); t0 = time.time(); best = (1e9, p); tr = []
        for it in range(1, steps+1):
            lr = 0.02*0.02**(it/steps)
            f, g = vg(p, mode)
            if not np.isfinite(float(f)): break
            if float(f) < best[0]: best = (float(f), p)
            if it % max(1, steps//6) == 0: tr.append(round(float(f), 1))
            ms = {k: 0.9*ms[k]+0.1*g[k] for k in p}; vs = {k: 0.999*vs[k]+0.001*g[k]**2 for k in p}
            p = {k: p[k]-lr*(ms[k]/(1-0.9**it))/(jnp.sqrt(vs[k]/(1-0.999**it))+1e-12) for k in p}
        (a, am), (b, bm) = ev(best[1]); Th, _ = ext(best[1])
        print('  minimise %s start %-6s: path %s | fresh samples: J_Q %.1f (median %.1f)  J_V\' %.1f (median %.1f)  ||Theta|| %.1e  %.0f s'
              % (name, kind, tr, a, am, b, bm, np.linalg.norm(np.asarray(Th), 2), time.time()-t0), flush=True)
