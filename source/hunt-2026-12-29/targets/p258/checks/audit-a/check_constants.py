# Are the constants of Prop. 9 B consistent (finite K0), example c0=C0=1, k in [pi/4,3pi/4]?
import numpy as np, math
def Phi(v,n=40000):
    ph=(np.arange(n)+.5)*2*np.pi/n
    return np.mean(1/np.sqrt(1-v*np.sin(2*ph)+v*v*np.sin(ph)**2))
k1,k2=np.pi/4,3*np.pi/4; best=None
for r in np.linspace(0.02,0.7,69):
    sg=min(np.sin(k1),np.sin(k2+r)); vs=1/sg; Ds=1/sg**2; kap=1+vs
    q0=max(Phi(v,4000) for v in np.linspace(1,vs,40)); q=(1+q0)/2
    def ok(K):
        if K<max(4,2*Ds,6*kap**2,8*np.pi/r): return False
        e1=math.exp(12*np.pi*kap**2/K)-1; e2=4*np.pi*Ds/K; e3=e2*(1+e1)+kap*e1
        return kap*e3<1 and (1+e1)*q0/(1-kap*e3)<=q
    lo,hi=4,10**9
    while hi-lo>1:
        mid=(lo+hi)//2
        if ok(mid): hi=mid
        else: lo=mid
    if best is None or hi<best[0]: best=(hi,r,q0,q)
K0,r,q0,q=best; c=math.log(1/q)/6; Lam=9*K0**3; B=6/c*math.log(Lam)+2
print("best r=%.2f: K0=%d q0=%.4f q=%.4f c=%.5f Lambda=%.2e B=%.0f 1/B=%.1e"%(r,K0,q0,q,c,Lam,B,1/B))
# recursion D_i <= 3 kap^2 g_i and measured D_i
rng=np.random.default_rng(0)
kap=1+1/np.sin(k1); Ds=1/np.sin(k1)**2
for K in (int(max(2*Ds,6*kap**2))+1,):
    ks=np.linspace(k1,k2,400001); z=np.ones_like(ks,dtype=complex); dz=np.zeros_like(z); prev=0
    for i in range(1,6):
        g=K**i-prev; prev=K**i; V=rng.choice([-1,1]); v=V/np.sin(ks); dv=-V*np.cos(ks)/np.sin(ks)**2
        e=np.exp(1j*((g*ks)%(2*np.pi))); xi=e*z; dxi=1j*g*xi+e*dz
        z=xi-v*xi.imag; dz=dxi-v*dxi.imag-dv*xi.imag
        print("K=%d i=%d sup|zeta_i'/zeta_i|/g_i = %.3f  (bound 3 kap^2 = %.1f)"%(K,i,np.max(np.abs(dz/z))/g,3*kap**2))
