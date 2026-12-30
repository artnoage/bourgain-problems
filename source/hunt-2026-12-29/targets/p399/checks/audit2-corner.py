# Second derivation of (E3): in log coordinates the operator between two circles crossing at angle w is a convolution
# with kernel e^{-|u|/2} e^{iT F(u)}, F=1/2 log(2cosh u - 2cos w).  sup of |FT| (norm of the corner operator) by FFT.
import numpy as np, mpmath as mp
# check F''
for w in [0.3,1.0,mp.pi/2]:
    for s in [1,-1]:
        F=lambda u: mp.log(2*mp.cosh(u)-s*2*mp.cos(w))/2
        for u in [0.7,-1.9,3.1]:
            assert abs(mp.diff(F,u,2)-(1-s*mp.cos(w)*mp.cosh(u))/(2*(mp.cosh(u)-s*mp.cos(w))**2))<1e-8
print("F'' formula ok")
def sup(T,w):
    U=.5*np.log(T)+9; N=int(2**np.ceil(np.log2(U*T*1.3+1e5))); u=-np.arange(N)/N*U; du=U/N
    # remove linear phase |u|/2 (only shifts xi)
    Fv=.5*np.log1p(np.exp(2*u)-2*np.cos(w)*np.exp(u))
    k=np.exp(u/2)*np.exp(1j*T*Fv)
    if w<1.5: k[u>-0.05]=0      # stay away from u=0 only if circles nearly tangent; harmless
    return np.abs(np.fft.fft(k,2*N)).max()*du
for w,name,ex in [(np.pi/2,'right angle',.25),(1.0,'angle 1.0',1/3)]:
    for T in [1e2,1e3,1e4,1e5,1e6]:
        s=sup(T,w); print(name,'T=%.0e norm=%.5f  norm*T^%.3f=%.4f'%(T,s,ex,s*T**ex))
