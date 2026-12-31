"""Step 4, second part: ||kappa*W_s||_1 against ||kappa|| (||W_s||_1 - 2||W''||_1) and 3N/2^s, for small groups;
Step 5: gamma; both from Fourier coefficients (FFT on a fine grid)."""
import numpy as np
from math import prod
from exact_example import mass_pi, count, norm_diff
def psi_arr(n,P): return sum((n%p!=0).astype(float) for p in P)
def ws(s,n):
    a,b,c=2.0**(s-1),2.0**s,2.0**(s+1); n=n.astype(float)
    return np.where((n>a)&(n<=b),(n-a)/(b-a),np.where((n>b)&(n<c),(c-n)/(c-b),0.0))
def l1(coef,G):               # coefficients for n=0..len-1
    v=np.fft.fft(coef,G); return np.abs(v).mean(), v
for P,h in [((2,3,5),0),((2,3,5,7),0),((2,3,5,7),1),((3,7,11),0),((5,7,11),2),((2,3,5,7,11),1)]:
    N=prod(P); nk=float(norm_diff(h,h+1,P))
    s=int(np.ceil(np.log2(36*N)))
    n=np.arange(0,2**(s+1)); G=2**(s+4)
    ps=psi_arr(n,P); kh=1/(1+2.0**h*ps)-1/(1+2.0**(h+1)*ps)
    W=ws(s,n)
    a,_=l1(kh*W,G); w1,v=l1(W,G)
    t=2*np.pi*np.arange(G)/G; t=np.minimum(t,2*np.pi-t)
    wpp=np.abs(v)[t>=np.pi/N].sum()/G
    print(P,"h",h,"s",s,"| ||k||=%.4f ||W_s||=%.4f ||W''||=%.5f <= 3N/2^s=%.5f | ||k*W_s||=%.4f >= %.4f ; ratio to ||k|| ||W_s||: %.4f"%(nk,w1,wpp,3*N/2**s,a,nk*(w1-2*wpp),a/(nk*w1)))
    assert wpp<=3*N/2**s and a>=nk*(w1-2*wpp)-1e-9 and w1>=1
