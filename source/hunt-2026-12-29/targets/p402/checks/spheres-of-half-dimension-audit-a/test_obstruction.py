"""High-precision test of Lemma 1 and Proposition 2 of NOTE-OBSTRUCTION-DIMENSION-FIVE.md  (no part of a proof).
   R^{1,3(p+1)} = R e0 + P0 + P1 + P2, dim P_k = p+1 (p=1: d=5; p=2: d=8).
   g in SO^+(R e0 + P_k): ge0 = ch e0 + sh a, g^{-1}e0 = ch e0 + sh b."""
import mpmath as mp, random
mp.mp.dps = 80
random.seed(5)
R = mp.mpf
def unit(n, near=None, eps=None):
    v = [R(random.gauss(0, 1)) for _ in range(n)]
    if near is not None: v = [x+R(eps)*y for x, y in zip(near, v)]
    s = mp.sqrt(mp.fsum(x*x for x in v)); return [x/s for x in v]
def dot(a, b): return mp.fsum(x*y for x, y in zip(a, b))
class Boost:
    """g = (rotation a<-b composed with) hyperbolic element with g^{-1}e0 direction b, ge0 direction a in P_k,
       acting on (xi, v) with v in P_k:  g = R_a B(d) R_b^T,  R_a, R_b rotations with first column a, b."""
    def __init__(s, k, ch, a, b, n):
        s.k, s.ch, s.sh, s.a, s.b, s.n = k, ch, mp.sqrt(ch*ch-1), a, b, n
        s.U = None
    def __call__(s, x):
        # x = [xi, v0, v1, v2]
        xi, v = x[0], x[1+s.k]
        vb = dot(v, s.b)
        # g = translation along axis: component along b goes to component along a with opposite orientation
        xi2 = s.ch*xi-s.sh*vb
        along = s.sh*xi-s.ch*vb          # coefficient of a
        rest = [vi-vb*bi for vi, bi in zip(v, s.b)]     # orthogonal to b; map b^perp isometrically onto a^perp
        # isometry sending b -> -a ... use reflection taking b to a (or -a), it maps b^perp to a^perp
        w = [bi-ai for ai, bi in zip(s.a, s.b)]; w2 = dot(w, w)
        if w2 > R(10)**-40:
            c = 2*dot(rest, w)/w2; rest = [ri-c*wi for ri, wi in zip(rest, w)]
        nv = [along*ai+ri for ai, ri in zip(s.a, rest)]
        y = list(x); y[0] = xi2; y[1+s.k] = nv; return y
def form(x, y): return x[0]*y[0]-mp.fsum(dot(u, v) for u, v in zip(x[1:], y[1:]))
def e0(n): return [R(1)]+[[R(0)]*n for _ in range(3)]

worst = {}
for p in (1, 2):
    n = p+1
    # sanity: g preserves the form
    for _ in range(50):
        g = Boost(random.randrange(3), R(random.uniform(2, 50)), unit(n), unit(n), n)
        x = [R(random.gauss(0, 1))]+[[R(random.gauss(0, 1)) for _ in range(n)] for _ in range(3)]
        y = [R(random.gauss(0, 1))]+[[R(random.gauss(0, 1)) for _ in range(n)] for _ in range(3)]
        assert abs(form(g(x), g(y))-form(x, y)) < R(10)**-60
    # Lemma 1: random reduced words with cosh d >= 4, all patterns, adversarial directions
    mn = R(10)
    for _ in range(4000):
        m = random.randint(1, 9); ks = [random.randrange(3)]
        while len(ks) < m:
            k = random.randrange(3)
            if k != ks[-1]: ks.append(k)
        gs = []
        x = e0(n); prod = R(1)
        for k in reversed(ks):
            ch = R(4)*(1+R(random.choice([0, 0, .01, 1, 20]))*R(random.random()))
            # adversarial: b parallel to the present component v^(k) (makes xi small)
            v = x[1+k]; nv = mp.sqrt(dot(v, v))
            b = [t/nv for t in v] if nv > 0 and random.random() < .8 else unit(n)
            g = Boost(k, ch, unit(n), b, n); x = g(x); prod *= ch/2
        mn = min(mn, x[0]/prod)
    worst['Lemma 1, p=%d: min cosh d_g/prod(cosh d_i/2) (claim >=1)' % p] = mn
    # Proposition 2
    w2 = R(0); wex = R(0)
    for _ in range(1500):
        q = random.randint(1, 5); T = R(10)**random.choice([1, 2, 4, 8]); th = R(random.choice([0, .05, .25, .49])); K0 = R(random.choice([4, 6, 20]))
        base = K0*T**(R(1)/2+th)
        x = e0(n); s = R(0); xs = []
        for i in range(3*q, 0, -1):
            k = i % 3; ch = base*(1 if random.random() < .5 else R(random.uniform(1, 3)))
            v = x[1+k]; nv = mp.sqrt(dot(v, v)); sg = random.choice([-1, 1])
            b = [sg*t/nv for t in v] if nv > 0 and random.random() < .9 else unit(n)
            x = Boost(k, ch, unit(n), b, n)(x); s += mp.log(ch)
            if i == 3*q-2: wex = max(wex, abs(mp.log(x[0])-s))      # exact identity for three factors
        v = x[1]; nv = mp.sqrt(dot(v, v)); sg = random.choice([-1, 1])
        z = [sg*t/nv for t in v] if nv > 0 and random.random() < .9 else unit(n)
        val = x[0]-dot(z, x[1])
        lhs = abs(T*mp.log(val)-T*s); rhs = 40*q*K0**-2*T**(-2*th)
        w2 = max(w2, lhs/rhs)
    worst['Prop. 2, p=%d: max LHS/RHS (claim <=1)' % p] = w2
    worst['three factors, p=%d: |log cosh d(g1g2g3)-sum| (claim 0)' % p] = wex
    # pattern 0,1,0: interaction is really there
    ch = R(10)**6
    g1 = Boost(0, ch, unit(n), [R(1)]+[R(0)]*(n-1), n); g2 = Boost(1, R(50), unit(n), unit(n), n); g3 = Boost(0, ch, [R(1)]+[R(0)]*(n-1), unit(n), n)
    x = g1(g2(g3(e0(n)))); worst['pattern 0,1,0, p=%d, middle block cosh=50: log ratio (not 0; expected log(1-1/50))' % p] = mp.log(x[0]/(ch*ch*50))
for k, v in worst.items(): print('%-95s %s' % (k, mp.nstr(v, 8)))
print('log(1-1/50) =', mp.nstr(mp.log(1-R(1)/50), 8))
