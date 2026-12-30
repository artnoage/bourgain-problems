"""The fluctuation bound (11.11) of Section 11 (sanity check, not part of the proof) for deterministic u, v that are NOT point sources.
d = 2, lambda = 0.05, finite-range field that is not a finite-range function of i.i.d. variables (independent rows of a
1-dependent 4-colouring). Prints  std <S^{1/4}u, D_l S^{1/4}v> / ( sum_z [u]_z^2 [v]_z^2 )^{1/2},
[u]_z = L^{-d} sum_y e^{-|y-z|/L} |u(y)|  (rate 1 in place of the small rate 3 c_2/2; the claim is that the ratio stays bounded in L).
Cases: point/point, point/wave, wave/wave, tail/wave, tail/tail, sign/sign, block/block, where wave has frequency 2 pi/N (N = 4L),
tail = H0' delta_0 e_1 with symbol of H0' = s n n^* (the kernel of size L^{-d}(1+|x|/L)^{-d} in Step 6), sign = a fixed +-1 field,
block = indicator of a cube of side 2L. The last column is L^d * sum_w ||a_0(w)||_2^2 / ||g||^2 for a_0 = H0' Z g~ (Step 6), g~ = wave.
usage: check_form_bound.py l nS seed
"""
import sys
import numpy as np

l, nS, seed = map(int, sys.argv[1:4])
L = 2 ** l
N = max(4 * L, 16)
rng = np.random.default_rng(seed)
val = np.array([0.05, 0.3, 0.6, 1.0])


def row(n):
    x = [int(rng.integers(4))]
    U = rng.random(n)
    for m in range(2, n + 1):
        t = int(U[m - 1] * 2 * (m + 1))
        if t < 6:
            end, c = divmod(t, 3)
            nb = x[0] if end == 0 else x[-1]
            col = [k for k in range(4) if k != nb][c]
            x.insert(0, col) if end == 0 else x.append(col)
        else:
            pos, c = divmod(t - 6, 2)
            a, b = x[pos], x[pos + 1]
            x.insert(pos + 1, [k for k in range(4) if k != a and k != b][c])
    return x


field = lambda: 1 - val[np.array([row(N) for _ in range(N)])]
k1 = 2 * np.pi * np.fft.fftfreq(N)
P = np.stack(np.meshgrid(k1, k1, indexing='ij'))
xi = np.exp(1j * P) - 1
mu = (np.abs(xi) ** 2).sum(0)
n = np.where(mu > 1e-14, xi / np.sqrt(np.maximum(mu, 1e-30)), 0)
tk = 1 - np.exp(-4.0 ** l * mu)
fft, ifft = np.fft.fft2, np.fft.ifft2


def Dapply(b, h, tol=1e-7):
    r2 = np.sqrt(b)
    dot = lambda u, v: (u.conj() * v).real.sum(axis=(-3, -2, -1), keepdims=True)
    f = r2 * h
    x, r = np.zeros_like(f), f.copy()
    p, rs = r.copy(), dot(r, r)
    r0 = rs.copy()
    for _ in range(500):
        U = fft(r2 * p)
        Ap = p - r2 * ifft(n * (tk * (n.conj() * U).sum(-3, keepdims=True)[..., 0, :, :])[..., None, :, :])
        al = rs / np.maximum(dot(p, Ap), 1e-300)
        x += al * p
        r -= al * Ap
        rn = dot(r, r)
        if (rn < tol ** 2 * r0).all():
            break
        p = r + rn / np.maximum(rs, 1e-300) * p
        rs = rn
    return r2 * x


heat = np.exp(-4.0 ** l / 8 * mu)
X = np.stack(np.meshgrid(np.arange(N), np.arange(N), indexing='ij'))
Xc = (X + N // 2) % N - N // 2
ker = fft(np.exp(-np.sqrt((Xc ** 2).sum(0)) / L) / L ** 2)
br = lambda u: ifft(ker * fft(np.sqrt((np.abs(u) ** 2).sum(0)))).real

zero = np.zeros((2, N, N), complex)
pt = zero.copy(); pt[0, 0, 0] = 1
wave = zero.copy(); wave[0] = np.exp(1j * k1[1] * X[0])
s = np.exp(-4.0 ** l / 2 * mu)
tail = ifft(s * n * (n.conj() * fft(pt)).sum(0))
sg = zero.copy(); sg[0] = np.random.default_rng(1).choice([-1.0, 1.0], (N, N))
blk = zero.copy(); blk[0] = (np.abs(Xc).max(0) < L)
F = dict(pt=pt, wave=wave, tail=tail, sign=sg, block=blk)
pairs = [('pt', 'pt'), ('pt', 'wave'), ('wave', 'wave'), ('tail', 'wave'), ('tail', 'tail'), ('sign', 'sign'), ('block', 'block')]
sm = {k: ifft(heat * fft(v)) for k, v in F.items()}
names = list(F)
shifts = [(a * N // 4, b * N // 4) for a in range(4) for b in range(4)]
acc = {pq: [] for pq in pairs}
Dw = []
for _ in range(nS):
    b = field()
    # translates of the sources for one sample: 16 for the localised ones, 1 for the wave
    H = [sm['wave']] + [np.roll(sm[k], sh, (1, 2)) for k in names if k != 'wave' for sh in shifts]
    R = Dapply(b, np.array(H))
    pos = {('wave', None): 0}
    c = 1
    for k in names:
        if k != 'wave':
            for sh in shifts:
                pos[(k, sh)] = c
                c += 1
    for pq in pairs:
        u, v = pq
        for sh in (shifts if u != 'wave' else [None]):
            r = R[pos[(v, sh if v != 'wave' else None)]]
            left = H[pos[(u, sh)]]
            z = (left.conj() * r).sum()
            if v == 'wave' and u != 'wave':
                z = z * np.exp(-1j * k1[1] * sh[0])     # translate back
            acc[pq].append(z)
    Dw.append(R[0])
out = []
for pq in pairs:
    z = np.array(acc[pq])
    sd = np.sqrt((np.abs(z - z.mean()) ** 2).mean())
    NN = np.sqrt((br(F[pq[0]]) ** 2 * br(F[pq[1]]) ** 2).sum())
    out.append(f'{pq[0]}/{pq[1]} {sd / NN:.3f}')
Dw = np.array(Dw)
# subtract the mean symbol: E D wave = M(p) wave, estimated by averaging over space and samples
m = (Dw * wave[0].conj()).mean(axis=(0, 2, 3))
Wv = Dw - m[None, :, None, None] * wave[0]
a0 = ifft(s * n * (n.conj() * (heat * fft(Wv))).sum(1, keepdims=True))
val2 = L ** 2 * (np.abs(a0) ** 2).sum() / nS / (np.abs(sm['wave']) ** 2).sum()
print(f'L={L} N={N} samples={nS}: ' + '; '.join(out) + f'; L^d sum|a_0|^2/|g|^2 {val2:.3f}', flush=True)
