"""Coins with a NON-REAL critical point of w whose level lies EXACTLY on the circle (explicit construction, own derivation).
Critical point of w at d=(zx,z/x,zy,z/y), |z|=1: C u = d^{-1}u, C conj(v) = conj(d) conj(v), v1u1=v2u2=al, v3u3=v4u4=be, al+be/=0.
C unitary exists iff |d^{-1}u|=|u|, |d v|=|v| (the scalar products agree automatically). With P=(rho^2-1)(t1/rho^2-t2), Q=(s^2-1)(t3/s^2-t4), t=|u|^2:
  P+Q=0 and |al|^2 P/(t1t2)+|be|^2 Q/(t3t4)=0:   family I: P=Q=0;  family II: Q=-P/=0, |al|^2/(t1t2)=|be|^2/(t3t4)."""
from coinfix import *
from collections import Counter
def rc(rng): return rng.normal()+1j*rng.normal()
def completion(U1,V1,rng):
    """unitary C with C U1 = V1, U1,V1 4x2 with equal Gram matrices"""
    G=U1.conj().T@U1; L=np.linalg.cholesky(G); Li=np.linalg.inv(L).conj().T
    A=U1@Li; B=V1@Li
    def comp(A):
        q,_=np.linalg.qr(np.hstack([A,rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))]))
        q=q-A@(A.conj().T@q); q=q[:,2:]; q,_=np.linalg.qr(q-A@(A.conj().T@q)); return q
    A2=comp(A); B2=comp(B); 
    return B@A.conj().T+B2@haar(rng,2)@A2.conj().T
def wallcoin(rng,fam):
    while True:
        rho=np.exp(rng.normal()*0.7); s=np.exp(rng.normal()*0.7); x=rho*np.exp(2j*np.pi*rng.random()); y=s*np.exp(2j*np.pi*rng.random()); z=np.exp(2j*np.pi*rng.random())
        if rng.random()<0.15: y=y/abs(y); s=1.0
        elif rng.random()<0.15: x=x/abs(x); rho=1.0
        if rho==1.0 and s==1.0: continue
        t=np.exp(rng.normal(size=4)); al=rc(rng); be=rc(rng)
        if fam==1:
            if rho!=1: t[0]=rho**2*t[1]
            if s!=1: t[2]=s**2*t[3]
        else:
            if rho==1 or s==1: continue
            P=(rho**2-1)*(t[0]/rho**2-t[1])
            # Q=-P : solve for t3
            t3=(-P/(s**2-1)+t[3])*s**2
            if t3<=0: continue
            t[2]=t3; be=be/abs(be)*abs(al)*np.sqrt(t[2]*t[3]/(t[0]*t[1]))
        u=np.sqrt(t)*np.exp(2j*np.pi*rng.random(4)); v=np.array([al/u[0],al/u[1],be/u[2],be/u[3]])
        d=np.array([z*x,z/x,z*y,z/y])
        U1=np.array([u,v.conj()]).T; V1=np.array([u/d,d.conj()*v.conj()]).T
        if np.linalg.cond(U1)>1e4: continue
        if abs(U1.conj().T@U1-V1.conj().T@V1).max()>1e-9*abs(U1).max()**2: raise ValueError('gram')
        C=completion(U1,V1,rng)
        return C,(x,y,z)
def analyse(C,pt,eps=1e-3):
    x,y,z=pt; w=z*z
    dC=np.linalg.det(C); f=np.exp(-1j*np.angle(dC)/4); C1=C*f; z1=z/f; w1=z1*z1       # det C = 1
    K=Coin2(C1)
    if K.dup: return None
    # all critical levels on the circle within 1e-6 of w1
    near=[(X,Y,ww) for X,Y,ww,e in K.cp if abs(ww-w1)<1e-6]
    rcl=K.real_crit(); th1=np.angle(w1)%(2*np.pi)
    # distance to the closest real level
    dist=min([abs(np.exp(1j*t[0])-w1) for t in rcl])
    e=min(eps,dist/3)
    ty=[K.phase_type(w1*np.exp(1j*s*e))[0] for s in (-1,1)]
    return len(near),ty,len(rcl),dist,K,w1
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    for fam in (1,2):
        cnt=Counter(); bad=0; words=Counter(); skip=0; mind=9
        for t in range(N):
            C,pt=wallcoin(rng,fam); 
            assert abs(C.conj().T@C-np.eye(4)).max()<1e-9
            a=analyse(C,pt)
            if a is None: skip+=1; continue
            n,ty,r,dist,K,w1=a; cnt[(n,tuple(ty))]+=1; mind=min(mind,dist)
            if tuple(ty) not in (('N','N'),('G','G')): bad+=1; print('BAD',fam,t,n,ty,r,dist)
            ok,f,L=check(K)
            words[(r,ok)]+=1
            if not ok: print('WORD',fam,t,[(l,tt,round(b-a,6)) for l,tt,(a,b) in L])
        print('family',fam,'N',N,'(number of critical points at the level, types on both sides):',dict(cnt),'bad',bad,'skipped',skip,'words (r, ok):',dict(words),'min distance to a real level %.1e'%mind)
