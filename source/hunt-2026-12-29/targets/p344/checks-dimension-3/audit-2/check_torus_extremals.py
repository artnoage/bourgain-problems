"""Attempt to break Theorem 1 numerically (referee): periodic examples.

F(x,t) = sum_{k in {-N..N}^2} a_k e(k.x + |k|^2 t) on T^3.  Theorem 1 implies  ||F||_{L^p(T^3)} <= C_p ||a||_2 for p<4,
uniformly in N, and ||F||_4 ~ (log N)^{1/4} ||a||_2 is attained by a = 1 on the box.

(1) a = 1: tensor product, F = D(x1,t) D(x2,t); compute  int |F|^p / (#k)^{p/2} for large N.
(2) local maximisation of ||F||_p / ||a||_2 by the monotone iteration a <- coefficients of |F|^{p-2}F (random and constant starts).
(3) a supported on a line, on a parabola-like curve, on a sublattice union (several bushes: translates), random signs.
Numerical evidence only.
"""
import numpy as np

rng = np.random.default_rng(7)


def part1():
    print("(1) constant coefficients: int|F|^p / N1^p with N1 = 2N+1")
    ps = (3.0, 3.5, 3.8, 4.0)
    print("   N   " + "   ".join(f"p={p}" for p in ps))
    for N in (4, 8, 16, 32, 64, 128, 256, 512):
        k = np.arange(-N, N + 1)
        nx = 8 * (2 * N + 1)
        nx = int(2**np.ceil(np.log2(nx)))
        # t in [0,1], |D|^p has t-frequencies up to ~ p N^2/2; sample t uniformly at random (Monte Carlo) for big N
        nt_full = 16 * N * N
        if nt_full <= 70000:
            ts = (np.arange(nt_full) + 0.5) / nt_full
            wts = np.full(len(ts), 1 / len(ts))
        else:
            # stratified sampling
            m = 60000
            ts = (np.arange(m) + rng.random(m)) / m
            wts = np.full(m, 1 / m)
        out = {p: 0.0 for p in ps}
        for s in range(0, len(ts), 512):
            tt = ts[s:s + 512]
            c = np.exp(2j * np.pi * np.outer(tt, k.astype(float)**2))
            buf = np.zeros((len(tt), nx), complex)
            buf[:, k % nx] = c
            D = np.abs(np.fft.ifft(buf, axis=1) * nx)
            for p in ps:
                out[p] += float((wts[s:s + 512] * ((D**p).mean(1))**2).sum())
        print(f"{N:5d}  " + "  ".join(f"{out[p] / (2 * N + 1)**p:7.4f}" for p in ps))


class Torus:
    def __init__(self, N):
        self.N = N
        k = np.arange(-N, N + 1)
        self.K1, self.K2 = np.meshgrid(k, k, indexing='ij')
        self.tau = self.K1**2 + self.K2**2
        self.nx = int(2**np.ceil(np.log2(4 * (2 * N + 1))))
        self.nt = int(2**np.ceil(np.log2(4 * (2 * N * N + 1))))

    def synth(self, a):
        h = np.zeros((self.nx, self.nx, self.nt), complex)
        h[self.K1 % self.nx, self.K2 % self.nx, self.tau % self.nt] = a
        return np.fft.ifftn(h) * h.size

    def analyse(self, F):
        h = np.fft.fftn(F) / F.size
        return h[self.K1 % self.nx, self.K2 % self.nx, self.tau % self.nt]

    def ratio(self, a, p):
        F = self.synth(a)
        return float((np.abs(F)**p).mean()**(1 / p) / np.sqrt((np.abs(a)**2).sum()))

    def maximise(self, a, p, it=60):
        a = a / np.sqrt((np.abs(a)**2).sum())
        val = 0
        for _ in range(it):
            F = self.synth(a)
            A = np.abs(F)
            new = float((A**p).mean()**(1 / p))
            b = self.analyse(A**(p - 2) * F)
            a = b / np.sqrt((np.abs(b)**2).sum())
            if abs(new - val) < 1e-7:
                val = new
                break
            val = new
        return val, a


def part23():
    ps = (3.0, 3.5, 3.8, 4.0)
    print("(2) local maxima of ||F||_p/||a||_2 (best of constant start and 4 random starts)")
    print("   N   " + "   ".join(f"p={p}" for p in ps))
    for N in (1, 2, 3, 4, 6, 8):
        T = Torus(N)
        res = []
        for p in ps:
            best = 0
            starts = [np.ones(T.tau.shape, complex)]
            for _ in range(4 if N <= 4 else 1):
                starts.append(rng.standard_normal(T.tau.shape) + 1j * rng.standard_normal(T.tau.shape))
            for a in starts:
                v, _ = T.maximise(a, p, it=40 if N <= 4 else 20)
                best = max(best, v)
            res.append(best)
        print(f"{N:5d}  " + "  ".join(f"{v:7.4f}" for v in res), flush=True)
    print("(3) special coefficient sets, N = 8: ratio ||F||_p/||a||_2")
    T = Torus(8)
    K1, K2 = T.K1, T.K2
    sets = {
        'box': np.ones(K1.shape),
        'line': (K2 == 0) * 1.0,
        'parabola': (K2 == K1**2 // 2 - 4) * 1.0,
        'circle-ish': (np.abs(K1**2 + K2**2 - 50) <= 0) * 1.0,
        'signs': rng.choice([-1.0, 1.0], size=K1.shape),
        'two translates (2 bushes)': 1 + np.exp(2j * np.pi * (0.37 * K1 + 0.21 * K2 + 0.123 * T.tau)),
        '8 bushes': sum(np.exp(2j * np.pi * (rng.random() * K1 + rng.random() * K2 + rng.random() * T.tau)) for _ in range(8)),
        'gaussian profile': np.exp(-(K1**2 + K2**2) / 18.0),
        'multi-scale sum': sum(np.exp(-(K1**2 + K2**2) / (2.0 * 4**j)) / 2.0**j for j in range(4)),
    }
    print("   " + "   ".join(f"p={p}" for p in ps))
    for name, a in sets.items():
        a = np.asarray(a, complex)
        print("  " + "  ".join(f"{T.ratio(a, p):7.4f}" for p in ps), "  ", name)


part1()
part23()
