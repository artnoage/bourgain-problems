# gamma_W for some laws (evidence only).  Theorem 2 at the distance exactly 4; laws with gaps for Theorem 1.
import numpy as np, sys
def gammaW(sample,E,W,n,seed):
    rng=np.random.default_rng(seed)
    J=np.zeros((W,W))
    for i in range(W): J[i,(i+1)%W]=J[(i+1)%W,i]=1
    Q=np.linalg.qr(rng.normal(size=(2*W,W)))[0]; s=np.zeros(W); burn=200
    for k in range(n+burn):
        v=sample(rng,W)
        top=(E-v)[:,None]*Q[:W]-J@Q[:W]-Q[W:]
        Q,R=np.linalg.qr(np.vstack([top,Q[:W]]))
        if k>=burn: s+=np.log(np.abs(np.diag(R)))
    return s[-1]/n
unif=lambda rng,W: rng.uniform(-1,1,W)
E=5.0; zeta=2*np.log(6/4)
print('Theorem 2, uniform law on [-1,1], E=5, distance 4: log(1/zeta)=%.4f'%np.log(1/zeta))
for W in (3,4,6,8,12): print('  W=%d gamma_W=%.4f'%(W,gammaW(unif,E,W,20000,1)))
def cantor(level,ratio):
    iv=[(-1.0,1.0)]
    for j in range(level):
        g=ratio/2**j; new=[]
        for a,b in iv:
            m=(a+b)/2; h=(b-a)*g/2; new+=[(a,m-h),(m+h,b)]
        iv=new
    a=np.array(iv); ln=a[:,1]-a[:,0]
    return a[:,0],ln,ln.sum()
A,LN,tot=cantor(10,.4)
def fat(rng,W):
    i=rng.choice(len(A),W,p=LN/tot); return 3*(A[i]+LN[i]*rng.random(W))
print('fat Cantor type set, relative measure %.3f, scaled to [-3,3]'%(tot/2))
for E in (0.0,1.3):
    for W in (3,5,8,12,16):
        g=gammaW(fat,E,W,20000,2); print('  E=%.1f W=%d gamma_W=%.4f  W*gamma_W=%.3f'%(E,W,g,W*g))
