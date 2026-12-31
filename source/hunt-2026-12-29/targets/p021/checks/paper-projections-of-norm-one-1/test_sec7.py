# Section 7.1 (1),(2): sum |F_j| + |psi_1...psi_n| <= 1 in the half-plane; F_j(2^i)=delta_ij for j<=i; limits at 2^i.
import numpy as np
rng=np.random.default_rng(2)
def F(w,n):
    out=[];pr=np.ones_like(w)
    for j in range(1,n+1):
        t=np.exp(1j*np.pi*w/2.0**j)
        out.append(pr*((1-t)/2)**2); pr=pr*((1+t)/2)**2
    return np.array(out),pr
n=30
x=np.concatenate([rng.uniform(-2**12,2**12,200000),2.0**rng.uniform(-3,12,200000)]); y=np.concatenate([np.zeros(200000),10**rng.uniform(-6,3,200000)])
f,p=F(x+1j*y,n)
print("sup(sum|F_j|+|prod psi|) =",float(np.max(np.sum(abs(f),0)+abs(p))))
a=rng.choice([-1,1],n)*rng.uniform(0,1,n)+1j*rng.uniform(-.0,.0,n)
for i in (1,3,6,10):
    w=np.array([2.0**i+1j*10.0**-e for e in (1,2,3,4)])
    f,p=F(w,n); print(i,"a_i=",round(a[i-1].real,4),"values near 2^i:",np.round((a[:,None]*f).sum(0),4))
z=np.sqrt(rng.uniform(0,1,100000))*np.exp(2j*np.pi*rng.uniform(0,1,100000))
print("sup |1+z|^2+|1-z|^2 =",float(np.max(abs(1+z)**2+abs(1-z)**2)))
