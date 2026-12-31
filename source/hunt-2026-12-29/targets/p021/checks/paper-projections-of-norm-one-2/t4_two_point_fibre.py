"""T4 (numerical illustration of an explicit example; the proof is elementary, see AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-2.md, Section 3 (g)).

Strip 0 < Im z < 1, near +infinity.  H(z) = z log z - z,  F1 = exp(i H(z)),  F2 = exp(-i H(z - i)).
Lower line:  |F1| = 1,       |F2| ~ 1/x.     Upper line:  |F1| ~ 1/x,  |F2| = 1.
Means over [R, 2R] on the two lines define (along an ultrafilter) probability measures nu_1 (lower line), nu_2 (upper line)
on the spectrum of L^inf; mu_1 = mean of f conj(F1) on the lower line, mu_2 = mean of f conj(F2) on the upper line.
P f = mu_1(f) F1 + mu_2(f) F2 (after normalisation by an outer function which tends to 1) is a projection of norm one onto l^inf_2.
Expected: h^(1) = h^(2) for all h (one fibre with two points), h^#(1) = h^#(2) = 0 (all points degenerate).
"""
import numpy as np

H = lambda z: z*np.log(z)-z
F1 = lambda z: np.exp(1j*H(z))
F2 = lambda z: np.exp(-1j*H(z-1j))

tests = {
    '1': lambda z: np.ones_like(z),
    'exp(iz)': lambda z: np.exp(1j*z),
    'exp(i sqrt2 z)/(..)': lambda z: np.exp(1j*np.sqrt(2)*z)/(1+.3*np.exp(1j*z)),
    'exp(i log z)': lambda z: np.exp(1j*np.log(z)),
    'F1': F1,
    'F2': F2,
    'F1*F2': lambda z: F1(z)*F2(z),
}
for R in [1e2, 1e4, 1e6]:
    N = 4_000_000
    x = R*(1+(np.arange(N)+np.random.default_rng(0).random(N))/N)       # jittered grid on [R, 2R]
    lo, up = x+0j, x+1j
    print('R = %.0e   sup |F1|+|F2|: lower %.6f, upper %.6f' % (R, np.max(abs(F1(lo))+abs(F2(lo))), np.max(abs(F1(up))+abs(F2(up)))))
    print('   mu_1(F1) = %.4f, |mu_1(F2)| = %.4f, |mu_2(F1)| = %.4f, mu_2(F2) = %.4f'
          % (np.mean(F1(lo)*F1(lo).conj()).real, abs(np.mean(F2(lo)*F1(lo).conj())), abs(np.mean(F1(up)*F2(up).conj())), np.mean(F2(up)*F2(up).conj()).real))
    for k, h in tests.items():
        a, b = np.mean(h(lo)), np.mean(h(up))
        c, d = np.mean(h(lo)*F1(lo)), np.mean(h(up)*F2(up))
        print('   h = %-20s |h^(1) - h^(2)| = %.4f   |h^#(1)| = %.4f   |h^#(2)| = %.4f' % (k, abs(a-b), abs(c), abs(d)))
