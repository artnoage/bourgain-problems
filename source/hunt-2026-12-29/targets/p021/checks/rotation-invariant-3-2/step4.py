# Step 4: ||pi_h - pi_{h+1}|| >= 1/4 for h >= 4 and d large.
# (A) the integrals of g; (B) exact law of Y for "P_a = infinity" (beta-binomial, closed formula) and the resulting lower bound;
# (C) comparison with exact enumeration for small d and true primes; (D) the numbers of the text for d = 8 e^{2 t0}.
from mpmath import mp, mpf, gamma, loggamma, exp, log, quad, sqrt, inf, findroot
import itertools, math
mp.dps = 40   # (B) uses 140 digits, because log-gamma values of size d log d cancel
for h in range(0, 8):
    t0 = mpf(2)**(h+1)*log(2)
    g = lambda t: mpf(2)**(-h)*(exp(-mpf(2)**(-h-1)*t)**2-exp(-mpf(2)**(-h-1)*t)/2)
    I1 = quad(g, [0, t0/2, t0]); I2 = quad(g, [t0, 4*t0, 16*t0, 64*t0, 256*t0])
    mx = max(abs(g(t0*mpf(k)/200)) for k in range(0, 4000))
    assert abs(I1-mpf(1)/4) < 1e-25 and abs(I2+mpf(1)/4) < 1e-25 and mx <= mpf(2)**(-h-1)*(1+mpf(10)**-30)
print("(A) int_0^{t0} g = 1/4, int_{t0}^inf g = -1/4, |g| <= 2^{-h-1}: ok for h=0..7")

# (B) P_a = infinity: Y ~ Bin(d,e^{-t}); law of Y under pi_h: P(Y<=k) = [G(k+1+a)/G(k+1)]/[G(d+1+a)/G(d+1)], a = 2^{-h}
def cdf(k, d, a): return exp(loggamma(k+1+a)-loggamma(k+1)-loggamma(d+1+a)+loggamma(d+1))
def pmf(k, d, a):   # by integration, to test the closed formula
    f = lambda t: a*exp(-a*t)*math.comb(d,k)*exp(-k*t)*(1-exp(-t))**(d-k)
    return quad(f, [0,1,2,4,8,16,32,64,128,256,512])
for d, a in ((5, mpf(1)/2), (9, mpf(1)/4)):
    s = mpf(0)
    for k in range(0, d+1):
        s += pmf(k, d, a); assert abs(s-cdf(k, d, a)) < 1e-12
print("(B) closed formula for the law of Y (P=infinity) agrees with the integrals")
def bestTV(d, h):
    mp.dps = 140
    try: return bestTV0(d, h)
    finally: mp.dps = 40
def bestTV0(d, h):    # 2 max_k (F_{h+1}(k)-F_h(k)), search over integers (unimodal)
    a = mpf(2)**(-h); f = lambda k: 2*(cdf(k,d,a/2)-cdf(k,d,a))
    lo, hi = 0, d
    while hi-lo > 3:
        m1 = lo+(hi-lo)//3; m2 = hi-(hi-lo)//3
        if f(m1) < f(m2): lo = m1
        else: hi = m2
    return max((f(k), k) for k in range(lo, hi+1))
for h in (2,3,4,5,6):
    row = []
    for e in (1,2,3,5,10,20,40):
        d = 10**e; v, k = bestTV(d, h); row.append("d=1e%d: %.4f" % (e, v))
    print("   h=%d  lower bound for the norm, P=infinity:" % h, "; ".join(row), "; limit 1/2")

# (C) exact enumeration for true primes, the norm and the lower bound by the law of Y
def norm_exact(primes, h):
    d = len(primes); a1 = 2.0**h; tot = 0.0; law = [0.0]*(d+1)
    for pat in itertools.product((0,1), repeat=d):
        # E_k: coefficients of prod_a (1+z(P_a [x_a=1]-1))
        E = [1.0]
        for P, x in zip(primes, pat):
            c = P*x-1.0; E = [ (E[i] if i < len(E) else 0)+(c*E[i-1] if i > 0 else 0) for i in range(len(E)+1)]
        val = sum(Ek*(1/(1+a1*k)-1/(1+2*a1*k)) for k, Ek in enumerate(E))/math.prod(primes)
        mult = math.prod(P-1 for P, x in zip(primes, pat) if not x)
        tot += mult*abs(val); law[sum(pat)] += mult*val
    return tot, sum(abs(v) for v in law)
pr = [2,3,5,7,11,13,17,19,23,29,31,37]
for h in (0,1,2,3,4):
    print("(C) h=%d:" % h, " ".join("d=%d: %.4f (Y: %.4f)" % ((d,)+norm_exact(pr[:d], h)) for d in (2,4,6,8,10,12)))
big = [10007,10009,10037,10039,10061,10067,10069,10079,10091,10093]
for h in (0,2,4):
    v = norm_exact(big, h); b = bestTV(10, h)[0]
    print("(C) ten primes near 10^4, h=%d: norm %.4f, law of Y %.4f, closed formula for P=infinity %.4f" % (h, v[0], v[1], b))
# (D)
for h in (4,5,6):
    t0 = mpf(2)**(h+1)*log(2); d = 8*exp(2*t0); eta = exp(2*t0)/d
    print("(D) h=%d: d(h) = 8 e^{2 t0} = 2^%d; bound 1/2-2^{1-h}-eta = %s" % (h, int(mp.nint(log(d,2))), mp.nstr(mpf(1)/2-mpf(2)**(1-h)-eta, 6)))
