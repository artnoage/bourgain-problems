# Checks for the auditor's own second derivation (weighted integral over the whole line, integration by parts; triangular form of Lemma 8a; Jensen form of Prop. 10)
import numpy as np
rng=np.random.default_rng(17)
def Phi(v,n=40000):
    ph=(np.arange(n)+.5)*2*np.pi/n
    return np.mean(1/np.sqrt(1-v*np.sin(2*ph)+v*v*np.sin(ph)**2))
k1,k2=np.pi/4,3*np.pi/4
# A. weighted integrals
for lam in (1.0,2.0):
    vs=np.linspace(lam,lam/np.sin(k1),30); q0=max(Phi(v) for v in vs); q=(1+q0)/2
    for K in (20,40,80):
        m=3
        L=18.0   # w <= e^-18 outside
        a,b=k1-L,k2+L
        npts=int((b-a)*K**m/(2*np.pi)*40); tot=np.zeros(m+1); ch=4000000
        V=lam*rng.choice([-1,1],size=m)
        for s in range(0,npts,ch):
            k=a+(np.arange(s,min(s+ch,npts))+.5)*(b-a)/npts
            w=np.exp(-np.maximum(0,np.maximum(k1-k,k-k2))); sk=np.sin(np.clip(k,k1,k2))
            z=np.ones_like(k,dtype=complex); tot[0]+=w.sum(); prev=0
            for i in range(1,m+1):
                g=K**i-prev; prev=K**i
                xi=np.exp(1j*((g*k)%(2*np.pi)))*z; z=xi-V[i-1]/sk*xi.imag
                tot[i]+=(w/np.abs(z)).sum()
        tot*=(b-a)/npts
        print("lam=%.1f K=%d q0=%.4f q=%.4f  weighted integrals %s ratios %s"%(lam,K,q0,q,np.round(tot,4),np.round(tot[1:]/tot[:-1],4)))
# B. bounds for G, H used in the integration by parts
worst=[0,0,0]
for v in np.linspace(-4,4,41):
    kap=1+abs(v); th=(np.arange(20000)+.5)*2*np.pi/20000; d=2*np.pi/20000
    G=lambda vv:1/np.sqrt(1-vv*np.sin(2*th)+vv*vv*np.sin(th)**2)
    H=lambda vv:np.cumsum(G(vv)-G(vv).mean())*d
    e=1e-5; dH=(H(v+e)-H(v-e))/(2*e)
    worst=[max(worst[0],np.abs(H(v)).max()/(2*np.pi*kap)),max(worst[1],np.abs(dH).max()/(4*np.pi*kap**2)),max(worst[2],np.abs(G(v)-G(v).mean()).max()/kap)]
print("B: sup|H|/(2 pi kap), sup|d_v H|/(4 pi kap^2), sup|G-Phi|/kap (all must be <=1):",np.round(worst,4))
# C. triangular form of a product
bad=0
for t in range(20000):
    m=rng.integers(1,8); S=[]
    for i in range(m):
        a=rng.uniform(0,2*np.pi); v=rng.uniform(-3,3)
        S.append(np.array([[1,-v],[0,1.]])@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]))
    P=np.eye(2); w=rng.normal(size=2); w/=np.linalg.norm(w); r=[1.0]; x=w.copy(); kap=max(np.linalg.norm(s,2) for s in S)
    for s in S:
        P=s@P; x=s@x; r.append(np.linalg.norm(x))
    rhs=r[-1]+1/r[-1]+r[-1]*sum(kap/(r[i]*r[i-1]) for i in range(1,m+1))
    if np.linalg.norm(P,2)>rhs*(1+1e-9): bad+=1
print("C: violations of ||P|| <= r_m + 1/r_m + r_m sum kap/(r_i r_{i-1}):",bad)
