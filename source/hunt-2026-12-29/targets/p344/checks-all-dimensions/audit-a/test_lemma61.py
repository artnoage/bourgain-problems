"""
Sanity test of Lemma 6.1 / Cor 6.2 / Cor 6.3 (RESULT.md): maximise
   P_1(prod v_l^a)(0) / prod (P_1 v_l(0))^a
over families of thickened planks/tubes  v_l = sum_m c_m exp(-|A_m(x-p_m)|^2/2),
where ker A_m is spanned by vectors at distance <= mu from prescribed directions (then (6.1) holds with varpi=0, C_1=1..sqrt n).
By scaling t=1.  wmin = smallest width of a tube (number of scales ~ log 1/wmin).
"""
import jax, jax.numpy as jnp, numpy as np, sys, time
jax.config.update("jax_enable_x64", False)

def make(n, fam, a, wmin, mu, Npts, box=6.0):
    """fam: list of index lists: fam[l] = directions in which v_l is almost constant"""
    ax = np.linspace(-box, box, Npts)
    grid = np.stack(np.meshgrid(*([ax] * n), indexing='ij'), -1).reshape(-1, n)
    w = np.exp(-np.sum(grid ** 2, 1) / 4) ; w /= w.sum()
    grid = jnp.array(grid, dtype=jnp.float32); w = jnp.array(w, dtype=jnp.float32)
    comp = [[j for j in range(n) if j not in f] for f in fam]

    def Qs(par, l):
        f, c = fam[l], comp[l]
        # directions: e_j + mu*tanh-bounded perturbation in the complementary coordinates
        T = mu * par['dir'][l] / jnp.sqrt(1 + jnp.sum(par['dir'][l] ** 2, axis=-1, keepdims=True))   # (M, len f, len c)
        # rows of A: x_c - sum_f T[f,c] x_f   (vanish on the perturbed directions)
        M = T.shape[0]
        A = jnp.zeros((M, len(c), n))
        A = A.at[:, jnp.arange(len(c)), jnp.array(c)].set(1.0)
        for q, j in enumerate(f):
            A = A.at[:, jnp.arange(len(c)), j].set(-T[:, q, :])
        width = wmin + jnp.exp(par['w'][l])                       # (M, len c)
        A = A / width[:, :, None]
        return A

    def logratio(par):
        lhs = 0.0; rhs = 0.0
        for l in range(len(fam)):
            A = Qs(par, l)                                       # M x r x n
            cpt = jax.nn.softmax(par['c'][l])
            p = par['p'][l]                                      # M x n
            y = jnp.einsum('mrn,gn->gmr', A, grid) - jnp.einsum('mrn,mn->mr', A, p)[None]
            v = jnp.exp(-0.5 * jnp.sum(y ** 2, -1)) @ cpt
            lhs = lhs + a * jnp.log(v + 1e-30)
            # evolution at x=0,t=1: E exp(-|A(sqrt2 g - p)|^2/2) = det(I+2AA^T)^(-1/2) exp(-1/2 q^T (I+2AA^T)^{-1} q), q=Ap
            G = jnp.eye(A.shape[1])[None] + 2 * jnp.einsum('mrn,msn->mrs', A, A)
            q = jnp.einsum('mrn,mn->mr', A, p)
            ex = -0.5 * jnp.einsum('mr,mr->m', q, jnp.linalg.solve(G, q[..., None])[..., 0])
            Pv = jnp.sum(cpt * jnp.exp(ex) / jnp.sqrt(jnp.linalg.det(G)))
            rhs = rhs + a * jnp.log(Pv + 1e-30)
        m = jnp.max(lhs)
        return m + jnp.log(jnp.sum(w * jnp.exp(lhs - m))) - rhs
    return jax.jit(logratio), jax.jit(jax.value_and_grad(logratio)), comp

def run(n, fam, a, wmin, mu, Npts, M=6, starts=6, steps=250, lr=0.05, seed=0, box=6.0):
    f, vg, comp = make(n, fam, a, wmin, mu, Npts, box)
    rng = np.random.default_rng(seed); best = -9; init_best = -9
    for st in range(starts):
        par = dict(p=[jnp.array(rng.normal(size=(M, n)) * 1.2) for _ in fam],
                   dir=[jnp.array(rng.normal(size=(M, len(fam[l]), len(comp[l])))) for l in range(len(fam))],
                   w=[jnp.array(rng.uniform(np.log(wmin), 0.5, size=(M, len(comp[l])))) for l in range(len(fam))],
                   c=[jnp.array(rng.normal(size=M)) for _ in fam])
        m1 = jax.tree.map(jnp.zeros_like, par); m2 = jax.tree.map(jnp.zeros_like, par)
        val0 = float(f(par)); init_best = max(init_best, val0)
        for k in range(1, steps + 1):
            v, g = vg(par)
            m1 = jax.tree.map(lambda m, x: 0.9 * m + 0.1 * x, m1, g); m2 = jax.tree.map(lambda m, x: 0.99 * m + 0.01 * x * x, m2, g)
            par = jax.tree.map(lambda q, m, s: q + lr * (m / (1 - 0.9 ** k)) / (jnp.sqrt(s / (1 - 0.99 ** k)) + 1e-8), par, m1, m2)
        best = max(best, float(f(par)))
    return float(np.exp(init_best)), float(np.exp(best))

if __name__ == '__main__':
    t0 = time.time()
    which = sys.argv[1]
    if which == '3':
        for a1, mus in ((0.7, (0.02, 0.1, 0.3)), (0.9, (0.02, 0.1, 0.3))):
            for mu in mus:
                for wmin in (0.5, 0.25):
                    r = run(3, [[0], [1], [2]], a1 / 2, wmin, mu, 48, starts=4, steps=200)
                    print('n=3 k=3 tubes             a=%.2f/2 mu=%.2f wmin=%.2f  best random %.4f  best after ascent %.4f' % (a1, mu, wmin, *r), int(time.time() - t0), flush=True)
                    r = run(3, [[0, 1], [2]], a1, wmin, mu, 48, starts=4, steps=200)
                    print('n=3 k=2 planks(0,1)+tube  a=%.2f   mu=%.2f wmin=%.2f  best random %.4f  best after ascent %.4f' % (a1, mu, wmin, *r), int(time.time() - t0), flush=True)
    else:
        for a1, mus in ((0.7, (0.02, 0.1, 0.3)), (0.9, (0.02, 0.1))):
            for mu in mus:
                for wmin in (0.7,):
                    r = run(4, [[0, 1], [2], [3]], a1 / 2, wmin, mu, 22, box=5.5, M=5, starts=3, steps=150)
                    print('n=4 k=3 planks(0,1)+2 tubes a=%.2f/2 mu=%.2f wmin=%.2f  best random %.4f  best after ascent %.4f' % (a1, mu, wmin, *r), int(time.time() - t0), flush=True)
