# Far energy sum of Lemma 9.2 for theta=1/100 on a logarithmic scale f=e^L, L up to 4000 (integers with up to 1740 digits).
# T(L) = f * |sum k_n/a_n| * y_f y_{f-r} / |k.n^2| ;  the sum over f<=N is ~ int^{log N} T(L) dL.
# Question: is T integrable (uniformity in N), and where does it start to decay?  Evidence only.
from mpmath import mp, mpf, exp, log, floor, sqrt, fabs
th = mpf(1) / 100; l0 = mpf(3)
def lam(n): return l0 + fabs(mpf(n)) ** th if n else l0
def term(kv):
    """kv: dict n->k_n (integers). Returns |sum k_n/a_n| prod y_n^{|k_n|} / |k.n^2| with y_n^2=lam_n a_n and without the factors y of near legs"""
    s = sum(c * exp(2 * lam(n)) for n, c in kv.items())
    kn = abs(sum(c * n * n for n, c in kv.items()))
    return fabs(s), kn
def run(near, far, label):
    rows = []
    for L in [5, 10, 20, 50, 100, 200, 300, 400, 500, 600, 700, 800, 1000, 1500, 2000, 3000, 4000]:
        mp.dps = int(L / 2.302585) * 2 + 60
        f = int(floor(exp(mpf(L))))
        kv = far(f)
        s, kn = term(kv)
        big = sorted([n for n in kv], key=lambda n: -abs(n))[:2]          # the two largest legs
        Y = mpf(1)
        for n in big: Y *= sqrt(lam(n)) * exp(-lam(n))
        T = f * s * Y / kn
        nocan = f * exp(2 * lam(max(kv, key=abs))) * Y / kn
        rows.append((L, float(T), float(nocan)))
    print(label); print('   L=log f : T(L)  [without cancellation]')
    print('   ' + '  '.join('%d: %.2e [%.1e]' % r for r in rows))
def two(c, d):
    r = d - c
    return lambda f: {f: 1, c: 1, f - r: -1, d: -1}
run(None, two(0, 1), 'two far legs f,f-1; near legs 0,1')
run(None, two(-1, 3), 'two far legs f,f-4; near legs -1,3')
run(None, two(2, -5), 'two far legs f,f+7; near legs 2,-5')
# three far legs g1=f, g2=e^{L/2}, g3=g1+g2-c ; the factor y_{g2} and the sum over g2 are not included
def three(f):
    g2 = int(floor(sqrt(mpf(f)))) + 3
    return {f: 1, g2: 1, f + g2 - 1: -1, 1: -1}
run(None, three, 'three far legs f, sqrt f, f+sqrt f-1; near leg 1  (T still to be multiplied by y_{g2}, and summed over g2)')
