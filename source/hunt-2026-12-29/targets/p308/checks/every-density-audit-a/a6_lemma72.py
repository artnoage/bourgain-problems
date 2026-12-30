# Lemma 7.2: the set {a in D : G_q(a) in D} for a fat Cantor set D (nowhere dense, positive measure), compared with the limit;
# also the bound |{a in K : G_q(a) in B}| <= 4|B| for q >= 4(1+M).
import numpy as np
rng = np.random.default_rng(1)
def in_cantor(x, a, b, depth=26, first=0.12, ratio=0.35):
    """fat Cantor set in [a,b]: at level n remove the open middle part of relative length first*ratio^n"""
    x = (np.asarray(x, float)-a)/(b-a)
    ok = (x >= 0) & (x <= 1)
    x = np.clip(x, 0, 1); g = first
    for _ in range(depth):
        l = (1-g)/2
        left = x <= l; right = x >= 1-l
        ok &= left | right
        x = np.where(left, x/l, np.where(right, (x-(1-l))/l, 0.0))
        x = np.clip(x, 0, 1); g *= ratio
    return ok
def meas(a, b, depth=26, first=0.12, ratio=0.35):
    m, g = b-a, first
    for _ in range(depth): m *= 1-g; g *= ratio
    return m
for (E, a0, b0) in [(0.0, 1.0, 1.4), (0.0, 3.0, 3.6), (2.0, -1.9, -1.6)]:
    N = 4_000_000
    a = a0+(b0-a0)*(np.arange(N)+rng.random(N))/N
    inD = in_cantor(a, a0, b0)
    th = np.arccos((E-a)/4)
    M = abs(1/np.tan(th)).max()
    m0 = meas(a0, b0)
    # limit: int_D (1/pi)|{phi: a-4 sin th tan phi in D}| da, by the density y -> (1/pi) 4 sin/( (4 sin)^2+(a-y)^2 )
    ys = a0+(b0-a0)*(np.arange(4000)+0.5)/4000
    yD = in_cantor(ys, a0, b0, depth=9)
    aa = a[inD][::2000]; s = 4*np.sin(np.arccos((E-aa)/4))
    lim = np.mean([(si/(np.pi*(si**2+(ai-ys)**2))*yD).mean()*(b0-a0) for ai, si in zip(aa, s)])*m0
    print('E %.1f D in [%.1f,%.1f], |D| = %.4f (sampled %.4f), M = %.2f, limit %.5f' % (E, a0, b0, m0, inD.mean()*(b0-a0), M, lim))
    row = []
    for q in (3, 5, 7, 9, 21, 51, 101, 301, 1001, 10001):
        G = a-4*np.sin(th)*np.tan(q*th/2)
        both = (inD & in_cantor(G, a0, b0)).mean()*(b0-a0)
        B = ((G > a0) & (G < b0)).mean()*(b0-a0)/(b0-a0)
        row.append('q=%d: %.5f (|G_q in I|/|I| = %.2f%s)' % (q, both, B, ', bound 4' if q >= 4*(1+M) else ''))
    print('   '+'; '.join(row))
