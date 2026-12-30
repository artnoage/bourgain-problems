"""stage 2 and 3 of the direct test (see jump_real.py)"""
import sys, pickle
from multiprocessing import Pool
from flint import acb, arb, acb_mat, acb_poly, ctx
import jumpA; from jumpA import *
from cusp import Cusp, coeff
from model43b import gl
ctx.prec=330; mp.mp.dps=95
r=mp.mpf('1.5e-4'); LAM=mp.mpf(2); sc=2/mp.mpf(3)**mp.mpf('1.5')
def load():
    V=pickle.load(open("jump1_%d.pkl"%SEED+"","rb")); hs=[mp.mpf(v["h"]) for v in V]; n=len(hs)
    w=[1/mp.fprod(hs[i]-hs[j] for j in range(n) if j!=i) for i in range(n)]      # barycentric weights
    Fl=lambda M: frommp(U(M))
    return hs,w,[mp.mpf(v["d"]) for v in V],[[Fl(x) for x in v["a"]] for v in V],[[Fl(x) for x in v["b0"]] for v in V],[[Fl(x) for x in v["b1"]] for v in V],[U(v["Y"]) for v in V]
DATA=None
def interp(h):
    hs,w,d,A,B0,B1,Y=DATA; t=[wi/(h-hi) for wi,hi in zip(w,hs)]; S=mp.fsum(t); t=[x/S for x in t]; tf=[ac(x) for x in t]
    dl=mp.fsum(x*y for x,y in zip(t,d)); f=lambda A:[sum((A[i][l]*tf[i] for i in range(1,len(hs))),A[0][l]*tf[0]) for l in range(len(A[0]))]
    return dl,f(A),f(B0),f(B1)
def inner(sign):
    """(s,weight,J_0(s,sign),J_1(s,sign)), s in (0,LAM)"""
    C=Cusp(); out=[]
    if sign>0:
        h=mp.mpf(1)/110
        for LL,sg in ((sc,-1),(LAM-sc,1)):
            for k in range(-640,641):
                t=k*h; e=mp.pi*mp.sinh(t); q=1/(1+mp.exp(e)); q1=1/(1+mp.exp(-e)); wt=LL*h*mp.pi*mp.cosh(t)*q*q1
                if wt<mp.mpf(10)**(-85): continue
                s=(sc-LL*q if q<0.5 else LL*q1) if sg<0 else sc+LL*q
                u=(sc/s)**2; d=sg*LL*q*(s+sc)/s**2; x=s**(-mp.mpf(2)/3); out.append((s,wt,s**(-mp.mpf(1)/6)*C.j0(x,u,d),s**(mp.mpf(1)/6)*C.j1(x,u,d)))
    else:
        xs,ws=gl(64); P=8
        for p in range(P):
            for x0,w0 in zip(xs,ws):
                s=LAM*(p+(x0+1)/2)/P; u=-(sc/s)**2; x=-s**(-mp.mpf(2)/3); out.append((s,w0*LAM/P/2,s**(-mp.mpf(1)/6)*C.j0(x,u,1-u),s**(mp.mpf(1)/6)*C.j1(x,u,1-u)))
    return [(ac(a),ac(b),ac(c),ac(d)) for a,b,c,d in out]
def horner(c,x):
    X=c[-1]
    for q in c[-2::-1]: X=X*x+q
    return X
I1=acb(0,1)
def contrib(Ap,sig,J0,J1):
    """N^*N at sigma and at -sigma (sigma>0)"""
    a,b0,b1=Ap; tot=None
    for sg in (1,-1):
        j0,j1=(J0,J1) if sg>0 else (-I1*J0.conjugate(),I1*J1.conjugate()); x=sig*sg
        N=(horner(a,x)+horner(b0,x)*j0+horner(b1,x)*j1).inv(); f=N.conjugate().transpose()*N; tot=f if tot is None else tot+f
    return tot
PC=None
def Rloc(args):
    e,sign=args; h=sign*e**4; dl,a,b0,b1=interp(h); assert (dl>0)==(sign>0); ad=abs(dl); q=ad**mp.mpf('0.25'); S=acb_mat(4,4); Ap=(a,b0,b1)
    f0,f1,f6=ac(1/q),ac(q),ac(q**6)
    for s,w,j0,j1 in IN[sign]: S=(S+contrib(Ap,s*f6,j0*f0,j1*f1)*(w*f6)).mid()
    lo=mp.log(LAM**(mp.mpf(1)/6)*q); hi=mp.log(r**(mp.mpf(1)/6)); n=int(mp.ceil((hi-lo)/mp.mpf('0.35')))
    for m in range(n):
        A,B=lo+(hi-lo)*m/n,lo+(hi-lo)*(m+1)/n
        for xg,wg in zip(*GG):
            vs=mp.exp((A+B)/2+(B-A)/2*xg); x=ac(dl/vs**4); v=ac(vs); S=(S+contrib(Ap,ac(vs**6),PC[0](x)/v,PC[1](x)*v)*ac(wg*(B-A)/2*6*vs**6)).mid()
    return L(mat(S))
def Ltaylor():
    """Y(h)/h^3 as polynomial in h (interpolation)"""
    hs,w,d,A,B0,B1,Y=DATA; n=len(hs); s=HM; V=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): V[i,j]=(hs[i]/s)**j
    out=[mp.zeros(4,4) for _ in range(n)]; Vi=V**-1
    for j in range(n):
        for i in range(n): out[j]+=Vi[j,i]*Y[i]/s**j
    return out
if __name__=="__main__":
    DATA=load(); K=int(sys.argv[1]); PC=[acb_poly([ac(coeff(j,k)) for k in range(240)]) for j in (0,1)]; GG=gl(72)
    YT=Ltaylor(); print("Taylor coefficients of Y(h): sizes",[mp.nstr(nrm(x),4) for x in YT[:7]],flush=True)
    IN={1:inner(1),-1:inner(-1)}; print("inner nodes",len(IN[1]),len(IN[-1]),flush=True)
    emax=mp.mpf('1.95e-6')**mp.mpf('0.25'); emin=emax/8; E=[(emin+emax)/2+(emax-emin)/2*mp.cos(mp.pi*(2*i+1)/(2*K)) for i in range(K)]
    with Pool(8) as P: R=P.map(Rloc,[(e,sg) for sg in (1,-1) for e in E],chunksize=1)
    pickle.dump((K,[mp.nstr(e,90) for e in E],R),open("jump2_%d.pkl"%SEED+"","wb"))
    R={1:[U(x) for x in R[:K]],-1:[U(x) for x in R[K:]]}
    for KL in (6,8):
        KA=K-KL-2; B=mp.matrix(K,K)
        for i,e in enumerate(E):
            for n in range(KA+1): B[i,n]=(e/emax)**n
            for k in range(KL+1): B[i,KA+1+k]=(e/emax)**(4*k)*mp.log(e)
        Bi=B**-1
        for sg in (1,-1):
            for k in range(0,6):
                X=mp.zeros(4,4)
                for i in range(K): X+=Bi[KA+1+k,i]*R[sg][i]
                X=X/emax**(4*k); Z=-6*YT[k]*sg**k
                print("KL",KL,"side",sg,"k",k,"|fit|",mp.nstr(nrm(X),8),"|pred|",mp.nstr(nrm(Z),8),"|fit-pred|/|pred|",mp.nstr(nrm(X-Z)/nrm(Z),4) if k>=3 else "","  in units of the size at emax:",mp.nstr(nrm(X)*emax**(4*k),3),flush=True)
