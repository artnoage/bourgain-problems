"""First order of perturbation theory in mu for the true equation y_tt - y_xx + V y + mu y^3 = 0 (Dirichlet),
in the normal form coordinates q' of Section 3 with the longer time T = 4(r Upsilon(1) + M):
to first order the map Xi multiplies the coefficient of a fast monomial (|p| >= 1, degree 4) by exp(-T |D_gamma|).
kappa_i = c0 exp(-a i), I_j = j^{-M} exp(-2 r a j).
Case P: potential V = Vbar - 2 sum v_i cos 2ix ; case F: Fourier multiplier lambda_j = (j^2 + V_j)^{1/2}, |V_j| <= c0 e^{-aj}.
Printed: low(k), high(k) = sums over lambda (relative to I_k^{1/2}, divided by mu), low: supp lambda in {1..k-1}.
Double precision; this is an illustration, not a proof."""
import numpy as np

def basis(case, N, a, c0, Vbar, seed):
    rng = np.random.default_rng(seed)
    n = N + 60
    v = np.zeros(2 * n + 2)
    idx = np.arange(1, 2 * n + 2)
    v[1:] = c0 * np.exp(-a * idx) * rng.uniform(-1, 1, 2 * n + 1)
    A = np.diag(np.arange(1, n + 1, dtype=float) ** 2)
    if case == 'P':
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if (i + j) % 2 == 0:
                    A[i - 1, j - 1] += v[(i + j) // 2] - (v[abs(i - j) // 2] if i != j else 0.0)
        A += Vbar * np.eye(n)
        ev, U = np.linalg.eigh(A)
        lam = np.sqrt(ev)[:N]
        U = U[:, :N] * np.sign(np.diag(U)[:N])
    else:
        lam = np.sqrt(np.arange(1, N + 1) ** 2 + v[1:N + 1])
        U = np.eye(n)[:, :N]
    m = 4 * n + 4
    x = np.pi * np.arange(m + 1) / m
    ph = np.sqrt(2 / np.pi) * np.sin(np.outer(np.arange(1, n + 1), x))
    psi = U.T @ ph
    w = np.full(m + 1, np.pi / m); w[0] = w[-1] = np.pi / (2 * m)
    return lam, psi, w

def run(case, N, a, r, M, c0, Vbar, seed):
    lam, psi, w = basis(case, N, a, c0, Vbar, seed)
    T = 4 * (r * a + M)
    j = np.arange(1, N + 1)
    lI = -0.5 * M * np.log(j) - r * a * j      # log I^{1/2}
    sq = 1 / np.sqrt(2 * lam)
    out = []
    pair = np.einsum('ax,bx->abx', psi, psi)
    for k in range(1, N + 1):
        S = np.einsum('abx,cx,x->abc', pair, psi * psi[k - 1], w, optimize=True)
        amp = S * sq[k - 1] * sq[:, None, None] * sq[None, :, None] * sq[None, None, :]
        lrel = lI[:, None, None] + lI[None, :, None] + lI[None, None, :] - lI[k - 1]
        low = high = 0.0
        A, B, C = np.meshgrid(j, j, j, indexing='ij')
        lowmask = (A < k) & (B < k) & (C < k)
        for ea in (1, -1):
            for eb in (1, -1):
                for ec in (1, -1):
                    # e = +1: factor q (angle -theta), e = -1: factor qbar
                    D = lam[k - 1] - ea * lam[A - 1] - eb * lam[B - 1] - ec * lam[C - 1]
                    p = k - ea * A - eb * B - ec * C
                    # terms with lambda = -e_k (frequency shift) are left out
                    res = ((ea != eb) & (A == B) & (ec == 1) & (C == k)) | ((ea != ec) & (A == C) & (eb == 1) & (B == k)) \
                        | ((eb != ec) & (B == C) & (ea == 1) & (A == k))
                    damp = np.where(p != 0, -T * np.abs(D), 0.0)
                    with np.errstate(over='ignore', divide='ignore', invalid='ignore'):
                        q = np.abs(amp) * np.exp(np.clip(lrel + damp, -745, 700)) / np.abs(D)
                    q[res] = 0.0
                    # cancelled pairs (a,-a) leave lambda = -e_c with c<k: they belong to the lower angles; same mask
                    canc = np.zeros_like(lowmask)
                    if ea != eb: canc |= (A == B) & (C < k)
                    if ea != ec: canc |= (A == C) & (B < k)
                    if eb != ec: canc |= (B == C) & (A < k)
                    lm = lowmask | canc
                    low += q[lm].sum(); high += q[~lm].sum()
        out.append((k, low, high))
    return lam, out

if __name__ == '__main__':
    for (a, r, M, c0) in ((1.5, 3, 4, 0.02), (0.5, 4, 6, 0.02)):
        N = 24
        res = {}
        for name, case, Vb in (('potential, mean 0', 'P', 0.0), ('potential, mean 0.005', 'P', 0.005), ('multiplier', 'F', 0.0)):
            lam, res[name] = run(case, N, a, r, M, c0, Vb, 3)
        print(f'a={a}, r={r}, M={M}, c0={c0}')
        print('   k  ' + '  '.join(f'{n:>30s}' for n in res))
        for i in range(N):
            if (i + 1) in (1, 2, 3, 4, 6, 9, 12, 15, 18, 21, 24):
                print(f'  {i+1:2d}  ' + '  '.join(f'low {res[n][i][1]:.2e} high {res[n][i][2]:.2e}'.rjust(30) for n in res))
