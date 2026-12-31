"""High precision check of the numerical constants in Sections 6-9 (and of my second proof of Proposition 9)."""
from mpmath import mp, mpf, log, exp, sqrt, pi, e, ceil, quad, inf
mp.dps = 40
ok = lambda name, c: print(("OK   " if c else "FAIL ")+name) or (c or (_ for _ in ()).throw(AssertionError(name)))
# Section 5 numbers used in 6, 7
cs = exp(-2)/(3*sqrt(2))
ok("3 sqrt2 c_* = e^-2", abs(3*sqrt(2)*cs-exp(-2)) < mpf(10)**-35)
ok("6 beta eta = 2sqrt2/3 c_* < c_*  (beta = 2sqrt2 c_*/delta, eta = delta/18)", abs(6*2*sqrt(2)*cs/18-2*sqrt(2)/3*cs) < mpf(10)**-35 and 2*sqrt(2)/3 < 1)
ok("4 - log 4 > 2", 4-log(4) > 2)
ok("2*(16/15) <= 4", mpf(32)/15 <= 4)
# Cor 3(c)
C1 = mpf(1)
ok("Hoeffding exponent: (m/sqrt2)^2/(2 m (2C1)^2) = m/(16 C1^2)", (mpf(1)/2)/(2*4) == mpf(1)/16)
# Lemma 10
for N in [512, 513, 600, 1000, 10**4, 10**6]:
    N = mpf(N); s0 = N/16
    tail = 2*N/s0*exp(-s0**2/(4*N))
    assert abs(tail-32*exp(-N/1024)) < mpf(10)**-25
    true_tail = sqrt(pi*N)*mp.erfc(s0/(2*sqrt(N)))
    assert true_tail <= tail
    assert N/4-N/16-32 >= N/8
ok("Lemma 10: tail integral and N/4 - N/16 - 32 >= N/8 for N >= 512", True)
ok("Lemma 10: fails below 512 as written (511)", mpf(511)*3/16-32 < mpf(511)/8)
# Section 8
r = mpf(5000)
s = 7/(r-1)+r/(r-1)**2
s2 = mp.nsum(lambda t: r**(-t)*(7+t), [1, inf])
ok("sum r^-t (7+t) = 7/(r-1)+r/(r-1)^2 = %s < 1/512 = %s" % (mp.nstr(s, 8), mp.nstr(mpf(1)/512, 8)), abs(s-s2) < mpf(10)**-20 and s < mpf(1)/512)
ok("2 pi/700 < 1/100", 2*pi/700 < mpf(1)/100)
ok("log(700*2^t) <= 7+t", log(700) <= 7 and log(2) <= 1)
ok("1/8 - 2/100 >= 1/10", mpf(1)/8-mpf(2)/100 >= mpf(1)/10)
print("     C_5 =", 2048+10*(1+5000))
# Section 9
for rho in [mpf(1), mpf('0.5'), mpf('0.01')]:
    th = rho**2/2
    assert th <= mpf(1)/2 and abs(th*rho**2-th**2-rho**4/4) < mpf(10)**-30
ok("Theorem R: theta rho^2 - theta^2 = rho^4/4 at theta = rho^2/2 <= 1/2", True)
# my second proof of Proposition 9
R = mpf(1000)
sig = mp.nsum(lambda t: R**(-t)*log(4*e*R**(2*t)), [1, inf])
ok("second proof: 2 sigma(1000) = %s <= log2/20 = %s" % (mp.nstr(2*sig, 8), mp.nstr(log(2)/20, 8)), 2*sig <= log(2)/20)
ok("second proof: 2*2^(-n/20) <= 1/4 for n >= 60; 75/n <= 1/4 for n >= 300", 2*mpf(2)**(-3) <= mpf(1)/4 and mpf(75)/300 <= mpf(1)/4)
# number of integer points of the l1 ball: sum 2^i C(N,i) C(D,i) <= (4 e b/a)^a
from math import comb
for N in range(1, 14):
    for D in range(1, 30):
        a, b = min(N, D), max(N, D)
        cnt = sum(2**i*comb(N, i)*comb(D, i) for i in range(a+1))
        assert cnt <= (4*mp.e*b/a)**a
ok("second proof: |{z in Z^N : |z|_1 <= D}| <= (4eb/a)^a for N<14, D<30", True)
