"""M(z)=int (1-zD(k)C)^{-1}dk for |z|<1 in high precision: residue in Y=e^{ik2}, adaptive Gauss-Legendre in k1. Midpoint arithmetic with Arb (no rigorous radii used)."""
from flint import acb, arb, acb_mat, acb_poly, ctx
import mpmath as mp
ctx.prec=220
def A(z): return z if isinstance(z,acb) else acb(z)
def fromC(C): return acb_mat([[C[i][j] for j in range(4)] for i in range(4)])
W3=[acb(0),acb(0),acb(0)]
NODES={}
def nodes(n):
    key=(n,ctx.prec)
    if key not in NODES: NODES[key]=[tuple(v.mid() for v in arb.legendre_p_root(n,k,weight=True)) for k in range(n)]
    return NODES[key]
def pieces(C,z,X):
    """det and adj(1-zDC) as Laurent polynomials in Y: returns (gamma,beta,alpha),(n_-1,n_0,n_1)"""
    om=[acb(0).exp_pi_i(),(acb(2)/3).exp_pi_i(),(acb(-2)/3).exp_pi_i()]
    ds=[];ad=[]
    for Y in om:
        D=[X,1/X,Y,1/Y]; B=acb_mat([[(1 if i==j else 0)-z*D[i]*C[i,j] for j in range(4)] for i in range(4)])
        d=B.det(); ds.append(d); ad.append(B.inv()*d)
    d=[];n=[]
    for j in (-1,0,1):
        w=[(acb(-2*j*l)/3).exp_pi_i()/3 for l in (0,1,-1)]
        d.append((ds[0]*w[0]+ds[1]*w[1]+ds[2]*w[2]).mid()); n.append(ad[0]*w[0]+ad[1]*w[1]+ad[2]*w[2])
    return d,n
def quartic(C,z):
    """X^2*disc_Y as polynomial in X (coefficients)"""
    pts=[(acb(2*l)/5).exp_pi_i() for l in range(5)]; v=[]
    for X in pts:
        (g,b,a),_=pieces(C,z,X); v.append((b*b-4*a*g)*X*X)
    return [sum((v[l]*(acb(-2*l*j)/5).exp_pi_i() for l in range(5)),acb(0)).mid()/5 for j in range(5)]
def roots(C,z):
    q=acb_poly(quartic(C,z)); p0=ctx.prec
    return [x.mid() for x in q.roots()]
def integrand(C,z,X):
    (g,b,a),(nm,n0,n1)=pieces(C,z,X); R=(b*b-4*a*g).sqrt()
    if float(abs(b+R).mid())<float(abs(b-R).mid()): R=-R
    s=b+R; return (n0-nm*(2*a/s)-n1*(2*g/s))*(1/R)
def M(C,z,n=56,ratio=1.0,info=False):
    rt=[complex(x) for x in roots(C,z)]; import cmath
    todo=[(0.0,2.0)]; pan=[]                     # in units of pi (dyadic end points are exact)
    while todo:
        a,b=todo.pop(); c=cmath.exp(1j*cmath.pi*(a+b)/2); d=min(abs(c-r) for r in rt)
        if (b-a)*3.1415926/2>ratio*d and b-a>1e-12: m=(a+b)/2; todo+=[(a,m),(m,b)]
        else: pan.append((a,b))
    S=acb_mat(4,4)
    for a,b in pan:
        for x,w in nodes(n):
            k=arb((a+b)/2)+arb((b-a)/2)*x; X=acb(k).exp_pi_i().mid(); S+=integrand(C,z,X)*acb(w*(b-a)/4)
    S=S.mid()
    return (S,len(pan)) if info else S
def tomp(M): return mp.matrix([[mp.mpc(mp.mpf(M[i,j].real.mid().str(70,radius=False)),mp.mpf(M[i,j].imag.mid().str(70,radius=False))) for j in range(4)] for i in range(4)])
def frommp(C): return acb_mat([[acb(arb(mp.nstr(C[i,j].real,75)),arb(mp.nstr(C[i,j].imag,75))).mid() for j in range(4)] for i in range(4)])
if __name__=="__main__":
    import numpy as np, time
    from nf import *
    mp.mp.dps=66
    T=Tmat(1,mp.mpf('0.8'),mp.mpf('0.9'),mp.mpf('0.64'),(0,0),(0,0),mp.mpf('-0.7')); C0=coin(mp.mpf('0.6'),T); C=frommp(C0)
    z=acb(0.8)*acb(0,0.7).exp(); t=time.time(); X,np_=M(C,z,info=True); print("panels",np_,"time",time.time()-t)
    Cn=np.array(C0.tolist(),complex); k=2*np.pi*np.arange(300)/300; K1,K2=np.meshgrid(k,k,indexing='ij'); d=np.stack([np.exp(1j*K1),np.exp(-1j*K1),np.exp(1j*K2),np.exp(-1j*K2)],-1)
    Mn=np.linalg.inv(np.eye(4)-complex(z)*d[...,:,None]*Cn).mean(axis=(0,1)); Xn=np.array([[complex(X[i,j]) for j in range(4)] for i in range(4)]); print("vs 2D trapezoid:",abs(Mn-Xn).max())
    Y=M(C,z,n=72,ratio=0.7); print("self-convergence",max(abs(complex(X[i,j]-Y[i,j])) for i in range(4) for j in range(4)))
    z=(acb(0,1)*acb(0.01,0.004)).exp(); t=time.time(); X,np_=M(C,z,info=True); print("near critical: panels",np_,time.time()-t); Y=M(C,z,n=72,ratio=0.7); print("self-convergence",max(abs(complex(X[i,j]-Y[i,j])) for i in range(4) for j in range(4)))
