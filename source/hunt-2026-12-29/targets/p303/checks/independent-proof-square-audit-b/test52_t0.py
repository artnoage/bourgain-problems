"""Test of (5.2),(5.3) at t=0: Puiseux coefficients of M(s;C_0), obtained by a fit from direct evaluation, against pi*A_{ml}*phi_{ml}(0)
with A_{ml} from the local normal form (localdata.py) and phi_{ml} from the Beta function formula (5.3)."""
import mpmath as mp
from drv import *
import localdata as ld
mp.mp.dps=80
def Ibeta(n,b): return ((-1)**n+mp.expj(-mp.pi*(n+1)/3))*mp.beta(mp.mpf(n+1)/3,-b-mp.mpf(n+1)/3)/3
def phi_k(m,l,k): b=mp.mpf(l)-mp.mpf(1)/2; return mp.binomial(b,k)*3**k*Ibeta(m+k,b-k)
if __name__=="__main__":
    exps=sorted(set(range(-1,60,2))|set(range(0,60,6)))[:38]
    rhos=[mp.mpf('0.10')+mp.mpf('0.26')*j/(len(exps)-1) for j in range(len(exps))]
    # Chebyshev-like nodes
    n=len(exps); rhos=[mp.mpf('0.23')+mp.mpf('0.15')*mp.cos(mp.pi*(2*j+1)/(2*n)) for j in range(n)]
    z=[r*mp.expj(mp.pi/12) for r in rhos]
    Ms_=Ms(ld.C0,[w**6 for w in z],prec=280)
    V=mp.matrix(n,n)
    for i in range(n):
        for j,e in enumerate(exps): V[i,j]=z[i]**e
    Vi=mp.inverse(V)
    co={}
    for j,e in enumerate(exps[:12]):
        M=mp.matrix(4,4)
        for i in range(n): M+=Vi[j,i]*Ms_[i]
        co[e]=M
    L=ld.L; u0,u1,u2,u3,w1,w2=[L[k] for k in ("u0","u1","u2","u3","w1","w2")]
    A00=u0*u0.H; A10=u0*u1.H+u1*u0.H; A20=u0*u2.H+u2*u0.H+u1*u1.H; A30=u0*u3.H+u3*u0.H+u1*u2.H+u2*u1.H; A01=w1*w1.H+u0*w2.H+w2*u0.H
    pred={-1:mp.pi*A00*phi_k(0,0,0),1:mp.pi*A10*phi_k(1,0,0),3:mp.pi*A20*phi_k(2,0,0),5:mp.pi*(A30*phi_k(3,0,0)+A01*phi_k(0,1,0))}
    for e in (-1,1,3,5):
        print("exponent",e," |fit|=",mp.nstr(mp.norm(co[e]),12)," |fit-(5.2)|=",mp.nstr(mp.norm(co[e]-pred[e]),5))
    K=co[0]
    print("K = coefficient of s^0; min eig of Re P_F K P_F on F:")
    n0=u0/mp.norm(u0); 
    # orthonormal basis of F
    Q,R=mp.qr(mp.matrix([[u0[r]]+[mp.mpf(1) if r==c else mp.mpf(0) for c in range(3)] for r in range(4)]))
    F=Q[:,1:4]; KF=F.H*K*F; print([mp.nstr(x,10) for x in mp.eigh((KF+KF.H)/2,eigvals_only=True)])
    import pickle
    pickle.dump([[mp.nstr(K[r,c].real,60),mp.nstr(K[r,c].imag,60)] for r in range(4) for c in range(4)],open("K_fit.pkl","wb"))
    print("phi_{20}(0) =",mp.nstr(phi_k(2,0,0),5))
    for r in range(4): print([mp.nstr(K[r,c],12) for c in range(4)])
