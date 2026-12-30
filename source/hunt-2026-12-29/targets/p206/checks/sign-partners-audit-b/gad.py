"""Gadget functions of Lemma 4.4 and their smooth versions 4.5 for a given R (numpy, double precision, full cube).

Coordinates of v: v[0..l-1] <-> w_1..w_l,  v[l] <-> w_0.  Points kappa of K_v are numbered by bits, bit i = 1 <-> kappa_i = 1/2 <-> w = -1.
"""
import numpy as np, math

def smoothstep(s):
    s = np.clip(s, 0.0, 1.0)
    a = np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1.0)), 0.0)
    b = np.where(s < 1, np.exp(-1 / np.where(s < 1, 1 - s, 1.0)), 0.0)
    return a / (a + b)

class Gadget:
    def __init__(self, R):
        self.R = R; self.l = l = R + 2; self.n = n = l + 1; self.N = N = 1 << n
        bits = (np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1
        w = 1 - 2 * bits                              # w[:,i] = e(kappa_i)
        self.w = w
        phi = R * w[:, 0] + w[:, 1:l].sum(1)
        Z = phi == 1
        w0 = w[:, l]
        self.A = Z & (w0 == 1); self.B = Z & (w0 == -1); self.AB = Z
        m = np.where(Z, np.where(w[:, 0] == 1, 1 / (2 * R), (R - 1) / (2 * R)), 0.0)
        U = np.concatenate([np.ones((N, 1)), w[:, :l]], axis=1)
        one_c = (~Z).astype(float)
        Gm = (U * one_c[:, None]).T @ U / N
        v1 = np.zeros(l + 1); v1[1] = -1 / R
        v0 = np.zeros(l + 1); v0[0] = 1
        lam = U @ np.linalg.solve(Gm, v1); lam0 = U @ np.linalg.solve(Gm, v0)
        mu = math.sqrt((one_c * lam ** 2).mean() / one_c.mean())
        self.phi = phi.astype(float)
        self.chi = 2 ** (l + 1) * m * self.B + one_c * (lam + mu * w0 * w[:, 0])
        self.chip = 2 ** (l + 1) * m * self.A + one_c * (lam - mu * w0 * w[:, 0])
        self.chi0 = one_c * lam0
        # smooth version: eta = prod eta^(1)(v_j), eta^(1) = 1 on |s| <= a, 0 for |s| >= b < 1/4;   eta_1^(1) = 1 on |s| <= b' , b' > b, 0 for >= c < 1/4
        self.a, self.b = 0.2400, 0.2440
        self.a1, self.b1 = 0.2450, 0.2490
        s = (np.arange(200000) + 0.5) / 200000 - 0.5
        self.int1 = self.eta1d(s).mean()
        self.inteta = self.int1 ** n
        assert self.inteta >= 0.5 * 2.0 ** (-n), (self.inteta * 2 ** n)
    def eta1d(self, s):  return smoothstep((self.b - abs(s)) / (self.b - self.a))
    def eta11d(self, s): return smoothstep((self.b1 - abs(s)) / (self.b1 - self.a1))
    def split(self, v):
        """v in T^n (array (...,n)) -> index of the only kappa with v - kappa in [-1/4,1/4)^n and the local coordinate"""
        v = np.asarray(v) % 1.0
        k = ((v >= 0.25) & (v < 0.75)).astype(int)
        s = (v - 0.5 * k + 0.5) % 1.0 - 0.5
        return (k << np.arange(self.n)).sum(-1), s
    def ev(self, v):
        """returns dict of chi~, chi~', chi0~, phi~, f and the flags at v"""
        idx, s = self.split(v)
        e = self.eta1d(s).prod(-1); e1 = self.eta11d(s).prod(-1)
        c = 1 / (2 ** self.n * self.inteta)
        return dict(chi=self.chi[idx] * e * c, chip=self.chip[idx] * e * c, chi0=self.chi0[idx] * e * c,
                    phi=self.phi[idx] * e1, f=1 - self.AB[idx] * e1, idx=idx, eta=e, eta1=e1,
                    insupp=(np.abs(s) <= self.b).all(-1), inint=(np.abs(s) < self.a1).all(-1),
                    A=self.A[idx], B=self.B[idx], AB=self.AB[idx])

def wht(F):
    """Walsh-Hadamard transform with normalisation: output[k] = E_w F(w) w^k (k as bit mask)"""
    F = np.array(F, dtype=float); n = int(math.log2(F.shape[0])); h = 1
    while h < F.shape[0]:
        F = F.reshape(-1, 2, h, *F.shape[1:]) if F.ndim == 1 else F.reshape(-1, 2, h, F.shape[-1])
        a = F[:, 0] + F[:, 1]; b = F[:, 0] - F[:, 1]
        F = np.stack([a, b], axis=1).reshape(2 ** n, *F.shape[3:]); h *= 2
    return F / 2 ** n

if __name__ == "__main__":
    for R in (8, 9, 10, 11):
        g = Gadget(R); l = g.l
        masks = [1 << j for j in range(l)]                      # C_0 = {w_1..w_l}
        for nm in ("chi", "chip", "chi0"):
            H = wht(getattr(g, nm))
            assert abs(H[0] - 1) < 1e-12 and max(abs(H[k]) for k in masks) < 1e-12, nm
        H = wht(g.phi)
        assert max(abs(H[k]) for k in range(g.N) if k not in masks) < 1e-12
        assert abs((g.chi * g.chip).mean()) < 1e-12
        assert abs(g.chi[g.A]).max() == 0 and abs(g.chip[g.B]).max() == 0 and abs(g.chi0[g.AB]).max() == 0
        assert abs(g.chi[~g.B]).max() <= 4 / R and abs(g.chip[~g.A]).max() <= 4 / R
        assert max(abs(g.chi).max(), abs(g.chip).max()) <= 2 ** l and abs(g.chi0).max() <= 2
        # smooth version at random v: averages over K_v-orbits and bounds
        rng = np.random.default_rng(R)
        shifts = 0.5 * ((np.arange(g.N)[:, None] >> np.arange(g.n)) & 1)
        for t in range(6):
            v = rng.random(g.n) if t < 3 else 0.5 * rng.integers(0, 2, g.n) + (rng.random(g.n) - .5) * 0.4899
            E = g.ev(v + shifts)
            av = lambda F: F.mean()
            assert abs(av(E['chi'] * E['chip'])) < 1e-9 and abs(av(E['chi'] * E['phi'])) < 1e-9 and abs(av(E['chip'] * E['phi'])) < 1e-9
            assert abs(av(E['chi0'] * E['phi'])) < 1e-9 and abs(av(E['phi'])) < 1e-9
            assert abs(av(E['chi']) - av(E['chip'])) < 1e-9 and abs(av(E['chi']) - av(E['chi0'])) < 1e-9
            assert av(E['f'] ** 2) >= 1 - 2 * l * 2.0 ** (-(l + 1)) - 1e-12 and av(E['f'] ** 2) >= 0.5
            assert abs(E['chi']).max() <= 2 ** (l + 1) and abs(E['chi0']).max() <= 4 and abs(E['phi']).max() <= R + l
            offB = ~(E['B'] & E['insupp']); offA = ~(E['A'] & E['insupp'])
            assert abs(E['chi'][offB]).max() <= 8 / R and abs(E['chip'][offA]).max() <= 8 / R
            nearAB = E['AB'] & E['inint']
            if nearAB.any():
                assert abs(E['phi'][nearAB] - 1).max() < 1e-12 and abs(E['chi0'][nearAB]).max() == 0 and abs(E['f'][nearAB]).max() < 1e-12
                assert abs(E['chi'][nearAB & E['A']]).max() == 0 and abs(E['chip'][nearAB & E['B']]).max() == 0
        print("R=%d: Lemma 4.4 in floating point and 4.5 (averages, bounds, behaviour near A u B) ok; 2^(l+1) int eta = %.4f" % (R, g.inteta * 2 ** g.n))
