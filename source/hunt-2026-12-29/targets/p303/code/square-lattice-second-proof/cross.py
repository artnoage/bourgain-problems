"""Do complex conjugate pairs of critical levels cross |w|=1 inside a component of G (N- or G-phase)?
random geodesics C exp(i t H); track inner critical values."""
from coinfix import *
import sys
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
def herm(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2
    H-=np.trace(H).real/4*np.eye(4); return H/np.linalg.norm(H)
def expi(H,t):
    e,V=np.linalg.eigh(H); return (V*np.exp(1j*t*e))@V.conj().T
def inner(K):
    return sorted([(abs(w),X,Y,w) for X,Y,w in K.complex_crit() if abs(w)<=1],key=lambda t:-t[0])
found=0
for t in range(N):
    C=haar(rng); K=Coin2(C)
    if len(K.real_crit())==16: continue
    H=herm(rng); s=0; ds=0.002; ok0,f0,L0=check(K); prev=K
    n0=len(L0)
    for step in range(400):
        s+=ds
        K1=Coin2(C@expi(H,s))
        rc=K1.real_crit()
        if len(rc)!=n0 or K1.dup: break
        # order of letters unchanged?
        ok,f,L=check(K1)
        if not ok or f!=f0: break
        # branches: match critical values prev->K1
        A=[(X,Y,w) for X,Y,w in prev.complex_crit()]; B=[(X,Y,w) for X,Y,w in K1.complex_crit()]
        hit=False
        for X,Y,w in A:
            if abs(w)>1: continue
            j=min(range(len(B)),key=lambda j:abs(B[j][0]-X)+abs(B[j][1]-Y)+abs(B[j][2]-w))
            if abs(B[j][2])>1 and abs(B[j][2]-w)<0.05:
                th=np.angle(w)%(2*np.pi)
                ty=[tt for l,tt,(a,b) in L if a<th<b or a<th+2*np.pi<b]
                z=np.exp(1j*np.angle(w)/2)
                mina=min(abs((x[0]-y[0]+np.pi)%(2*np.pi)-np.pi) for i,x in enumerate(rc) for y in rc[:i])
                print('CROSS coin',t,'word',f0,'s=%.3f'%s,'|w| %.5f -> %.5f'%(abs(w),abs(B[j][2])),'arg %.4f'%th,'phase',ty,'|x|,|y| at the critical point: %.4f %.4f'%(abs(X/z),abs(Y/z)),'min real level gap %.4f'%mina)
                hit=True; found+=1
        prev=K1
        if hit: break
print('found',found)
