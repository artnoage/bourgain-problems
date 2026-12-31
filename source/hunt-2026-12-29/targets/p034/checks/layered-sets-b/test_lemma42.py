"""Lemma 4.2 for small k: sup over n in Z^k (all frequencies resolved by the grid), I_0, e of 2^{-|I_0|} | int u^n prod psi(S_x)^{(e_x)} du |.
Also the same sup for a NON-orthogonal matrix (all entries 1, i.e. all S_x equal) as a negative control."""
import itertools, math
import numpy as np
def psi(u): return u / np.maximum(1.0, np.abs(u))
for control in (False, True):
    print('all S_x equal (control)' if control else 'orthogonal coefficients exp(2 pi i x y / k)')
    for k, g in ((1, 256), (2, 128), (3, 48), (4, 28), (5, 14), (6, 10)):
        # shift of the grid avoids the kink set being hit systematically
        pts = np.exp(2j * np.pi * (np.arange(g) + 0.5 * 0.37) / g)
        ax = [pts.reshape([g if j == y else 1 for j in range(k)]) for y in range(k)]
        f = []
        for x in range(1, k + 1):
            S = 0
            for y in range(1, k + 1): S = S + (1 if control else np.exp(2j * np.pi * x * y / k)) * ax[y - 1]
            f.append(psi(S / math.sqrt(k)))
        by = {}
        for r in range(1, min(k, 4) + 1):
            mx = 0
            for I in itertools.islice(itertools.combinations(range(k), r), 0, 12):
                for e in itertools.product((1, -1), repeat=r - 1):
                    F = f[I[0]]
                    for x, s in zip(I[1:], e): F = F * (f[x] if s == 1 else np.conj(f[x]))
                    mx = max(mx, np.abs(np.fft.fftn(F)).max() / F.size)
            by[r] = mx
        print(f"  k={k}: " + '  '.join(f"|I0|={r}: {v:.4f} weighted {v / 2 ** r:.4f} (sqrt k * v = {v * math.sqrt(k):.3f})" for r, v in by.items()), flush=True)
