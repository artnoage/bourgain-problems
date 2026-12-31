# One summand of Example 15 (fixed N): the norms of the rows (h,sigma) tend to 0 for h -> infinity (bound by sum_h' 36 ||eps_{hh'}|| (10*2^{|h-h'|/4}+2)); so (b) holds for a single L.
import numpy as np
for P in ((2,3,5),(2,3,5,7)):
    N = int(np.prod(P)); n = np.arange(N); psi = sum((n % p != 0).astype(float) for p in P)
    S = lambda h: 1/(1+2.0**h*psi)
    def eps(h,k):   # e_{hk} = 2^{(k-h)/2}(1-S_h)S_{k+1}; use the stable form 2^{(h+k)/2} psi S_h S_{k+1}
        return np.abs(np.fft.ifft(2.0**((h+k)/2)*psi*S(h)*S(k+1))).sum()
    print("N=%d:" % N, " ".join("h=%d: %.2e" % (h, sum(36*eps(h,k)*(10*2**(abs(h-k)/4)+2) for k in range(h-160,h+161))) for h in (0,8,16,24,32,40,60,80)))
