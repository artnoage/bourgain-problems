# Attack on the cell inequality (Theorem 6.3 / property (C2)) and, on the way, on the whole chain of Sections 2-5:
# maximise  theta(Theta, rho) = E |mu| |t|^2 / E |t|^2  over exteriors (Theta symmetric, Im Theta >= 0 compatible with the source),
# by gradient ascent on a training pool, then evaluate on a fresh pool.  mu from the bounded Cauchy transform h of 6.1 for a set F
# with gaps on all scales at every value of the design.
import os, sys, time, pickle
import numpy as np
import jax, jax.numpy as jnp
jax.config.update('jax_enable_x64', True)
from pool import Design, make_pool

def build(D):
    iv = jnp.array(D.iv)
    def h(z):
        G1 = 0.5*(jnp.log(iv[None, :, 1]-z[:, None])-jnp.log(iv[None, :, 0]-z[:, None])).sum(1)
        w = jnp.exp(G1); return jnp.pi*(w-1)/(w+1)
    nz = len(D.sh.Z); m = nz//3; sig = D.sig
    def exterior(p):
        R = (p['R']+p['R'].T)/2
        al, be = p['al'], p['be']
        Im = 2*(jnp.outer(al, al)+jnp.outer(be, be))+p['B']@p['B'].T
        return R+1j*Im, al+1j*be
    def stats(p, S, b, cal, cs, Ns):
        Th, rho = exterior(p)
        x = jnp.linalg.solve(S-Th[None], b.astype(complex)[..., None])[..., 0]
        bGb = (b*x).sum(1); bGr = x@rho
        X = cal+bGb
        t = bGr/(X+1j)
        z1 = cs+sig*X; z2 = cs+1j*sig
        mu = (X+1j)/(X-1j)*(h(z1)-h(z2))/(2j*jnp.pi*Ns)
        return jnp.abs(mu), jnp.abs(t)**2, X
    def theta(p, *a):
        mu, t2, X = stats(p, *a)
        return (mu*t2).mean()/t2.mean()
    return exterior, stats, theta, nz, m

def init(rng, nz, m, kind, D):
    p = dict(R=rng.normal(size=(nz, nz))*1.0, B=rng.normal(size=(nz, m))*0.1, al=rng.normal(size=nz)*0.3, be=rng.normal(size=nz)*0.3)
    if kind == 'zero': p = {k: 0.02*v for k, v in p.items()}
    if kind == 'closed':    # Theta large on span{d_{x_i}+d_{x_{i+1}}} at the four fronts and on the side sites, source on alternating vectors
        sh = D.sh; ix = {z: i for i, z in enumerate(sh.Z)}
        cols = []; alt = np.zeros(nz)
        for k, (c, f) in enumerate(sh.front.items()):
            for i in range(len(f)-1):
                q = np.zeros(nz); q[ix[f[i]]] = q[ix[f[i+1]]] = 1; cols.append(q)
            for i, x in enumerate(f): alt[ix[x]] = (-1)**i*(1 if k == 0 else 0.3)
        for z in sh.side: q = np.zeros(nz); q[ix[z]] = 1; cols.append(q)
        U, sv, _ = np.linalg.svd(np.array(cols).T, full_matrices=False)
        U = U[:, sv > 1e-9]
        p = dict(R=300*U@U.T+rng.normal(size=(nz, nz))*0.05, B=rng.normal(size=(nz, m))*0.01, al=alt*0.3+rng.normal(size=nz)*0.01, be=rng.normal(size=nz)*0.01)
    return {k: jnp.array(v) for k, v in p.items()}

def main():
    L, K, nu, ntr, nte, steps = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    kinds = sys.argv[7].split(','); lr = float(sys.argv[8]) if len(sys.argv) > 8 else 0.03
    D = Design(L, K, nu)
    t0 = time.time()
    fn = 'pool_%d_%d_%g_%d_%d.pkl' % (L, K, nu, ntr, nte)
    if os.path.exists(fn): P, T = pickle.load(open(fn, 'rb'))
    else:
        P = make_pool(D, ntr, seed=1, procs=6); T = make_pool(D, nte, seed=2, procs=6)
        pickle.dump((P, T), open(fn, 'wb'))
    print('L %d K %d nu %.2f eps %.1e sigma %.1e ||A0^-1|| %.2g c_Phi %.3f pools %d %d (%.0f s)' % (L, K, nu, D.eps, D.sig, D.nrm, D.cPhi, ntr, nte, time.time()-t0), flush=True)
    exterior, stats, theta, nz, m = build(D)
    st = jax.jit(stats)
    def evalp(p, A, bs=250):
        mu, t2, X = [np.concatenate(v) for v in zip(*[tuple(map(np.asarray, st(p, *[a[k:k+bs] for a in A]))) for k in range(0, len(A[0]), bs)])]
        th = (mu*t2).mean()/t2.mean()
        rng = np.random.default_rng(0); bt = []
        for _ in range(200):
            i = rng.integers(0, len(mu), len(mu)); bt.append((mu[i]*t2[i]).mean()/t2[i].mean())
        return th, np.std(bt), np.median(mu), np.median(abs(X)), t2.mean(), np.median(t2)
    vg = jax.jit(jax.value_and_grad(lambda p, *a: jnp.log(theta(p, *a))))
    for kind in kinds:
        seed = abs(hash(kind)) % 1000 if False else sum(map(ord, kind))
        rng = np.random.default_rng(seed)
        p = init(rng, nz, m, kind.rstrip('0123456789'), D)
        r0 = evalp(p, T)
        ms = {k: jnp.zeros_like(v) for k, v in p.items()}; vs = {k: jnp.zeros_like(v) for k, v in p.items()}
        bs = min(250, ntr); t0 = time.time()
        for it in range(1, steps+1):
            i = rng.integers(0, ntr, bs)
            f, g = vg(p, *[a[i] for a in P])
            if not np.isfinite(float(f)): print('nan'); break
            for k in p:
                ms[k] = 0.9*ms[k]+0.1*g[k]; vs[k] = 0.999*vs[k]+0.001*g[k]**2
                p[k] = p[k]+lr*(ms[k]/(1-0.9**it))/(jnp.sqrt(vs[k]/(1-0.999**it))+1e-10)
        r1, r2 = evalp(p, P), evalp(p, T)
        Th, rho = exterior(p)
        print('  %-8s start theta %.4f(+-%.4f) | after %d steps: train %.4f, TEST %.4f(+-%.4f), med|mu| %.1e, med|X| %.1e, E t^2 %.1e med t^2 %.1e, ||Theta|| %.1e, %.0f s'
              % (kind, r0[0], r0[1], steps, r1[0], r2[0], r2[1], r2[2], r2[3], r2[4], r2[5], np.linalg.norm(np.asarray(Th), 2), time.time()-t0), flush=True)
        pickle.dump({k: np.asarray(v) for k, v in p.items()}, open('ext_%d_%d_%s.pkl' % (L, K, kind), 'wb'))
if __name__ == '__main__': main()
