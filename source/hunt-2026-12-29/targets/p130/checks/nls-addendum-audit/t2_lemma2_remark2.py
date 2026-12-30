"""(3): j/log(j+1) * sum_i (|E_ji|+|B'_ji|) for large V, uniform in j?   and Remark 2 (t=3 pi^2/8)."""
import numpy as np
import common as cm

A = 1200          # sine modes
KM = 2 * A - 2


def report(name, c, J=300, show=(1, 2, 3, 5, 10, 20, 50, 100, 200, 300)):
    lam, U = cm.eig(c, A)
    I = KM // 2 - 1
    worst = 0; out = []
    for j in range(1, J + 1):
        Bk = cm.B_row(U[:, j - 1], KM)
        B = Bk[2:2 * I + 1:2]; Bp = Bk[1:2 * I:2]
        E = B.copy(); E[j - 1] -= 1
        s = np.abs(E).sum() + np.abs(Bp).sum()
        val = s * j / np.log(j + 1)
        worst = max(worst, val)
        if j in show:
            out.append((j, round(s, 5), round(val, 4)))
    print(name, ' max over j<=%d of j/log(j+1)*sum = %.4f' % (J, worst))
    print('    ', out)
    return lam, U


jump = lambda x: 50.0 * np.sign(x - 1.0)
c = cm.cos_integrals_numeric(jump, 2 * A, breaks=(1.0,))
report('V = 50 sign(x-1)', c)
V = lambda x: 30 * np.cos(x) - 25 * np.cos(3 * x) + 17 * np.sin(2 * x)
c = cm.cos_integrals_numeric(V, 2 * A)
report('V = 30cos x-25cos3x+17 sin 2x', c)
V = lambda x: 60 * np.cos(4 * x) + 0.01 * x
c = cm.cos_integrals_numeric(V, 2 * A)
report('V = 60 cos 4x + 0.01x (double well)', c)
# lacunary, bounded, not of bounded variation
def lac(x):
    s = 0
    for k in range(0, 9):
        s = s + np.cos(3 ** k * x + k) * 20 / (1 + k)
    return s
# exact cosine integrals of the lacunary sum
def cos_int_of_cos(freq, ph, ks):
    # int_0^pi cos(freq x+ph) cos(kx) dx
    def I(m):   # int cos(m x + ph)
        return np.where(m == 0, np.pi * np.cos(ph), (np.sin(np.where(m == 0, 1, m) * np.pi + ph) - np.sin(ph)) / np.where(m == 0, 1, m))
    return 0.5 * (I(freq - ks) + I(freq + ks))
ks = np.arange(2 * A + 1)
c = sum(20 / (1 + k) * cos_int_of_cos(3.0 ** k, float(k), ks.astype(float)) for k in range(9))
report('V = lacunary sum, |V|<=%.1f' % (20 * sum(1 / (1 + k) for k in range(9))), c)

print()
print('Remark 2: V = t cos x, t = alpha beta/2')
for (a, b) in [(1, 3), (1, 5), (3, 5)]:
    al, be = a * np.pi / 2, b * np.pi / 2
    t = al * be / 2
    A2 = 300
    c = np.zeros(2 * A2 + 1); c[1] = t * np.pi / 2
    lam, U = cm.eig(c, A2)
    x, w = np.polynomial.legendre.leggauss(1200); x = (x + 1) * np.pi / 2; w = w * np.pi / 2
    f = -np.sin(x) * (np.sin(al) * be * np.cos(be * np.cos(x)) - np.sin(be) * al * np.cos(al * np.cos(x)))
    S = np.sqrt(2 / np.pi) * np.sin(np.outer(x, np.arange(1, A2 + 1)))
    P = S @ U[:, :60]
    vals = (w * f) @ (P ** 2)
    print('  a,b =', a, b, ' t =', t, ' max_j<=60 |int f psi_j^2| = %.2e' % np.abs(vals).max(), '  int |f| =', (w * np.abs(f)).sum(),
          '  mean of f = %.1e' % (w * f).sum(), '  odd cos coeff max = %.1e' % max(abs((w * f * np.cos((2 * i - 1) * x)).sum()) for i in range(1, 30)))
    # singular values of 1+E (truncated) at V: one is zero?
    I = 80
    B, Bp = cm.split(cm.Bmat(U, I, 2 * I + 1), I)
    sv = np.linalg.svd(B, compute_uv=False)
    print('     smallest singular values of B (80x80):', sv[-3:], ' smallest of [B;B''] (all coefficients):',
          np.linalg.svd(np.hstack([B, Bp]), compute_uv=False)[-2:])
