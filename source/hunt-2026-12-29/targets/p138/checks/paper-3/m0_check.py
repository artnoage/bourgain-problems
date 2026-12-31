# smallest m_0 (order of magnitude) for which delta_n K_{n+1} >= m_{n+1} for all n; M = 10^15 (Section 8.3), delta_n = 2^{-n-7}
from math import log2
from fractions import Fraction
M=10**15
def ok(m0):
    m=m0
    for n in range(0,20000):
        m1=-((-1001*m)//1000)            # ceil((1+mu) m)
        if m1/(2*M) < n+7+log2(m1): return False,n
        m=m1
        if m/(2*M) > 5e4: break
    return True,None
lo,hi=10**15,10**19
while hi-lo>10**12:
    mid=(lo+hi)//2
    if ok(mid)[0]: hi=mid
    else: lo=mid
print("delta_n K_{n+1} >= m_{n+1} for all n  <=>  m_0 >= %.4e = %.1f M"%(hi,hi/M), " fails first at n=",ok(lo)[1])
# (gamma)/(beta) switch and other thresholds
print("A^kappa K_{n+1} <= A^{kappa/2} in case (beta): 0.0198 m_0 + 0.04 >= 1.02 m_0/M + 7  <=> m_0 >= %.1f"%((7-0.04)/(0.0198-1.02/M)))
print("(13.6) second line: m_n >= %.1f"%(3e-5/(1e-5-0.99e-5-0.1*3e-8*1.001)))
