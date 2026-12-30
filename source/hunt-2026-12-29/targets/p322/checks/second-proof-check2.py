"""Lemma H (Herglotz distortion) and Loewner lemma, numerically"""
import numpy as np
rng=np.random.default_rng(5)
# generic rational Herglotz functions F=a+bz+sum w_k/(E_k-z); theta=arccot F lifted
def lifted(E,a,b,w,p):
    F=a+b*E+(w/(p-E)).sum()
    th=np.arctan2(1.0,F)            # in (0,pi)
    return th-np.pi*(p<E).sum()     # decreasing in E
worst=0
for t in range(200000):
    m=int(rng.integers(1,6))
    p=rng.standard_cauchy(m)*rng.choice([1,3,30])
    w=np.exp(rng.normal(0,4,m)); a=rng.normal()*np.exp(rng.normal(0,2)); b=rng.choice([0,np.exp(rng.normal(-2,3))])
    R=rng.choice([2,3,5,10,40,200.])
    osc=lifted(-1.,a,b,w,p)-lifted(1.,a,b,w,p)
    tot=lifted(-R,a,b,w,p)-lifted(R,a,b,w,p)
    gap=np.pi-tot                    # length of the uncovered arc of theta(I') mod pi
    if gap>0:
        eps=gap/2
        worst=max(worst,osc*R*eps)
print("Lemma H: max of osc_I*R*eps =",worst,"(claimed <= 36)")
# Loewner: omega_z{|F|>=k}>=1/2 whenever |F(z)|>=k. compute exactly: set {|F|>=k} on R via roots
mn=9
for t in range(3000):
    m=int(rng.integers(1,6))
    p=np.sort(rng.normal(0,2,m)); w=np.exp(rng.normal(0,2,m)); a=rng.normal(); b=rng.choice([0,np.exp(rng.normal(-2,1))])
    z=rng.normal()*2+1j*np.exp(rng.normal(-1,1.5))
    F=lambda x:a+b*x+sum(w[i]/(p[i]-x) for i in range(m))
    k=abs(F(z))*rng.uniform(0.3,1.0)
    x=np.tan(np.linspace(-np.pi/2,np.pi/2,200003)[1:-1])*z.imag+z.real   # equal harmonic measure cells
    val=np.zeros_like(x)+a+b*x
    for i in range(m): val+=w[i]/(p[i]-x)
    mn=min(mn,(abs(val)>=k).mean())
print("Loewner: min harmonic measure",mn,"(claimed >= 0.5)")
