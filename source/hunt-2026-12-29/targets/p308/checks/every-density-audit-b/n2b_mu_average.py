"""n2 repeated with the full range of X.  In n2 the grid stops at |X| = 100; for small eps this is far below s_0/sigma = eps^{-1/2}, and then |mu| is small for a trivial reason
(a move by sigma X << s_0 does not see the gaps), also for the control g_n = 0.3.  Here |X| goes up to 10 s_0/sigma, and the height may also depend on s (as in Lemma 6.1):
column 'sup_X' : sup over fixed X of E_s|mu_s(X)|;  column 'adversarial': sup over Re X of E_s sup over Im X of |mu_s(X)|."""
import numpy as np, sys
from n2_mu_average import build, h
def run(gfun, name, seed=1, ns=1500):
    A, B = build(gfun, seed=seed); h0 = h(np.array([1e-20j]), A, B)[0]; rng = np.random.default_rng(11)
    print('%s   h*(0)/pi ~ %.4f%+.4fi' % (name, h0.real / np.pi, h0.imag / np.pi))
    for m in (8, 14, 20, 26, 32, 40):
        eps = 2.0 ** (-m); s0 = eps ** 1.5; sig = eps ** 2; top = 10 * s0 / sig
        s = rng.uniform(-s0, s0, ns); hi = h(s + 1j * sig, A, B); N = hi.imag / np.pi; ok = N >= 0.25 * h0.imag / np.pi; s, hi, N = s[ok], hi[ok], N[ok]
        R = np.geomspace(1e-2, top, 31); Rs = np.r_[-R[::-1], 0, R]; H = np.geomspace(1e-6, top, 36); best = (-1, 0j); adv = -1
        for x in Rs:
            sup = np.zeros(len(s))
            for y in H:
                X = x + 1j * y
                if abs(X - 1j) < 1e-6: continue
                mu = abs((X + 1j) / (X - 1j) * (h(s + sig * X, A, B) - hi) / (2j * np.pi * N)); v = mu.mean(); sup = np.maximum(sup, mu)
                if v > best[0]: best = (v, X)
            adv = max(adv, sup.mean())
        print('   eps=2^-%d  s_0/sigma=%.0e  share N ok %.3f   sup_X %.4f at X=%.1e%+.1ei   adversarial %.4f' % (m, s0 / sig, ok.mean(), best[0], best[1].real, best[1].imag, adv), flush=True)
if __name__ == '__main__':
    run(lambda n: 0.0, 'no gaps')
    run(lambda n: 1.0 / (n + 2), 'g_n = 1/(n+2)')
    run(lambda n: 1.0 / np.sqrt(n + 2), 'g_n = 1/sqrt(n+2)')
    run(lambda n: 2.0 ** (-n / 8), 'g_n = 2^(-n/8)')
    run(lambda n: 0.3, 'g_n = 0.3 (0 is NOT a density point)')
