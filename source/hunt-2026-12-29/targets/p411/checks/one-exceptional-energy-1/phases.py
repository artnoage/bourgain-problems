"""Numerical test of Lemma 4.4 (Auditor 1). Not a proof.
For an energy e in the one-particle spectrum find ALL real phases x in [0,1) for which e is an eigenvalue of
h_{[-N,N]}(x) (sign changes of the Sturm count on a fine grid + bisection), compute centre and velocity
a = sum w'(x+n om) psi(n)^2, and sort the phases into classes modulo Z om + Z."""
import numpy as np, sys
om=(np.sqrt(5)-1)/2
tp=2*np.pi
class Pot:
    def __init__(s,name,coef):   # coef: list of (k, c_k, s_k): sum c_k cos(2 pi k x)+s_k sin(2 pi k x)
        s.name=name; s.c=coef
    def v(s,x): return sum(c*np.cos(tp*k*x)+d*np.sin(tp*k*x) for k,c,d in s.c)
    def dv(s,x): return sum(tp*k*(-c*np.sin(tp*k*x)+d*np.cos(tp*k*x)) for k,c,d in s.c)
def count_below(P,x,e,N):
    """number of eigenvalues of h_{[-N,N]}(x) below e, vectorised in x"""
    x=np.asarray(x,float); cnt=np.zeros(x.shape,int); d=None
    for n in range(-N,N+1):
        t=P.v(x+n*om)-e
        d=t if d is None else t-1.0/np.where(d==0,1e-300,d)
        cnt+=(d<0)
    return cnt
def eigvec(P,x,e,N):
    """eigenvector of h_{[-N,N]}(x) for the eigenvalue nearest e"""
    n=np.arange(-N,N+1); H=np.diag(P.v(x+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
    w,V=np.linalg.eigh(H); k=np.argmin(abs(w-e)); psi=V[:,k]
    return w[k],psi,n
def crossings(P,e,N,grid=200001):
    xs=np.linspace(0,1,grid); c=count_below(P,xs,e,N)
    out=[]
    def rec(xa,ca,xb,cb,depth):
        if ca==cb: return
        if xb-xa<1e-13 or depth>60:
            out.append((0.5*(xa+xb),ca-cb)); return    # ca-cb=+1: an eigenvalue moves up through e
        xm=0.5*(xa+xb); cm=int(count_below(P,np.array([xm]),e,N)[0])
        rec(xa,ca,xm,cm,depth+1); rec(xm,cm,xb,cb,depth+1)
    for i in np.nonzero(np.diff(c))[0]: rec(xs[i],int(c[i]),xs[i+1],int(c[i+1]),0)
    return out
def frac(t): return t-np.round(t)
def classes(P,e,N,margin,tol=1e-7):
    """classes of phases modulo Z om + Z among the crossings whose eigenvector has its centre at distance > margin from the ends"""
    reps=[]; ncross=0
    for x,s in crossings(P,e,N):
        ncross+=1
        ee,psi,n=eigvec(P,x,e,N); m=n[np.argmax(abs(psi))]
        if abs(m)>N-margin: continue
        a=float(np.sum(P.dv(x+n*om)*psi**2)); z=(x+m*om)%1
        for r in reps:
            js=np.arange(-12,13); dist=np.abs(frac(z-r['z']-js*om)); j=np.argmin(dist)
            if dist[j]<tol:
                r['mult']+=1; r['dev']=max(r['dev'],dist[j]); r['da']=max(r['da'],abs(a-r['a'])); r['signs'].add(s); break
        else:
            reps.append(dict(z=z,a=a,mult=1,dev=0.0,da=0.0,signs={s}))
    return reps,ncross
