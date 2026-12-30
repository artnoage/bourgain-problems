"""Critical points of w on X_C by Newton's method for the system q = q_X = q_Y = 0 in (X,Y,w), all 16 points at once.  Start values: the points of a nearby coin computed before, otherwise the levels computed with
50 digits (mplev.py).  Reason: the roots of the discriminant polynomial of degree 16 in double precision have errors up to 1e-2 when many levels are close together (then the paths of flow2c.py stop).
Import after flowlib: replaces flowlib.crit"""
import sys,os
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD)
import numpy as np, flowlib
from lib import *
from mplev import levels_mp
CACHE=[]; COUNT={'near':0,'poly':0,'mp':0,'fail':0}
def newton_all(A,V,it=12):
    """V: array n x 3 of start values (X,Y,w)"""
    V=np.array(V,complex); n=len(V); o=np.ones(n); z=0*o; two=2*o; s=np.ones((n,3))
    g=lambda a,b,c:np.einsum('ijk,ni,nj,nk->n',A,a,b,c)
    for _ in range(it):
        X,Y,w=V.T; px=np.stack([o,X,X*X],1); py=np.stack([o,Y,Y*Y],1); pw=np.stack([o,w,w*w],1); dx=np.stack([z,o,2*X],1); dy=np.stack([z,o,2*Y],1); dw=np.stack([z,o,2*w],1); e2=np.stack([z,z,two],1)
        F1,F2,F3=g(px,py,pw),g(dx,py,pw),g(px,dy,pw); xy=g(dx,dy,pw)
        J=np.stack([np.stack([F2,F3,g(px,py,dw)],1),np.stack([g(e2,py,pw),xy,g(dx,py,dw)],1),np.stack([xy,g(px,e2,pw),g(px,dy,dw)],1)],1)
        try: s=np.linalg.solve(J,-np.stack([F1,F2,F3],1)[:,:,None])[:,:,0]
        except np.linalg.LinAlgError: return None
        V=V+s
        if not np.isfinite(V).all(): return None
        if (np.abs(s).max(1)<1e-13*np.abs(V).max(1)).all(): break
    return V if (np.abs(s).max(1)<1e-9*np.abs(V).max(1)).all() else None
def good(P,V0=None):
    if P is None: return False
    d=np.abs(P[:,None]-P[None]).max(2)+9*np.eye(len(P))
    if d.min()<1e-8 or (np.abs(P[:,2])<1e-8).any(): return False
    m=1/np.conj(P[:,2]); 
    if np.abs(P[:,2][:,None]-m[None]).min(0).max()>1e-7*np.abs(m).max(): return False      # invariance under w -> 1/conj(w)
    return V0 is None or (np.abs(P-V0).max(1)<.45*(np.abs(V0[:,None]-V0[None]).max(2)+9*np.eye(len(P))).min(1)).all()
def points(C,A):
    P=None
    if CACHE:
        k=min(range(len(CACHE)),key=lambda i:np.abs(CACHE[i][0]-C).max())
        if np.abs(CACHE[k][0]-C).max()<.2:
            V0=CACHE[k][1]; P=newton_all(A,V0)
            if good(P,V0): COUNT['near']+=1
            else: P=None
    if P is None:
        r=levels(A); V0=np.array([[*node(A,w),w] for w in r]); P=newton_all(A,V0)
        if good(P,V0): COUNT['poly']+=1
        else:
            L=levels_mp(C); V0=[]
            for l in L: w=complex(l[0]); V0.append([*node(A,w),w])
            P=newton_all(A,np.array(V0))
            if good(P): COUNT['mp']+=1
            else: COUNT['fail']+=1; return None
    CACHE.append((C.copy(),P)); 
    if len(CACHE)>60: del CACHE[0]
    return P
def crit2(C,A=None,tol=1e-6):
    if A is None: A=coeffs(C)
    P=points(C,A)
    if P is None: return [],np.array([])
    real=[]; non=[]
    for X,Y,w in P:
        z=np.exp(.5j*np.angle(w)); x,y=X/z,Y/z
        if abs(np.log(abs(w)))<1e-9 and abs(np.log(abs(x)))<1e-6 and abs(np.log(abs(y)))<1e-6: k=np.array([np.angle(x),np.angle(y)]); real.append((np.angle(w)%(2*np.pi),htype(C,k,z),k))
        else: non.append(w)
    real.sort(key=lambda t:t[0]); return real,np.array(non)
flowlib.crit=crit2
if __name__=="__main__":
    import time; rng=np.random.default_rng(1); t1=t2=t3=0; m=0
    for _ in range(100):
        C=haar(rng); A=coeffs(C); t=time.time(); a=crit(C,A); t1+=time.time()-t; t=time.time(); b=crit2(C,A); t2+=time.time()-t; C=C@expi(randherm(rng),1e-3); t=time.time(); crit2(C); t3+=time.time()-t
        if len(a[0])==len(b[0]) and len(a[0]): m=max(m,max(abs(x[0]-y[0]) for x,y in zip(a[0],b[0])))
        else: print('different number of real points',len(a[0]),len(b[0]))
    print('time old %.4f new %.4f new, near an old coin %.4f'%(t1/100,t2/100,t3/100),'max difference of levels',m,COUNT)
