"""
Check of Lemma 5.1 / 5.2 (RESULT.md) on random special systems of rank n, given directly by (beta, nu, L, N0).
The sum over all words is done in closed form: sum_W prod a_W(z) prod a_W(z') = 1/(1-<a(z),a(z')>).
"""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def special(n, kappa, smin=1e-3):
    """returns beta, nu, L, N0, g (n x n), positions a_i"""
    d = n - 1
    beta = 10 ** rng.uniform(-2.5, 0, n)
    beta[rng.integers(n)] = 1.0
    # labels g_i, |g_i|<=kappa/2, and nu with (e_i+2 beta_i g_i).nu = beta_i
    g = rng.normal(size=(n, n)); g *= (kappa / 2) * rng.uniform(0.2, 1, (n, 1)) / np.linalg.norm(g, axis=1, keepdims=True)
    nu = np.linalg.solve(np.eye(n) + 2 * beta[:, None] * g, beta)
    # L: n x d, range nu^perp
    Q, _ = np.linalg.qr(np.column_stack([nu, rng.normal(size=(n, d))]))
    basis = Q[:, 1:]
    sv = np.sqrt(kappa) * 10 ** rng.uniform(np.log10(smin), 0, d)
    O1, _ = np.linalg.qr(rng.normal(size=(d, d))); O2, _ = np.linalg.qr(rng.normal(size=(d, d)))
    L = basis @ O1 @ np.diag(sv) @ O2
    nvec = np.eye(n) / beta[:, None] + 2 * g            # rows n_i
    N0 = nvec[0]                                         # position a_1 = 0
    a = np.array([np.linalg.lstsq(L, (nvec[i] - N0) / 2, rcond=None)[0] for i in range(n)])
    res = max(np.linalg.norm(2 * L @ a[i] + N0 - nvec[i]) / np.linalg.norm(nvec[i]) for i in range(n))
    return beta, nu, L, N0, g, a, nvec, res

def U_of(L, ni):
    n = L.shape[0]
    A = np.vstack([L.T, ni / np.linalg.norm(ni)])
    return np.linalg.inv(A)[:, :n - 1]

def run(n, kappa=0.002, trials=5):
    worst = dict(ident_a=0, ident_b=0, H=0, J=0, Ha=0, Ja=0, sys=0, letters=0)
    for _ in range(trials):
        beta, nu, L, N0, g, a, nvec, res = special(n, kappa)
        worst['sys'] = max(worst['sys'], res)
        B = L @ L.T
        i = rng.integers(n)
        ni = nvec[i]; U = U_of(L, ni)
        s = kappa * 10 ** rng.uniform(-2, -0.5)
        eps = 0.1
        mu = 60 * kappa * np.sqrt(n)        # kappa <= mu/(8 sqrt n)
        Cw = 60.0
        w0 = Cw * s ** 2
        # frequencies on H_i: points h=U da with |h|<=kappa/3
        Uu, Us, Uv = np.linalg.svd(U)
        Hb = Uu[:, :n - 1]                    # orthonormal basis of H_i
        Nf = 7
        def freq(center, rad, N):
            h = center + rad * (Hb @ rng.uniform(-1, 1, (n - 1, N))).T
            da = h @ L                       # L^T h
            w = eps * s ** 2 * rng.uniform(-1, 1, N)
            z = h + ((w - np.sum(da ** 2, 1))[:, None]) * nu[None, :]
            return z, da
        # classes: slabs with directions D_a within mu of D_*
        Ds = Hb @ rng.normal(size=n - 1); Ds /= np.linalg.norm(Ds)
        rminus = kappa * 10 ** rng.uniform(-1.5, -0.5)
        x = rng.normal(size=(40, n)) / kappa * 0.7
        S = np.zeros(len(x)); DS = np.zeros(len(x)); Hs = np.zeros((len(x), n)); dHs = np.zeros(len(x)); Js = np.zeros(len(x))
        dHvec = np.zeros(len(x))
        Sa = 0; dSa = 0; dHa = 0; Ja = 0; Ha = np.zeros((len(x), n))
        for q in range(4):
            pe = Hb @ rng.normal(size=n - 1); Da = Ds + 0.7 * mu * rng.uniform(0.2, 1) * pe / np.linalg.norm(pe); Da /= np.linalg.norm(Da)
            Da = Hb @ (Hb.T @ Da); Da /= np.linalg.norm(Da)
            assert np.linalg.norm(Da - Ds) <= mu
            ra = rminus * rng.uniform(0.3, 1)
            cen = Hb @ rng.uniform(-1, 1, n - 1) * kappa / 6
            z, da = freq(cen, kappa / 6, Nf)
            ba = Da @ (U @ (L.T @ cen))
            # push the points into the slab |D.U a - b| <= ra
            h = z - (z @ ni / 1.0)[:, None] * nu[None, :]     # H_i component: z - (n_i.z) nu   (n_i.nu=1)
            hh = h - np.outer(h @ Da - ba - ra * rng.uniform(-1, 1, Nf), Da)
            da = hh @ L
            w = eps * s ** 2 * rng.uniform(-1, 1, Nf)
            z = hh + ((w - np.sum(da ** 2, 1))[:, None]) * nu[None, :]
            # letters
            gz = g[i] + z @ B
            wz = z @ ni + np.sum((z @ L) ** 2, 1)
            assert np.allclose(wz, w, atol=3e-12)   # rounding only; the letter uses wz, i.e. the w of the actual z
            let = np.column_stack([gz / mu, wz / w0, ((z @ L) @ U.T @ Da - ba) / (Cw * rminus)])
            worst['letters'] = max(worst['letters'], np.max(np.abs(let)) * np.sqrt(2 * n + 4))
            c = rng.normal(size=Nf) + 1j * rng.normal(size=Nf)
            G = 1 / (1 - let @ let.T)
            ph = np.exp(2j * np.pi * (x @ z.T))             # x by freq
            amp = c[None, :] * ph
            def quad(M):
                return np.einsum('xa,ab,xb->x', amp, M, amp.conj())
            dz = z[:, None, :] - z[None, :, :]
            v = quad(G).real
            gs = g[i]   # g_i^* : base position is a_i
            dir_D = quad(2j * np.pi * (dz @ Ds) * G).real
            dir_i = quad(2j * np.pi * dz[:, :, i] * G).real
            S += v; DS += dir_D; dSa += dir_i
            Dn = Da @ nu
            for l in range(n):
                R = quad(let[:, None, l] * G)               # sum_W <G_{lW},G_W>
                Hl = -2 * Dn * R.real + 2 * Dn * gs[l] * v / mu + (Ds - Da)[l] * v / mu
                Hs[:, l] += Hl
                # d_l of H_l
                dR = 0.5 * quad(2j * np.pi * dz[:, :, l] * (let[:, None, l] + let[None, :, l]) * G).real
                dv = quad(2j * np.pi * dz[:, :, l] * G).real
                dHvec += mu * (-2 * Dn * dR + 2 * Dn * gs[l] * dv / mu + (Ds - Da)[l] * dv / mu)
                Ha[:, l] += -2 * beta[i] * R.real
                dHa = dHa + mu * (-2 * beta[i] * dR)
            Rw = quad(let[:, None, n] * G); Rs = quad(let[:, None, n + 1] * G)
            Js += (-4 * np.pi * Cw * rminus * Rs.imag - 4 * np.pi * Dn * w0 * Rw.imag)
            Ja = Ja + (-4 * np.pi * beta[i] * w0 * Rw.imag)
        scale = np.max(np.abs(DS)) + 1e-300
        worst['ident_b'] = max(worst['ident_b'], np.max(np.abs(DS - dHvec - Js)) / scale)
        scalea = np.max(np.abs(dSa)) + 1e-300
        worst['ident_a'] = max(worst['ident_a'], np.max(np.abs(dSa - dHa - Ja)) / max(scalea, 1e-12 * np.max(S) * kappa))
        worst['H'] = max(worst['H'], np.max(np.abs(Hs) / S[:, None]) / (4 * np.sqrt(n) + 2))
        worst['J'] = max(worst['J'], np.max(np.abs(Js) / S) / (rminus + w0))
        worst['Ha'] = max(worst['Ha'], np.max(np.abs(Ha) / S[:, None]) / 2)
        worst['Ja'] = max(worst['Ja'], np.max(np.abs(Ja) / S) / w0 / (4 * np.pi))
    return worst

if __name__ == "__main__":
  for n in (3, 4, 5):
    print(n, {k: float('%.3g' % v) for k, v in run(n, trials=30).items()})
