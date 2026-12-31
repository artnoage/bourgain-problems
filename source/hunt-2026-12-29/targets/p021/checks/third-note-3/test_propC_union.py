# Proposition C, union of a uniform Frostman sequence and a Stolz sequence at the same boundary point.
# Upper half-plane model, boundary point 0.  Zeros: Stolz part  a_j = 2^-j * s   (s in a cone), Frostman part b_j = +-2^-j + i 4^-j.
# R h = theta*omega*P_-(h/(theta*omega)).   |omega(x)| * Sum_mu 1/(|vt'(mu)| |x-mu|) is an upper bound for the norm of h -> omega P_-(h/vt)(x).
import numpy as np
def run(n, eps, stolz=True, frost=True, both=True, extra=None):
    L2=[]; L1=[]
    if stolz:
        for j in range(n):
            L2.append(2.0**-j*(0.4+1j)); L2.append(2.0**-j*(-0.7+1j)*0.8)
    if frost:
        for j in range(n):
            L1.append(2.0**-j*1.3+1j*4.0**-j)
            if both: L1.append(-2.0**-j*1.1+1j*4.0**-j*0.5)
    L1=np.array(L1,dtype=complex); L2=np.array(L2,dtype=complex)
    lam=np.concatenate([L1,L2]);
    mu=np.concatenate([L1,(1-eps)*L2])      # zeros of vartheta = theta*omega
    pole=np.conj(lam)                       # poles of vartheta
    # log|vt'(mu_k)| = sum_{i!=k} log|mu_k-mu_i| - sum_i log|mu_k-pole_i|
    d=np.log(np.abs(mu[:,None]-mu[None,:])+np.eye(len(mu)))
    logder=d.sum(1)-np.log(np.abs(mu[:,None]-pole[None,:])).sum(1)
    xs=np.concatenate([[0.0],np.geomspace(2.0**-(n+6),50,6000),-np.geomspace(2.0**-(n+6),50,6000)])
    # refine near the Frostman points
    for b in L1:
        xs=np.concatenate([xs,b.real+b.imag*np.linspace(-6,6,41)])
    best=0; bx=0
    for chunk in np.array_split(xs,max(1,len(xs)//2000)):
        lo=(np.log(np.abs(chunk[:,None]-(1-eps)*L2[None,:]))-np.log(np.abs(chunk[:,None]-L2[None,:]))).sum(1) if len(L2) else 0*chunk
        s=(np.exp(-logder)[None,:]/np.abs(chunk[:,None]-mu[None,:])).sum(1)
        v=np.exp(lo)*s
        i=v.argmax()
        if v[i]>best: best=v[i]; bx=chunk[i]
    # Frostman sum for Lambda_1 and M-type sum
    fr=0
    if len(L1):
        fr=max((L1.imag[None,:]/np.abs(xs[:,None]-L1[None,:])).sum(1))
    return best,bx,fr
for eps in (0.0,0.05,0.1,0.2):
    print('eps',eps)
    for n in (5,10,20,40,80):
        b=run(n,eps); f=run(n,eps,stolz=False); s=run(n,eps,frost=False)
        print('  n=%3d  union: %.4g (x=%.2g)   only Frostman: %.4g (Frostman sum %.3g)  only Stolz: %.4g'%(n,b[0],b[1],f[0],f[2],s[0]))
