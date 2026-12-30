"""own library for the audit (part C). q(X,Y;w) = XY p_C with d=(X,w/X,Y,w/Y), degree (2,2,2)."""
import numpy as np
from itertools import combinations
SUB=[S for m in range(5) for S in combinations(range(4),m)]
# exponents of X,Y,w for d_i
EX=np.array([[1,0,0],[-1,0,1],[0,1,0],[0,-1,1]])
def haar(rng,n=4):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(A); d=np.diag(R); return Q*(d/abs(d))
def expi(A,h):
    e,U=np.linalg.eigh(A); return (U*np.exp(1j*h*e))@U.conj().T
def randherm(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); A=A+A.conj().T; return A/np.linalg.norm(A)
def coeffs(C):
    A=np.zeros((3,3,3),complex)
    for S in SUB:
        m=len(S); d=np.linalg.det(C[np.ix_(S,S)]) if m else 1.0
        e=np.array([1,1,0])+sum((EX[i] for i in S),np.zeros(3,int)); A[e[0],e[1],e[2]]+=(-1)**m*d
    return A
def quarticX(A,w):
    """disc_Y q as polynomial in X (coefficients X^0..X^4)"""
    P=A@np.array([1,w,w*w]); a,b,c=P[:,2],P[:,1],P[:,0]
    return np.convolve(b,b)-4*np.convolve(a,c)
def quarticY(A,w):
    P=(A@np.array([1,w,w*w])).T; a,b,c=P[:,2],P[:,1],P[:,0]
    return np.convolve(b,b)-4*np.convolve(a,c)
def g23(Q):
    e,d,c,b,a=Q  # a x^4+b x^3+c x^2+d x+e
    g2=12*a*e-3*b*d+c*c; g3=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3
    return g2/12.0*1.0, g3/432.0*(-1.0)   # y^2=quartic ~ Y^2=4X^3-g2X-g3 with g2=I/12, g3=-J/432..., J=72ace+...
def disc(Q):
    e,d,c,b,a=Q
    I=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3
    return (4*I**3-J**2)/27.0
NW=32; WW=np.exp(2j*np.pi*np.arange(NW)/NW)
def discpoly(A):
    v=np.array([disc(quarticX(A,w)) for w in WW]); co=np.fft.fft(v)/NW; return co   # coefficients of w^0..w^24
def levels(A):
    co=discpoly(A); r=np.roots(co[4:21][::-1]); return r
def polish(A,w,it=3):
    # Newton on the polynomial Disc via coefficient evaluation
    return w
def node(A,w):
    Q=quarticX(A,w); rt=np.roots(Q[::-1]); i,j=min(((i,j) for i in range(4) for j in range(i)),key=lambda t:abs(rt[t[0]]-rt[t[1]])); X=(rt[i]+rt[j])/2
    P=A@np.array([1,w,w*w]); al=P[:,2]@X**np.arange(3); be=P[:,1]@X**np.arange(3); Y=-be/(2*al)
    return X,Y
V1=np.array([1,-1,0,0.]); V2=np.array([0,0,1,-1.])
def realF(C,th,k1,k2):
    z=np.exp(1j*th/2); 
    D=np.stack([np.exp(1j*k1),np.exp(-1j*k1),np.exp(1j*k2),np.exp(-1j*k2)],-1)*z
    p=np.linalg.det(np.eye(4)-D[...,:,None]*C); return (p/(z*z*np.sqrt(np.linalg.det(C)+0j)))
def isN(A,th):
    """phase at w=e^{i th} has non-contractible ovals?"""
    w=np.exp(1j*th); z=np.exp(1j*th/2)
    for tr in (0,1):
        Q=quarticX(A,w) if tr==0 else quarticY(A,w); r=np.roots(Q[::-1])
        if np.any(abs(abs(r)-1)<1e-6): continue
        # real solutions for Y at x=1 ?
        P=A@np.array([1,w,w*w]); 
        if tr==1: P=P.T
        X=z; al=P[:,2]@X**np.arange(3); be=P[:,1]@X**np.arange(3); ga=P[:,0]@X**np.arange(3); y=np.roots([al,be,ga])
        if np.all(abs(abs(y)-1)<1e-6): return True
    return False
def crit(C,A=None,tol=1e-6):
    """returns list of real critical levels (theta,type,k) sorted, and nonreal levels"""
    if A is None: A=coeffs(C)
    r=levels(A); real=[];non=[]
    for i,w in enumerate(r):
        isreal=False
        if abs(np.log(abs(w)))<1e-3:
            m=1/np.conj(w); o=np.delete(r,i); isreal=abs(np.log(abs(w)))<1e-9 or np.abs(o-m).min()>.3*abs(w-m)
        if isreal:
            X,Y=node(A,w); z=np.exp(.5j*np.angle(w)); x,y=X/z,Y/z
            if abs(abs(x)-1)<1e-2 and abs(abs(y)-1)<1e-2:
                k=np.array([np.angle(x),np.angle(y)]); real.append((np.angle(w)%(2*np.pi),htype(C,k,z),k)); continue
        non.append(w)
    real.sort(key=lambda t:t[0]); return real,np.array(non)
def htype(C,k,z):
    U=np.exp(1j*np.array([k[0],-k[0],k[1],-k[1]]))[:,None]*C; lam,W=np.linalg.eig(U); m=abs(lam*z-1).argmin(); p=W[:,m]; H=np.zeros((2,2)); V=[V1,V2]
    for b in range(4):
        if b!=m:
            c=1j*lam[m]/(lam[m]-lam[b]); g=[np.vdot(W[:,b],V[e]*p) for e in range(2)]
            H+=2*np.real(c*np.array([[np.conj(g[f])*g[e] for f in range(2)] for e in range(2)]))
    h=np.linalg.eigvalsh((H+H.T)/2); return 'e' if h[0]*h[1]>0 else 's'
