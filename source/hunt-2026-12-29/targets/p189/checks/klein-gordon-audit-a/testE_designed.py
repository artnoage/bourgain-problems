# Test E: attempt to break Proposition 1 in case (II) by a resonance of the infinite-volume bound states:
# V in {a,a+1}, a=(5 sqrt5-4)/3: single b in a sea of a: E1=a+sqrt5; single a in a sea of b: E2=a+1-sqrt5; 4 E2 = E1, i.e. 2 omega_2 - omega_1 = 0 (sum k = 1).
import numpy as np, scipy.linalg as sl, math
rng=np.random.default_rng(99)
a0=(5*math.sqrt(5)-4)/3
print("a=%.6f  E1=%.6f 4*E2=%.6f"%(a0,a0+math.sqrt(5),4*(a0+1-math.sqrt(5))))
# deterministic: b in the middle of ell a's on each side, and a in the middle of ell b's on each side
for ell in (4,8,12,16,20):
    def ev(center,sea,ell):
        n=2*ell+1; d=np.full(n,sea); d[ell]=center; return sl.eigh_tridiagonal(d,np.ones(n-1),eigvals_only=True)
    w1=math.sqrt(ev(a0+1,a0,ell)[-1]); w2=math.sqrt(ev(a0,a0+1,ell)[0])
    print("  ell=%2d  |2w2-w1|=%.3e   e^{-2*0.4812*ell}=%.3e"%(ell,abs(2*w2-w1),math.exp(-2*math.acosh(math.sqrt(5)/2)*ell)))
def mn(a,N,rep):
    r=[]; near=[]
    for _ in range(rep):
        V=rng.choice([a,a+1.0],N); w=np.sqrt(sl.eigh_tridiagonal(V,np.ones(N-1),eigvals_only=True))
        i=np.clip(np.searchsorted(w,2*w),1,N-1); d=np.minimum(abs(w[i]-2*w),abs(w[i-1]-2*w)); r.append(d.min())
        near.append((abs(2*w[np.abs(2*w-math.sqrt(a+math.sqrt(5))).argmin()]-math.sqrt(a+math.sqrt(5)))))
    r=np.array(r); return np.median(r),r.min()
for a,name in ((a0,'resonant'),(a0+0.137,'not resonant')):
    for N,rep in ((101,200),(401,200),(1601,100),(6401,12)):
        md,mi=mn(a,N,rep); print("%-13s N=%5d median min|2w_i-w_l| = %.2e (N^1.5*median=%.3g, N^2*median=%.3g) smallest %.2e"%(name,N,md,md*N**1.5,md*N**2,mi))
