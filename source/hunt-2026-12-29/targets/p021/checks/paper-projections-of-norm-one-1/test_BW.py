# (1) own proof of (B), one level (weight 1): q_i=N(1_{A_i}+i H 1_{A_i}), w=sqrt(q)/(1+sqrt(q)), phi=w^2, psi=(1-w)^2.
# (2) own proof of (W): Blaschke product theta with zeros p+i eps_m, eps_m=2^{-m^2}; theta(p+eps_n w) -> b(w)=(w-i)/(w+i) for odd n.
import numpy as np
rng=np.random.default_rng(3)
def hilb(x):
    n=len(x);F=np.fft.fft(x);k=np.fft.fftfreq(n,1/n)
    return np.real(np.fft.ifft(-1j*np.sign(k)*F))
G=2**14
for n in (50,400,1600):
    lab=np.repeat(rng.integers(0,n,G//8),8)          # disjoint sets A_i, unions of short arcs
    for N in (1e2,1e4):
        loss=0;tot=np.zeros(G);mx=0;mean0=0
        for i in range(n):
            a=(lab==i).astype(float); q=N*(a+1j*hilb(a)); r=np.sqrt(q); w=r/(1+r)
            ph=w**2; ps=(1-w)**2
            loss+=np.mean(a*abs(1-ph)); tot+=abs(1-ps); mx=max(mx,np.max(abs(ph)+abs(ps)))
            mean0=max(mean0,abs(np.mean(ps)-(1-np.sqrt(N*a.mean())/(1+np.sqrt(N*a.mean())))**2))
        print(f"n={n:5d} N={N:8.0f}: sum int_Ai|1-phi_i|={loss:.4f} (N^-1/2={N**-.5:.3f}), mean of sum|1-psi_i|/n={tot.mean()/n:.4f}, sup(|phi|+|psi|)={mx:.6f}")
b=lambda w:(w-1j)/(w+1j)
def theta(z,p,M=31):
    out=np.ones_like(z)
    for m in range(1,M): out=out*b((z-p)*2.0**(m*m))
    return out
w=np.array([0.3+0.5j,-2+1j,4+0.2j,1j])
for n in (3,5,7): print("n=",n,"|theta(p+eps_n w)-b(w)| =",np.round(abs(theta(0+2.0**(-n*n)*w,0)-b(w)),6))
