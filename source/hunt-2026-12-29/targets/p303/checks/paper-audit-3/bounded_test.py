"""Test of Lemma 11.1 and Proposition 11.2 (audit 3): coins C_eps = C_b exp(i eps H) -> C_b for several kinds of coins C_b outside M.
Printed: V, the four pairings (x_-,h_1),(x_-,h_2),(x_+,g_1),(x_+,g_2), the word, the orders of g_2, g_3, Disc of C_b at the levels |w|=1.
Expected: V bounded if C_b has Disc != 0 and no non-minimal point; if V -> infinity, then at least one of the four pairings -> 0.
usage: python bounded_test.py SEED"""
import sys
import numpy as np
from walk import *
from flow import expi
from flow2 import analyse, names_of, gram0, evalnorm
import warnings
warnings.filterwarnings('ignore')


def order_at(poly, w0, tol=1e-7):
    """order of vanishing of a polynomial (ascending coefficients) at w0"""
    c = np.array(poly, complex); n = 0; s = max(abs(c))
    if s < 1e-12:
        return 'zero polynomial'
    while n < 30:
        if abs(np.polyval(c[::-1], w0)) > tol * s:
            return n
        c = c[1:] * np.arange(1, len(c)); n += 1; s = max(abs(c))
    return n


def polys(C):
    F = Fcoef(C); n = 32
    ws = np.exp(2j * np.pi * np.arange(n) / n)
    g2 = []; g3 = []
    for w in ws:
        a, b = g23(quartic(F, w)); g2.append(a); g3.append(b)
    g2 = np.fft.fft(g2) / n; g3 = np.fft.fft(g3) / n
    return g2[:9], g3[:13], disc_poly(F)[:25]


def randherm(rng):
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    return (A + A.conj().T) / 2


def row(C):
    d = analyse(C)
    nm = names_of(d['ym']); np_ = names_of(d['yp']); Gp0 = np.linalg.pinv(gram0(nm), rcond=1e-9)
    x, V = evalnorm(d, nm, np_, Gp0)
    y = dict(zip(['-' + n for n in nm] + ['+' + n for n in np_], x))
    th = [float(np.angle(c['w'])) for c in sorted([c for c in crit(d['C']) if c['real']], key=lambda c: np.angle(c['w']))]
    r = d['r']
    ph = {}
    for j, i in enumerate(d['Ns'], 1):
        ph['N%d' % j] = (th[i], d['gaps'][i])
    for j, i in enumerate(d['Gs'], 1):
        ph['G%d' % j] = (th[i], d['gaps'][i])
    return d, V, (y['-h1'], y['-h2'], y['+h1'], y['+h2']), ph


def family(name, Cb, H, w0=None, epss=(.3, .1, .03, .01, .003, .001)):
    g2, g3, D = polys(Cb)
    print('== %s: max|Disc| %.1e; orders of (g2,g3,Disc) at w0: %s' % (name, max(abs(D)), None if w0 is None else (order_at(g2, w0), order_at(g3, w0), order_at(D, w0, 1e-6))))
    for e in epss:
        try:
            d, V, p, ph = row(Cb @ expi(e * H))
            print('  eps %.3g V %.1f pairings h1 %.4f h2 %.4f g1 %.4f g2 %.4f  min*sqrt(V) %.3f  %s' % (e, V, *p, min(p) * V ** .5, d['word']),
                  ' '.join('%s[%.3f,+%.3f]' % (k, *v) for k, v in ph.items()), flush=True)
        except Exception as ex:
            print('  eps %.3g failed %s' % (e, repr(ex)[:80]), flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    # A: eigenvalue 1 of multiplicity 3 at k = 0: triple point, non-minimal point w = 1
    u = rng.normal(size=4) + 1j * rng.normal(size=4); u /= np.linalg.norm(u)
    al = rng.uniform(1, 5)
    Cb = np.eye(4) + (np.exp(1j * al) - 1) * np.outer(u, u.conj())
    # the family is not normalised to det = 1: levels are multiplied by det^(-1/2) in analyse
    family('triple real point', Cb, randherm(rng), 1.0)
    # C: double eigenvalue at a real point (wall W_D)
    Q = haar(rng); al, be = rng.uniform(1, 2.5), rng.uniform(3, 5.5)
    Cb = Q @ np.diag([1, 1, np.exp(1j * al), np.exp(1j * be)]) @ Q.conj().T
    family('double eigenvalue', Cb, randherm(rng), 1.0)
    # B: c_13 = 0
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A[0, 2] = 0
    c3 = A[:, 2] / np.linalg.norm(A[:, 2]); cols = [c3]
    for v in A[:, [0, 1, 3]].T:
        for q in cols:
            v = v - q * (q.conj() @ v)
        cols.append(v / np.linalg.norm(v))
    Cb = np.array([cols[1], cols[2], cols[0], cols[3]]).T
    family('c_13 = 0', Cb, randherm(rng))
    # D: diagonal coin, Disc = 0 identically
    Cb = np.diag(np.exp(1j * rng.uniform(0, 6.28, 4)))
    family('diagonal coin', Cb, randherm(rng))
    # E: m_13 = 0
    # choose first a random unitary and rotate it so that m_13 = 0 by one-parameter search in two real parameters
    from scipy.optimize import fsolve
    C0 = haar(rng); H1, H2 = randherm(rng), randherm(rng)
    f = lambda t: (lambda m: [m.real, m.imag])(np.linalg.det((C0 @ expi(t[0] * H1 + t[1] * H2))[np.ix_([0, 2], [0, 2])]))
    for tr in range(20):
        t, inf, ok, msg = fsolve(f, rng.normal(size=2) * .3, full_output=True)
        if ok == 1:
            break
    Cb = C0 @ expi(t[0] * H1 + t[1] * H2)
    print('m_13 =', abs(np.linalg.det(Cb[np.ix_([0, 2], [0, 2])])))
    family('m_13 = 0', Cb, randherm(rng))
