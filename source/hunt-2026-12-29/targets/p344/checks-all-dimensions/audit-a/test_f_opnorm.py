"""
Item (f) for ARBITRARY functions (not only exponential sums).

Torus of side N^2, frequency lattice Z^n, k = (k', k_n); s = k'/N; caps: |s_i - s0_i| < 1, |k_n - |s|^2| < 1, s0 in Z^d (N^d caps).
P_theta = multiplier with symbol prod_i (1-|s_i-s0_i|)_+ (1-|k_n-|s|^2|)_+.
D_p(N) = norm of A: l^2_theta(L^p) -> L^p, (u_theta) -> sum_theta P_theta u_theta.
Up to constants independent of N this is the best constant in (1.1) for functions on the torus of side N^2.
Discrete L^p norms (oversampling 1.5); the discrete adjoint is exact, so the ascent (Boyd's power method) is monotone.
Printed: D_p(N)^p for the starting configuration and after the ascent.  A test, not a proof.
"""
import numpy as np, scipy.fft as sf, itertools, sys, time

class Model:
    def __init__(self, n, N, os=1.5):
        self.n, self.N, d = n, N, n - 1
        self.d = d
        self.lo = -(N // 2); s0 = np.arange(N) + self.lo
        kmin = N * (s0[0] - 1) + 1; kmax = N * (s0[-1] + 1) - 1
        smax2 = d * max(abs(kmin), abs(kmax)) ** 2 / N ** 2
        self.kmin = kmin; self.Gx = sf.next_fast_len(int(np.ceil(os * (kmax - kmin + 1))))
        self.Gn = sf.next_fast_len(int(np.ceil(os * (smax2 + 3)))); self.knmin = -1
        self.shape = (self.Gx,) * d + (self.Gn,)
        self.caps = []
        w = 2 * N - 1
        self.gx = sf.next_fast_len(int(np.ceil(os * w)))
        maxh = 0; tmp = []
        for c in itertools.product(range(N), repeat=d):
            c0 = np.array([s0[i] for i in c])
            ks = [np.arange(N * (x - 1) + 1, N * (x + 1)) for x in c0]
            S2 = 0; Psi = 1.0
            for i, kk in enumerate(ks):
                sh = [1] * d; sh[i] = w
                S2 = S2 + (kk.reshape(sh) / N) ** 2
                Psi = Psi * np.maximum(0, 1 - np.abs(kk.reshape(sh) / N - c0[i]))
            lo_n = int(np.floor(S2.min())); hi_n = int(np.ceil(S2.max()))
            kn = np.arange(lo_n, hi_n + 1)
            a = Psi[..., None] * np.maximum(0, 1 - np.abs(kn - S2[..., None]))
            maxh = max(maxh, len(kn))
            tmp.append((c0, a.astype(np.float32), [int(kk[0]) - kmin for kk in ks], lo_n - self.knmin))
        self.gn = sf.next_fast_len(int(np.ceil(os * maxh)))
        self.caps = tmp
        self.cshape = (self.gx,) * d + (self.gn,)

    def sweep(self, ghat, p):
        """from ghat (dual function) to normalised u and Fhat = sum P_theta u_theta"""
        pp = p / (p - 1); Fhat = np.zeros(self.shape, np.complex64); T2 = 0.0; gc = np.prod(self.cshape)
        ts = []
        for c0, a, o, on in self.caps:
            sl = tuple(slice(x, x + a.shape[0]) for x in o) + (slice(on, on + a.shape[-1]),)
            blk = np.zeros(self.cshape, np.complex64)
            cs = tuple(slice(0, x) for x in a.shape)
            blk[cs] = a * ghat[sl]
            v = sf.ifftn(blk, workers=8, overwrite_x=True) * gc
            m = np.abs(v)
            t = float(np.mean(m.astype(np.float64) ** pp)) ** (1 / pp)
            ts.append(t)
            if t == 0: continue
            T2 += t * t
            m = np.maximum(m, 1e-30 * max(1.0, t))
            u = v * m ** (pp - 2) * t ** (2 - pp)
            uh = sf.fftn(u, workers=8, overwrite_x=True) / gc
            Fhat[sl] += a * uh[cs]
        return Fhat / np.sqrt(T2), np.array(ts) / np.sqrt(T2)

    def norm_and_dual(self, Fhat, p):
        G = np.prod(self.shape)
        F = sf.ifftn(Fhat, workers=8) * G
        m = np.abs(F)
        val = float(np.mean(m.astype(np.float64) ** p))
        g = F * np.maximum(m, 1e-30) ** (p - 2) / val ** ((p - 1) / p)
        return val, sf.fftn(g.astype(np.complex64), workers=8, overwrite_x=True) / G

    def starts(self, rng, which):
        d = self.d
        for name in which:
            gh = np.zeros(self.shape, np.complex64)
            for c0, a, o, on in self.caps:
                sl = tuple(slice(x, x + a.shape[0]) for x in o) + (slice(on, on + a.shape[-1]),)
                if name in ('flat', 'plane', 'random signs'):
                    if name == 'plane' and c0[0] != 0: continue
                    z = 1.0 if name != 'random signs' else rng.choice([-1.0, 1.0])
                    k = [int(self.N * x) - self.kmin for x in c0] + [int(np.sum(c0 ** 2)) - self.knmin]
                    gh[tuple(k)] += z
                elif name == 'bush':
                    gh[sl] += a
                elif name == 'bush, random signs':
                    gh[sl] += a * rng.choice([-1.0, 1.0])
                elif name == 'one random tube per cap':
                    x = rng.random(self.n); ph = 1.0
                    for i in range(self.n):
                        sh = [1] * self.n; sh[i] = a.shape[i]
                        ph = ph * np.exp(2j * np.pi * x[i] * np.arange(a.shape[i])).reshape(sh)
                    gh[sl] += a * ph
                elif name == 'noise':
                    gh[sl] += a * (rng.normal(size=a.shape) + 1j * rng.normal(size=a.shape))
            yield name, gh

    def ascend(self, gh, p, iters, tol=2e-5, tmax=1e9):
        hist = []; t0 = time.time()
        for it in range(iters):
            Fh, ts = self.sweep(gh, p)
            val, gh = self.norm_and_dual(Fh, p)
            hist.append(val)
            if it > 5 and hist[-1] - hist[-2] < tol * hist[-1]: break
            if time.time() - t0 > tmax: break
        return hist, ts

if __name__ == '__main__':
    n = int(sys.argv[1]); Ns = [int(x) for x in sys.argv[2].split(',')]; ps = [float(eval(x)) for x in sys.argv[3].split(',')]
    iters = int(sys.argv[4]); tmax = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
    rng = np.random.default_rng(3); t0 = time.time()
    allst = ('flat', 'plane', 'random signs', 'bush', 'bush, random signs', 'one random tube per cap', 'noise')
    if len(sys.argv) > 6: allst = tuple(allst[int(i)] for i in sys.argv[6].split(','))
    for N in Ns:
        M = Model(n, N)
        for p in ps:
            res = []; best = 0
            for name, gh in M.starts(rng, allst):
                h, ts = M.ascend(gh, p, iters, tmax=tmax)
                assert all(h[i + 1] >= h[i] * (1 - 2e-4) for i in range(len(h) - 1)), h
                best = max(best, h[-1]); res.append('%s %.3f->%.3f(%d)' % (name, h[0], h[-1], len(h)))
            print('n=%d N=%2d p=%.3f grid %s caps %d: max %.3f : ' % (n, N, p, 'x'.join(map(str, M.shape)), len(M.caps), best), ' | '.join(res), ' [%ds]' % (time.time() - t0), flush=True)
