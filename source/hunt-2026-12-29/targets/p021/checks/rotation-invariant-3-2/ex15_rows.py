# Row sums of Example 15: (11.7) with the true norms, the sums of M_i(s) in Step 3, and the dyadic pieces in Step 4
import numpy as np
def m(h): return 1 if h <= 0 else 2**(h//4)
primes = [2,3,5]; N = 30
LOG = 15; SZ = 2**LOG                          # frequencies |n| < SZ/2
n = np.fft.fftfreq(SZ, 1/SZ).astype(int)
psi = sum((n % p != 0).astype(float) for p in primes)
S = lambda h: 1/(1+2.0**h*psi)
def V(s):
    if s < 0: return np.zeros(SZ)
    return 2*np.maximum(0,1-np.abs(n)/2.0**(s+1))-np.maximum(0,1-np.abs(n)/2.0**s)
def om(sig): return V(sig[1])-V(sig[0]-1)
def omt(sig): return V(sig[1]+1)-V(sig[0]-2)
def L1(c): return np.abs(np.fft.ifft(c)*SZ).mean()     # L^1(m)-norm of the polynomial, by its values at SZ points
smax = 11
def parts(h):
    k = m(h); return [(q*k, q*k+k-1) for q in range(0, smax//k+1)]
def e(h, hp): return 2.0**((hp-h)/2)*(1-S(h))*S(hp+1)
print("L1 norms of omega_sigma, omega~_sigma (bound 6):", max(L1(om((a,b))) for a in range(0,9) for b in range(a,10)), max(L1(omt((a,b))) for a in range(0,9) for b in range(a,10)))
# (11.7) with true norms for some rows
for h, sig in [(-3,(5,5)),(0,(4,4)),(0,(8,8)),(3,(6,6)),(4,(6,7)),(8,(4,7)),(12,(0,7))]:
    assert sig[1]-sig[0]+1 == m(h) and sig[0] % m(h) == 0
    tot = 0; bound = 0
    for hp in range(h-24, h+25):
        cnt = 0
        for sp in parts(hp):
            c = om(sig)*omt(sp)
            if np.any(c != 0):
                cnt += 1
                if abs(h-hp) <= 12: tot += L1(e(h,hp)*c)
        bound += 72*2.0**(-abs(h-hp)/2)*(5*m(h)/m(hp)+2)
        assert cnt <= (m(h)+4)/m(hp)+2 <= 5*m(h)/m(hp)+2 and m(h)/m(hp) <= 2*2**(abs(h-hp)/4)
    print("row (h,sigma)=(%d,%s): sum of true norms (|h-h'|<=12) = %.2f ; bound of the text (partial sum) %.0f" % (h, sig, tot, bound))
# Step 3: r_i(n) and Sum_s M_i(s)
def W(s):
    out = np.zeros(SZ); 
    if s == 0: out[(n==0)|(n==1)] = 1; return out
    a = 2.0**(s-1); pos = n > 0
    out[pos] = np.maximum(0, np.minimum((n[pos]-a)/a, (4*a-n[pos])/(2*a))); return out
worstr = 0; worstM = 0
nn = np.arange(1, 2**13); ps = sum((nn % p != 0).astype(float) for p in primes)
wtab = np.array([[1.0 if x in (0,1) else 0.0 for x in nn]]+[np.maximum(0,np.minimum((nn-2.0**(s-1))/2.0**(s-1),(2.0**(s+1)-nn)/2.0**s)) for s in range(1,16)])
assert np.allclose(wtab.sum(0), 1)
def SS(h): return 1/(1+2.0**h*ps)
col = np.zeros(len(nn))
for hp in range(-60, 61):
    k = m(hp); inner = np.zeros(len(nn))
    if k > 64: inner = 1.0*np.ones(len(nn))      # one block (0..k-1) contains everything relevant, w~ = 1
    else:
        for q in range(0, 16//k+1):
            lo, hi = max(0,q*k-1), min(15, q*k+k)
            if lo <= 15: inner += wtab[lo:hi+1].sum(0)
    assert inner.max() <= 3+1e-9
    col += (2.0**hp*ps)**.5*SS(hp+1)*inner
for h in range(-10, 13):
    k = m(h); u = (2.0**h*ps)**.5*SS(h)
    for q in range(0, 13//k):
        ws = wtab[q*k:q*k+k].sum(0); r = u*ws*col
        worstr = max(worstr, (r/(21*min(1,2.0**(-h/2)))).max())
        M = sum(r[(nn>=2**s)&(nn<2**(s+1))].max() for s in range(0,13))
        worstM = max(worstM, M)
print("Step 3: max r_i(n)/(21 min(1,2^{-h/2})) = %.3f ;  max_i Sum_s M_i(s) = %.3f (bound 42)" % (worstr, worstM))
# Step 4, last part: kappa * W_s for N=30, h=1 (kappa = pi_1 - pi_2)
for h in (0,1,2):
    kc = S(h)-S(h+1); knorm = np.abs(np.fft.ifft((1/(1+2.0**h*sum((np.arange(N)%p!=0).astype(float) for p in primes)))-(1/(1+2.0**(h+1)*sum((np.arange(N)%p!=0).astype(float) for p in primes))))).sum()
    for s in (5,7,9,11,12):
        lhs = L1(kc*W(s)); wn = L1(W(s))
        print("h=%d s=%d: ||k*W_s||_1 = %.4f, ||k|| ||W_s||_1 = %.4f, lower bound ||k||(||W_s||-6N/2^s) = %.4f, max coeff of k %.4f" % (h, s, lhs, knorm*wn, knorm*(wn-6*N/2.0**s), np.abs(kc).max()))
