# Exact (rational) checks of Example 15, Steps 1-3, on small products of cyclic groups.
# Everything that contains 2^{h/2} is conjugated by the diagonal matrix diag(2^{h/2}); this makes the entries rational.
from fractions import Fraction as Fr
from itertools import product
import math, sys

def psi(n, primes): return sum(1 for p in primes if n % p)
def S(h, n, primes): return 1/(1+Fr(2)**h*psi(n, primes))

def w(s, n):
    if n < 0: return Fr(0)
    if s < 0: return Fr(0)
    if s == 0: return Fr(1) if n in (0,1) else Fr(0)
    a, b, c = 2**(s-1), 2**s, 2**(s+1)
    if n <= a or n >= c: return Fr(0)
    return Fr(n-a, a) if n <= b else Fr(c-n, b)

def m(h): return 1 if h <= 0 else 2**(h//4)

def sigma_of(h, s):         # the interval of P_h that contains s
    q = s//m(h); return (q*m(h), q*m(h)+m(h)-1)

# partition of unity, w_r w_s = 0 for |r-s|>=2, V_s = w_0+...+w_s for n>=0
def Vhat(s, n):
    if s < 0: return Fr(0)
    return 2*max(Fr(0), 1-Fr(abs(n), 2**(s+1))) - max(Fr(0), 1-Fr(abs(n), 2**s))
for n in range(0, 1100):
    vals = [w(s, n) for s in range(0, 13)]
    assert sum(vals) == 1
    for r in range(13):
        for t in range(r+2, 13): assert vals[r]*vals[t] == 0
    for s in range(0, 11): assert sum(vals[:s+1]) == Vhat(s, n)
print("partition of unity, disjointness, V_s = w_0+..+w_s: exact, n<1100")

primes = [2,3,5]; N = 30
Hm = 24   # truncation |h| <= Hm of the level index; the defect of the telescoping sum is known exactly
def wsig(sig, n): return sum(w(s, n) for s in range(max(0,sig[0]), sig[1]+1))
def wtil(sig, n): return sum(w(s, n) for s in range(max(0,sig[0]-1), sig[1]+2))

bad = 0; maxdef = 0
for n in list(range(0, 70))+[127,128,129,255,256,257,510,511,512,513,900,1023,1024,1025]:
    smax = 12
    # list the (h,sigma) with w_sigma(n) != 0 or wtilde_sigma(n) != 0
    idx = []
    for h in range(-Hm, Hm+1):
        sigs = sorted({sigma_of(h, s) for s in range(0, smax+1)})
        for sig in sigs:
            if wsig(sig, n) != 0 or wtil(sig, n) != 0: idx.append((h, sig))
        # (11.4)
        assert sum(wsig(sig, n) for sig in sigs) == 1
        for sig in sigs: assert wsig(sig, n)*wtil(sig, n) == wsig(sig, n)
    ps = psi(n, primes)
    # conjugated vectors: a_{(h,s)} = 2^{h} ... : u_h v_{h'} = 2^{(h+h')/2} psi S_h S_{h'+1};   conj:  2^{h'} psi S_h S_{h'+1}
    a = {i: S(i[0], n, primes)*wsig(i[1], n) for i in idx}
    b = {i: Fr(2)**i[0]*ps*S(i[0]+1, n, primes)*wtil(i[1], n) for i in idx}
    tr = sum(a[i]*b[i] for i in idx)           # = <b,a>; E^2 = tr * E
    expect = S(-Hm, n, primes) - S(Hm+1, n, primes)
    assert tr == expect
    if n % N == 0: assert ps == 0 and all(b[i] == 0 for i in idx)
    else: maxdef = max(maxdef, abs(1-tr))
print("E(n)^2 = (S_{-H}-S_{H+1}) E(n) exactly for the truncation |h|<=%d; largest defect |1-trace| = %.3g" % (Hm, float(maxdef)))

# (11.1): both expressions for e_{hh'} (times 2^{(h-h')/2}, rational)
for n in range(0, 31):
    for h in range(-6, 7):
        for hp in range(-6, 7):
            lhs = Fr(2)**hp*0 + Fr(2)**h*psi(n,primes)*S(h,n,primes)*S(hp+1,n,primes)     # e_{hh'} * 2^{(h-h')/2}
            assert lhs == (1-S(h,n,primes))*S(hp+1,n,primes)
            assert lhs == Fr(2)**(h-hp-1)*S(h,n,primes)*(1-S(hp+1,n,primes))
print("(11.1): both expressions for e_{hh'}: exact")
