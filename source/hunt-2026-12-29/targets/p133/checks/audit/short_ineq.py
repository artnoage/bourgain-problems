"""Test of the inequality  3 F(f)^2 <= D(f) H(f) N(f)^2  for f on (0,infinity) (all integrals in s=log r):
 D=int f_s^2 ds, H=int f^2 ds, N=int f^2 e^{2s} ds, F=int f^4 e^{2s} ds.
Steps:  (1) h(t)=r^{1/3} f(r), t=(3/2) r^{2/3}:  3F^2 <= (D+H/9) K^3, K=int f^2 e^{4s/3} ds   (1D sharp GN)
        (2) K^3 <= 9x/(1+9x) * H N^2,  x=D/H  (Cauchy-Schwarz + uncertainty)"""
import numpy as np
rng=np.random.default_rng(1)
s=np.linspace(-60,14,200001); ds=s[1]-s[0]
def I(g): return np.sum(g)*ds
worst=[9,9,9]
def test(f,fs):
    D=I(fs**2);H=I(f**2);N=I(f**2*np.exp(2*s));F=I(f**4*np.exp(2*s));K=I(f**2*np.exp(4*s/3)); x=D/H
    return (D+H/9)*K**3/(3*F**2), 9*x/(1+9*x)*H*N**2/K**3, D*H*N**2/(3*F**2)
# random combinations of bumps f = sum a_i sech(b_i (s-c_i)) with b_i>1 (so N finite), also signs
for trial in range(4000):
    k=rng.integers(1,5)
    f=np.zeros_like(s);fs=np.zeros_like(s)
    for i in range(k):
        a=rng.normal() if rng.random()<0.5 else rng.random()+0.05
        b=np.exp(rng.uniform(np.log(1.2),np.log(40)));c=rng.uniform(-2,2)
        th=np.tanh(b*(s-c)); sech=1/np.cosh(np.clip(b*(s-c),-300,300))
        f+=a*sech; fs+=-a*b*sech*th
    q=test(f,fs)
    worst=[min(w,v) for w,v in zip(worst,q)]
print("min over 4000 random f of the three quotients (each must be >=1):",worst)
for b in [1.05,1.2,1.5,2,3,5,10,50,200]:
    th=np.tanh(b*s); sech=1/np.cosh(np.clip(b*s,-300,300))
    print(b,test(sech,-b*sech*th))
