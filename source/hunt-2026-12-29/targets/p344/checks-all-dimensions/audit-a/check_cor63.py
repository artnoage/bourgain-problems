"""
Corollaries 6.2 and 6.3 (RESULT.md) on genuine waves of random special systems of rank n (n=3,4):
ratio  P_t(prod v^a)(x) / prod (P_t v(x))^a,  v = |hat F|^2 with the complete sum over words (closed form),
S = sum over many slabs with directions D_a within mu of D_*.   P_t v is an exact double sum; the left side is Monte Carlo.
"""
import numpy as np, sys
from check_lemma52 import special, U_of
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def wave_points(L, nu, U, Hb, i, nvec, g, eps, s, cen, rad, N, Da=None, ba=None, ra=None):
    h = cen + rad * (Hb @ rng.uniform(-1, 1, (Hb.shape[1], N))).T
    if Da is not None:
        h = h - np.outer(h @ Da - ba - ra * rng.uniform(-1, 1, N), Da)
    da = h @ L
    w = eps * s ** 2 * rng.uniform(-1, 1, N)
    return h + (w - np.sum(da ** 2, 1))[:, None] * nu[None, :], w

class V:
    """v = sum_pieces |hat F_a|^2 ; piece = (z, letters, coefficients)"""
    def __init__(self): self.p = []
    def add(self, z, let, c): self.p.append((z, 1 / (1 - let @ let.T), c))
    def val(self, x):
        out = np.zeros(len(x))
        for z, G, c in self.p:
            amp = c[None] * np.exp(2j * np.pi * (x @ z.T))
            out += np.einsum('xa,ab,xb->x', amp, G, amp.conj()).real
        return out
    def heat(self, x, t):
        out = np.zeros(len(x))
        for z, G, c in self.p:
            amp = c[None] * np.exp(2j * np.pi * (x @ z.T))
            d2 = np.sum((z[:, None] - z[None]) ** 2, -1)
            out += np.einsum('xa,ab,xb->x', amp, G * np.exp(-4 * np.pi ** 2 * t * d2), amp.conj()).real
        return out

def trial(n, om=0.02, kappa=0.002, nslab=12, Nf=8, MC=20000, mu=0.15, aligned=True):
    beta, nu, L, N0, g, a, nvec, res = special(n, kappa)
    B = L @ L.T; s = kappa * 10 ** rng.uniform(-3, -1); eps = 0.1; Cw = 60.0; w0 = Cw * s ** 2
    rminus = kappa * 10 ** rng.uniform(-2, -0.3)
    i = rng.integers(n)
    def basis(j):
        U = U_of(L, nvec[j]); Uu = np.linalg.svd(U)[0]; return U, Uu[:, :n - 1]
    U, Hb = basis(i)
    Ds = Hb @ rng.normal(size=n - 1); Ds /= np.linalg.norm(Ds)
    j0 = max((j for j in range(n) if j != i), key=lambda j: abs(Ds[j]))
    x0 = np.zeros(n)
    S = V()
    for q in range(nslab):
        Da = Ds + 0.7 * mu * (Hb @ rng.normal(size=n - 1)) / np.sqrt(n - 1); Da /= np.linalg.norm(Da)
        ra = rminus * rng.uniform(0.2, 1); cen = Hb @ rng.uniform(-1, 1, n - 1) * kappa / 6
        ba = Da @ cen
        z, w = wave_points(L, nu, U, Hb, i, nvec, g, eps, s, cen, kappa / 6, Nf, Da, ba, ra)
        let = np.column_stack([(g[i] + z @ B) / mu, w / w0, ((z @ L) @ U.T @ Da - ba) / (Cw * rminus)])
        c = rng.exponential(size=Nf) * (1.0 if aligned else 1) * (1 if aligned else np.exp(2j * np.pi * rng.random(Nf)))
        S.add(z, let, c.astype(complex))
    others = []
    for l in range(n):
        if l in (i, j0): continue
        Ul, Hl = basis(l); v = V()
        z, w = wave_points(L, nu, Ul, Hl, l, nvec, g, eps, s, Hl @ rng.uniform(-1, 1, n - 1) * kappa / 6, kappa / 3, 3 * Nf)
        let = np.column_stack([(g[l] + z @ B) / mu, w / w0])
        c = rng.exponential(size=3 * Nf) * (1 if aligned else np.exp(2j * np.pi * rng.random(3 * Nf)))
        v.add(z, let, c.astype(complex)); others.append(v)
    app = 1 / (n - 2) - om
    out = []
    for tt in (1.0, 0.1):
        t = tt / (rminus ** 2 + w0 ** 2)
        for x in [x0, rng.normal(size=n) * np.sqrt(2 * t), rng.normal(size=n) * 2 * np.sqrt(2 * t)]:
            y = x + np.sqrt(2 * t) * rng.normal(size=(MC, n))
            y[:MC // 2] = x + 0.0 + rng.normal(size=(MC // 2, n)) * np.sqrt(2 * t)
            f = np.ones(MC); rhs = 1.0
            for v in [S] + others:
                f *= np.maximum(v.val(y), 0) ** app; rhs *= max(v.heat(x[None], t)[0], 0) ** app
            out.append(np.mean(f) / rhs)
    return out, res

if __name__ == '__main__':
    for n in (3, 4):
        for al in (True, False):
            for ns in (2, 12, 40):
                R = []
                for _ in range(12):
                    o, res = trial(n, nslab=ns, aligned=al, MC=6000); R += o
                R = np.array(R); print('n=%d aligned=%s slabs=%2d : max ratio %.3f  median %.3f  (%d tests)' % (n, al, ns, R.max(), np.median(R), len(R)), flush=True)
