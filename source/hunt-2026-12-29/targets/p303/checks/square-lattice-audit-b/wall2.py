"""wall.py with a safe treatment of the double root of Disc at the level w1: the two known critical points p, p* are inserted, the other 14 are refined by Newton"""
from wall import *
import coinlib as cl, coinfix as cf, time
class WallCoin(cl.Coin):
    def __init__(self,C,pt):
        x,y,z=pt; f=np.exp(-1j*np.angle(np.linalg.det(C))/4)
        self.C=C*f; z=z/f; self.q=qcoef(self.C); self.m=minors(self.C); self.w1=z*z
        P=disc_poly(self.q)[4:21]; rts=np.roots(P[::-1]); o=np.argsort(abs(rts-self.w1)); self.split=abs(rts[o[:3]]-self.w1)
        D=quartic(self.q); out=[]
        for X,Y in ((z*x,z*y),(z/np.conj(x),z/np.conj(y))):
            X,Y,w,err=newton(self.q,X,Y,self.w1); out.append((X,Y,w,err))
        for w in rts[o[2:]]:
            co=D@(w**np.arange(D.shape[1])); r=np.roots(co[::-1]); best=None
            for i in range(len(r)):
                for j in range(i):
                    d=abs(r[i]-r[j])/(1+abs(r[i])+abs(r[j]))
                    if best is None or d<best[0]: best=(d,(r[i]+r[j])/2)
            X=best[1]; wq=w**np.arange(3); Xp=X**np.arange(3); abc=np.einsum('ijk,i,k->j',self.q,Xp,wq); Y=-abc[1]/(2*abc[2]); out.append(newton(self.q,X,Y,w))
        self.cp=out; self.dup=cf.dup(out)
def analyse2(C,pt,eps=1e-3):
    K=WallCoin(C,pt); w1=K.w1
    if K.dup or max(e for *_,e in K.cp)>1e-8: return None
    near=[1 for X,Y,ww,e in K.cp if abs(ww-w1)<1e-7]
    rcl=K.real_crit(); dist=min([abs(np.exp(1j*t[0])-w1) for t in rcl]); e=min(eps,dist/3)
    ty=[K.phase_type(w1*np.exp(1j*s*e))[0] for s in (-1,1)]
    return len(near),ty,len(rcl),dist,K,w1
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    for fam in (1,2):
        t0=time.time(); cnt=Counter(); bad=0; words=Counter(); skip=0; mind=9
        for t in range(N):
            C,pt=wallcoin(rng,fam)
            assert abs(C.conj().T@C-np.eye(4)).max()<1e-9
            a=analyse2(C,pt)
            if a is None: skip+=1; continue
            n,ty,r,dist,K,w1=a; cnt[(n,tuple(ty))]+=1; mind=min(mind,dist)
            if tuple(ty) not in (('N','N'),('G','G')): bad+=1; print('BAD',fam,t,n,ty,r,dist)
            ok,f,L=check(K); words[(r,ok)]+=1
            if not ok: print('WORD',fam,t,[(l,tt,round(b-a,6)) for l,tt,(a,b) in L])
        print('family',fam,'N',N,'(number of critical points at the level, types on both sides):',dict(cnt),'bad',bad,'skipped',skip,'words (r, ok):',dict(words),'min distance to a real level %.1e'%mind,'time %.1f'%(time.time()-t0),flush=True)
