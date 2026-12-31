# Lemma 4.1 (exact) and Lemma 4.2(e) (random, abstract setting: 'low' modes |n| < Qlow, |k|>=6, at most 5 high legs)
import random
from fractions import Fraction as F
from math import isqrt
random.seed(3)
def norm2(d): return sum(v*v for v in d.values())
tested = small = szero = 0
for trial in range(400000):
    N = random.choice([1, 2, 3, 4, 5, 8, 12, 20])
    # low modes: |n| < Qlow; the proof needs Qlow > |k|+1 (n_0 is low).
    q = random.choice([6, 8, 10])
    Qlow = q+2+random.randint(0, 3)
    legs = []
    modes = list(range(-N, N+1))
    k = {}
    # random legs, then fix sum and momentum by solving with two legs
    for _ in range(q-2):
        n = random.choice(modes); s = random.choice([1, -1]); k[n] = k.get(n, 0)+s
    S = sum(k.values()); P = sum(n*v for n, v in k.items())
    # add two legs (a,s1),(b,s2): s1+s2=-S, s1 a + s2 b = -P
    if S not in (-2, 0, 2): continue
    if S == 0:
        a = random.choice(modes); b = a+P; s1, s2 = 1, -1      # a - b = -P
    else:
        s1 = s2 = -S//2; a = random.choice(modes); b = -P*s1-a
    if abs(b) > N: continue
    k[a] = k.get(a, 0)+s1; k[b] = k.get(b, 0)+s2
    k = {n: v for n, v in k.items() if v}
    if not k: continue
    assert sum(k.values()) == 0 and sum(n*v for n, v in k.items()) == 0
    kk = sum(map(abs, k.values()))
    if kk < 6: 
        assert kk == 4
        continue
    high = sum(abs(v) for n, v in k.items() if abs(n) >= Qlow)
    if high > 5: continue
    low = {n: v for n, v in k.items() if abs(n) < Qlow}
    assert low
    s = sum(low.values()); assert abs(s) <= 5
    if s == 0: e = dict(low); szero += 1
    else:
        n0 = 1
        while n0 in k: n0 += 1
        assert n0 <= kk+1 and n0 < Qlow
        assert n0 <= N, (N, k)
        e = dict(low); e[n0] = e.get(n0, 0)-s; small += 1
    assert sum(e.values()) == 0 and all(abs(n) < Qlow for n in e)
    assert sum(k.get(n, 0)*v for n, v in e.items()) == norm2(low)
    assert norm2(k) <= 36*norm2(low) and norm2(e) <= 36*norm2(low)
    assert sum(map(abs, e.values())) <= kk+5
    tested += 1
print("Lemma 4.2(e): tested", tested, "with s=0:", szero, "s!=0:", small)

# worst case for |k|_2 <= 6|k_low|_2 : |k_low|=1, five high legs on ONE mode: |k|_2^2 = 1+25 <= 36
# worst case for e: |k_low|_2=1? s=k_low-sum: |s|=|sum k_low| ; |k_low|_2=1 -> |s|=1 -> |e|_2^2=2
# Lemma 4.1 exact
sst = F(1, 10**5)
def ell(i): return F(101, 100)**i
def sig(i): return sst*(2-F(1, i+1))
def phi(x): return min(F(4,10)*x, F(11,30)+x/30, F(55,100))
def eta(i, lam): return ell(i)*phi(lam/ell(i))+sig(i)*min(lam, F(55,10)*ell(i))
ok = True
for i in list(range(0, 40))+[100, 200]:
    D = ell(i+1)-ell(i); B = 2200*(i+1)*(i+2)
    for lam in [ell(i+1), ell(i+1)*2, F(46,10)*ell(i), F(46,10)*ell(i+1), F(55,10)*ell(i), F(549,100)*ell(i+1)]:
        if lam >= ell(i+1): ok &= 6*(eta(i+1, lam)-eta(i, lam)) >= F(22,10)*D
    for lam in [F(55,10)*ell(i+1), 7*ell(i+1), 1000*ell(i+1)]:
        ok &= 4*(eta(i+1, lam)-eta(i, lam)) >= F(22,10)*D
    for lam in [F(1), ell(i)/2+F(1,2), ell(i), ell(i+1), 3*ell(i), F(46,10)*ell(i), F(55,10)*ell(i), F(55,10)*ell(i+1), 10*ell(i)]:
        if lam < 1: continue
        w = min(lam, F(55,10)*ell(i))
        # per unit of w: increments >= 2.2 D/(B l_i)
        ok &= (eta(i+1, lam)-eta(i, lam))*B*ell(i) >= F(22,10)*D*w
print("Lemma 4.1:", ok)
