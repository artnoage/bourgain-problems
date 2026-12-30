"""gamma_W for densities that vanish on open dense sets (normalised indicator of a fat Cantor set) and for two narrow bumps; sanity check of Theorem 1."""
import numpy as np
from multiprocessing import Pool

def cantor_sampler(lo, hi, depth, lam):
    # fat Cantor set: at generation n a middle gap of relative length lam*2^-n ; sampling the uniform law on it: binary digits
    def samp(rng, W):
        a = np.full(W, lo); L = np.full(W, hi - lo)
        for n in range(depth):
            g = lam * 2.0 ** (-n)
            half = L * (1 - g) / 2
            d = rng.integers(0, 2, W)
            a = a + d * (half + L * g); L = half
        return a + L * rng.random(W)
    return samp

def gammaW(args):
    W, name, E, nsteps, seed = args
    rng = np.random.default_rng(seed)
    if name == 'cantor[-1,1]': samp = cantor_sampler(-1.0, 1.0, 30, 0.6)
    elif name == 'cantor[-.5,.5]': samp = cantor_sampler(-0.5, 0.5, 30, 0.6)
    elif name == 'bumps+-1 width .02': samp = lambda r, W: r.choice([-1.0, 1.0], W) + 0.02 * r.random(W)
    J = np.zeros((W, W))
    for i in range(W): J[i, (i + 1) % W] = J[(i + 1) % W, i] = 1
    Q = np.linalg.qr(rng.normal(size=(2 * W, W)))[0]; acc = np.zeros(W); blocks = []
    for j in range(nsteps):
        v = samp(rng, W)
        Q = np.vstack([(E - v)[:, None] * Q[:W] - J @ Q[:W] - Q[W:], Q[:W]])
        if j % 3 == 2:
            Q, R = np.linalg.qr(Q); acc += np.log(np.abs(np.diag(R)))
        if (j + 1) % (nsteps // 10) == 0: blocks.append(acc[-1]); acc = np.zeros(W)
    b = np.array(blocks) / (nsteps // 10)
    return W, name, E, b.mean(), b.std() / np.sqrt(len(b))

if __name__ == '__main__':
    jobs = [(W, nm, E, 150000 if W <= 12 else 90000, 11) for nm in ('cantor[-1,1]', 'cantor[-.5,.5]', 'bumps+-1 width .02') for E in (0.3,) for W in (3, 4, 6, 8, 12, 16)]
    with Pool(8) as P:
        for W, nm, E, g, e in P.imap(gammaW, jobs):
            print('%-20s E=%.1f W=%2d  gamma_W = %.5f +- %.5f   W*gamma_W = %.3f' % (nm, E, W, g, e, W * g), flush=True)
