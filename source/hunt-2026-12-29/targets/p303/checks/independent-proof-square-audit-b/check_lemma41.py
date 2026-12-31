"""Lemma 4.1: fold coins. Checks with random data:
 - (2.4) against a numerical third derivative of E along e
 - m.e_perp formula, the parabola (no zero of grad P on P=0)
 - action of the four symmetries on the four signs, computed from the COIN (not from the formulas)
 - transitivity on the 16 sign patterns
"""
import mpmath as mp, random, itertools
mp.mp.dps = 50
random.seed(7)
I = mp.mpc(0, 1)
from check41 import frame, coin, D

def rnd(lo=-2, hi=2): return mp.mpf(random.uniform(lo, hi))
sgn = lambda x: 1 if x > 0 else -1

def random_fold(sp, s, sy, s3):
    """K with Re K' = sp g g^T, sign(e1 e2)=s, sign y = sy, s3"""
    a, b = rnd(.2, 2), rnd(.2, 2)
    n = mp.sqrt(a*a+b*b); ah, bh = a/n, b/n
    g1 = rnd(.3, 2); g2 = -s*rnd(.3, 2)
    y = sy*rnd(.3, 2)
    # e with a^e1 g1 + b^ e2 g2 = 0, e1 > 0
    e1 = bh*abs(g2); e2 = s*ah*abs(g1)
    nn = mp.hypot(e1, e2); e1, e2 = e1/nn, e2/nn
    while True:
        K31, K32 = mp.mpc(rnd(), rnd()), mp.mpc(rnd(), rnd())
        val = mp.im(ah*e1*K31+bh*e2*K32)
        if sgn(val) == s3 and abs(val) > .1: break
    K = mp.matrix(3, 3)
    K[0,0], K[1,1] = sp*g1*g1, sp*g2*g2
    K[0,1] = sp*g1*g2 + I*y; K[1,0] = mp.conj(K[0,1])
    K[2,0], K[2,1] = K31, K32
    K[0,2], K[1,2] = mp.conj(K31), mp.conj(K32)
    K[2,2] = rnd()
    return K, a, b, e1, e2

def invariants(K, a, b):
    """signs from K,a,b; checks the fold condition"""
    n = mp.sqrt(a*a+b*b); ah, bh = a/n, b/n
    p, q, x, y = mp.re(K[0,0]), mp.re(K[1,1]), mp.re(K[0,1]), mp.im(K[0,1])
    assert abs(p*q-x*x) < mp.mpf(10)**-30
    # kernel of Re K' : (te1,te2)=(x,-p)  -> e=(te1/ah, te2/bh)
    e1, e2 = x/ah, -p/bh
    if e1 < 0: e1, e2 = -e1, -e2
    nn = mp.hypot(e1, e2); e1, e2 = e1/nn, e2/nn
    return (sgn(p), sgn(e1*e2), sgn(y), sgn(mp.im(ah*e1*K[2,0]+bh*e2*K[2,1]))), e1, e2

def normal_form(C, a, b):
    F, u, ah, bh = frame(a, b)
    assert mp.norm(C*u-u) < mp.mpf(10)**-35
    Cpp = F.H*C*F
    return I*(mp.eye(3)+Cpp)*mp.inverse(mp.eye(3)-Cpp)

def perm(l):
    P = mp.matrix(4, 4)
    for i, j in enumerate(l): P[i, j] = 1
    return P
PEW, PNS, PAX = perm([1,0,2,3]), perm([0,1,3,2]), perm([2,3,0,1])

def E3(C, e1, e2):
    """third order coefficient of E(xi e), from the eigenvalue near 1 at complex xi (Cauchy)"""
    n = 16; rho = mp.mpf('0.02'); s = 0
    vals = []
    for j in range(n):
        xi = rho*mp.expj(2*mp.pi*j/n)
        A = D(xi*e1, xi*e2)*C
        # Newton for det(e^{iE}A - 1)=0 starting at 0
        E = mp.mpc(0)
        f = lambda E: mp.det(mp.expj(E)*A-mp.eye(4))
        E = mp.findroot(f, (mp.mpc(0), mp.mpc('1e-4', '1e-4')), tol=1e-60, maxsteps=60)
        vals.append((xi, E))
    c = [sum(E*xi**(-k) for xi, E in vals)/n for k in range(5)]
    return c

table = {}
maxerr = [0, 0, 0, 0]
for signs in itertools.product([1, -1], repeat=4):
    for rep in range(2):
        K, a, b, e1, e2 = random_fold(*signs)
        inv, ee1, ee2 = invariants(K, a, b)
        assert inv == signs, (inv, signs)
        C = coin(K, a, b)
        n = mp.sqrt(a*a+b*b); ah, bh = a/n, b/n
        q3 = -mp.mpf(1)/2*e1*e2*mp.im(K[0,1])*mp.im(ah*e1*K[2,0]+bh*e2*K[2,1])
        if rep == 0:
            c = E3(C, e1, e2)
            maxerr[0] = max(maxerr[0], abs(c[3]-q3)); maxerr[1] = max(maxerr[1], abs(c[2]), abs(c[1]))
        # parabola: m.e_perp
        Kp = K[0:2, 0:2]
        adj = mp.matrix([[Kp[1,1], -Kp[0,1]], [-Kp[1,0], Kp[0,0]]])
        k = mp.matrix([K[0,2], K[1,2]])
        w = adj*k; m = (mp.re(w[0]), mp.re(w[1]))
        eperp = (-bh*e2, ah*e1)
        lhs = m[0]*eperp[0]+m[1]*eperp[1]
        rhs = mp.im(K[0,1])*mp.im(ah*e1*K[2,0]+bh*e2*K[2,1])
        maxerr[2] = max(maxerr[2], abs(lhs-rhs))
        assert abs(rhs) > 0
        # symmetries, from the coin
        for name, C2, a2, b2 in [("EW", PEW*C*PEW.T, a, b), ("NS", PNS*C*PNS.T, a, b),
                                 ("AX", PAX*C*PAX.T, b, a), ("CC", C.apply(mp.conj), a, b)]:
            K2 = normal_form(C2, a2, b2)
            maxerr[3] = max(maxerr[3], mp.norm(K2-K2.H))
            inv2, _, _ = invariants(K2, a2, b2)
            table.setdefault((name, signs), set()).add(inv2)
print("max |q3 - (2.4)|:", mp.nstr(maxerr[0], 5), " |c1|,|c2|:", mp.nstr(maxerr[1], 5))
print("max |m.e_perp - formula|:", mp.nstr(maxerr[2], 5))
assert all(len(v) == 1 for v in table.values())
# compare with the text
def text(name, s):
    sp, se, sy, s3 = s
    if name == "EW": return (sp, -se, -sy, -s3)
    if name == "NS": return (sp, -se, -sy, s3)
    if name == "AX": return (sp, se, -sy, -s3 if se == 1 else s3)
    if name == "CC": return (-sp, se, sy, s3)
bad = [(k, v) for k, v in table.items() if v != {text(*k)}]
print("deviations from the action stated in the text:", bad)
orbit = {(1, 1, 1, 1)}; new = set(orbit)
while new:
    nxt = set()
    for s in new:
        for g in ("EW", "NS", "AX", "CC"):
            t = next(iter(table[(g, s)]))
            if t not in orbit: nxt.add(t)
    orbit |= nxt; new = nxt
print("orbit size:", len(orbit))
