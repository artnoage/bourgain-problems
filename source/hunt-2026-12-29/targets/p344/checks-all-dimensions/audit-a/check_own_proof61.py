"""
Check of the identity for (d_sigma - Delta')W / W in Section 7.1 of AUDIT.md (own proof of Lemma 6.1), and of the algebraic inequalities used there.
v_l = positive, h_{jl}, h_{j0} = signed sums of gaussians evolving by the heat equation (coordinates of Delta'); automatic differentiation, double precision.
"""
import jax, jax.numpy as jnp, numpy as np
jax.config.update("jax_enable_x64", True)
rng = np.random.default_rng(0)
def gauss_sum(c, p, tau):
    def f(s, y):
        T = s + tau
        return jnp.sum(c * T ** (-len(y) / 2) * jnp.exp(-jnp.sum((y - p) ** 2, 1) / (4 * T)))
    return f
worst = 0; worst_ineq = np.inf
for trial in range(40):
    n = int(rng.integers(2, 5)); k = int(rng.integers(2, n + 1)); a = rng.uniform(0.3, 0.98) / (k - 1)
    iota = np.concatenate([np.arange(k), rng.integers(0, k, n - k)])
    v = [gauss_sum(jnp.array(rng.exponential(size=4)), jnp.array(rng.normal(size=(4, n))), jnp.array(rng.uniform(0.2, 1, 4))) for _ in range(k)]
    # phi_{jl} = h_{jl}/v_{iota(j)}, |phi| <= C1 enforced by h = sum of the same gaussians with coefficients in [-C1,C1]
    C1 = 2.0
    data = []
    for j in range(n):
        c = np.array(v[iota[j]].__closure__[0].cell_contents)  # coefficients (closure order: c, p, tau)
        p = v[iota[j]].__closure__[1].cell_contents; tau = v[iota[j]].__closure__[2].cell_contents
        data.append([gauss_sum(jnp.array(c * rng.uniform(-C1, C1, 4)), p, tau) for _ in range(n)])
    eta = rng.uniform(0.1, 1) / (8 * n ** 2 * C1 ** 2)
    def logW(s, y):
        L = sum(a * jnp.log(f(s, y)) for f in v)
        return L - eta * sum((data[j][l](s, y) / v[iota[j]](s, y)) ** 2 for j in range(n) for l in range(n))
    W = lambda s, y: jnp.exp(logW(s, y))
    s0, y0 = 0.3, jnp.array(rng.normal(size=n))
    lhs = (jax.grad(W, 0)(s0, y0) - jnp.trace(jax.hessian(W, 1)(s0, y0))) / W(s0, y0)
    X = jnp.stack([jax.grad(lambda y: jnp.log(f(s0, y)))(y0) for f in v])
    phi = np.zeros((n, n)); dphi = np.zeros((n, n, n))
    for j in range(n):
        for l in range(n):
            g = lambda y: data[j][l](s0, y) / v[iota[j]](s0, y)
            phi[j, l] = g(y0); dphi[j, l] = jax.grad(g)(y0)
    assert np.abs(phi).max() <= C1 + 1e-9
    Q = a * jnp.sum(X ** 2, 0) - a ** 2 * jnp.sum(X, 0) ** 2
    Y2 = np.sum(dphi ** 2); V = np.einsum('jl,jlm->m', phi, dphi); X2 = float(jnp.sum(X ** 2))
    cross = sum(phi[j, l] * dphi[j, l] @ np.array(X[iota[j]]) for j in range(n) for l in range(n))
    rhs = jnp.sum(Q) + 2 * eta * Y2 - 4 * eta * cross + 4 * eta * a * np.array(jnp.sum(X, 0)) @ V - 4 * eta ** 2 * V @ V
    worst = max(worst, abs(float(lhs - rhs)) / (abs(float(rhs)) + X2 + Y2))
    # inequality: >= sum Q_j + eta Y^2/2 - C' eta X^2 ;  Q >= cQ |x|^2 - CQ x_{l0}^2
    Cp = 8 * n ** 2 * C1 ** 2 * (1 + a * a * k)
    worst_ineq = min(worst_ineq, float(rhs - (jnp.sum(Q) + eta * Y2 / 2 - Cp * eta * X2)))
    b = a * (k - 1); cQ = a * (1 - b) / 2; CQ = a * a * (1 + b) / (1 - b)
    for j in range(n):
        x = np.array(X[:, j]); worst_ineq = min(worst_ineq, float(Q[j] - (cQ * np.sum(x ** 2) - CQ * x[iota[j]] ** 2)))
    x = rng.normal(size=(20000, k)); q = a * np.sum(x ** 2, 1) - a * a * np.sum(x, 1) ** 2
    worst_ineq = min(worst_ineq, float(np.min(q - (cQ * np.sum(x ** 2, 1) - CQ * x[:, 0] ** 2))))
print('relative error of the identity for (d_sigma-Delta\')W/W: %.2e ;  smallest slack of the inequalities (must be >= 0): %.2e' % (worst, worst_ineq))
