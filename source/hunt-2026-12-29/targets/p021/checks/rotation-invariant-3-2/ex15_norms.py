# Norms of the measures of Example 15 on T_N, N = product of a few small primes (floating point, double precision)
import numpy as np, math
from itertools import product

def setup(primes):
    N = int(np.prod(primes)); n = np.arange(N)
    psi = sum((n % p != 0).astype(float) for p in primes)
    return N, psi
def meas(coeff):                       # measure on Z_N with the given Fourier coefficients (n mod N)
    return np.fft.ifft(coeff)           # masses at x = e^{2 pi i k/N}: mu({x}) = N^{-1} sum_n mu^(n) x^n
def nrm(coeff): return np.abs(meas(coeff)).sum()

for primes in ([2,3,5],[2,3,5,7],[2,3,5,7,11],[2,3,5,7,11,13]):
    N, psi = setup(primes)
    S = lambda h: 1/(1+2.0**h*psi)
    pi_min = min(meas(S(h)).real.min() for h in range(-12,13)); pi_tot = max(abs(meas(S(h)).sum()-1) for h in range(-12,13))
    worst = 0
    for h in range(-14, 15):
        for hp in range(-14, 15):
            e = 2.0**((hp-h)/2)*(1-S(h))*S(hp+1)
            worst = max(worst, nrm(e)/(2*2.0**(-abs(h-hp)/2)))
    diffs = [nrm(S(h)-S(h+1)) for h in range(-6, 9)]
    print("primes", primes, "N", N, "| min mass of pi_h %.2e, total-1 %.1e | max ||eps_hh'||/(2*2^{-|h-h'|/2}) = %.4f" % (pi_min, pi_tot, worst))
    print("   ||pi_h - pi_{h+1}||, h=-6..8:", " ".join("%.4f" % x for x in diffs))
