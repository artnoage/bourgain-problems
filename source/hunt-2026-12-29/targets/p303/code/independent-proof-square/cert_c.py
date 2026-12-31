"""Certificate for the coincidence coins: exact Gaussian rational data, M_0 as a finite sum of logarithms, conditions in ball arithmetic.
a=b=1.  K'=[[p,x+iy],[x-iy,q]], |pq-x^2| a rational square.
Family A: eta=sqrt2*(e1,e2).  Family B: K'=lam z z^*, k-r0=sqrt2*m*z, K33=h.  Second point: cot(k1/2)=X0, cot(k2/2)=v0."""
from fractions import Fraction as Fr
from flint import arb, acb, acb_mat, ctx
import sys
ctx.prec=200
class G:                                   # Gaussian rationals
    __slots__=('r','i')
    def __init__(s,r=0,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(s,o): o=g_(o); return G(s.r+o.r,s.i+o.i)
    __radd__=__add__
    def __neg__(s): return G(-s.r,-s.i)
    def __sub__(s,o): o=g_(o); return G(s.r-o.r,s.i-o.i)
    def __rsub__(s,o): return g_(o)-s
    def __mul__(s,o): o=g_(o); return G(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def inv(s): n=s.r*s.r+s.i*s.i; return G(s.r/n,-s.i/n)
    def __truediv__(s,o): return s*g_(o).inv()
    def __rtruediv__(s,o): return g_(o)*s.inv()
    def c(s): return G(s.r,-s.i)
    def zero(s): return s.r==0 and s.i==0
    def ball(s): return acb(arb(s.r.numerator)/s.r.denominator,arb(s.i.numerator)/s.i.denominator)
    def __repr__(s): return '(%s,%s)'%(s.r,s.i)
def g_(o): return o if isinstance(o,G) else G(o)
I=G(0,1)
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),G()) for j in range(len(B[0]))] for i in range(len(A))]
def ct(A): return [[A[i][j].c() for i in range(len(A))] for j in range(len(A[0]))]
def solve(A,B):                            # Gauss elimination, A invertible
    n=len(A); M=[list(map(g_,A[i]))+list(map(g_,B[i])) for i in range(n)]
    for c in range(n):
        p=next(r for r in range(c,n) if not M[r][c].zero()); M[c],M[p]=M[p],M[c]; iv=M[c][c].inv(); M[c]=[e*iv for e in M[c]]
        for r in range(n):
            if r!=c and not M[r][c].zero(): f=M[r][c]; M[r]=[e-f*h for e,h in zip(M[r],M[c])]
    return [row[n:] for row in M]
def rsqrt(f):
    from math import isqrt
    a,b=isqrt(f.numerator),isqrt(f.denominator); assert a*a==f.numerator and b*b==f.denominator; return Fr(a,b)
g3=[[G(1),G(0),G(1)],[G(-1),G(0),G(1)],[G(0),G(1),G(-1)],[G(0),G(-1),G(-1)]]     # columns g1,g2,g3 (norm^2 2,2,4)
Z=[[1,-1,0,0],[0,0,1,-1]]
u1=[G(Fr(1,2))]*4
def adj3(K):
    def m(i,j):
        r=[a for a in range(3) if a!=j]; c=[a for a in range(3) if a!=i]
        return (K[r[0]][c[0]]*K[r[1]][c[1]]-K[r[0]][c[1]]*K[r[1]][c[0]])*(-1)**(i+j)
    return [[m(i,j) for j in range(3)] for i in range(3)]
def det3(K): A=adj3(K); return sum((K[0][j]*A[j][0] for j in range(3)),G())
class Coin:
    def __init__(s,p,q,c12,G1,G2,h,X0,v0):
        """calK(X,v)=[[2p,2c12,G1-2(X-X0)],[.,2q,G2+2(v-v0)],[.,.,4h]] = <g_a,(K-K_T)g_b>"""
        s.p,s.q,s.c12,s.G1,s.G2,s.h,s.X0,s.v0=g_(p),g_(q),g_(c12),g_(G1),g_(G2),g_(h),Fr(X0),Fr(v0)
        x=s.c12.r; dq=s.p.r*s.q.r-x*x; s.dq=dq
        rt=rsqrt(abs(dq)); w=G(rt) if dq<0 else G(0,rt)
        s.tau=[(x+w)/s.q,(x-w)/s.q]                          # X-X0=-tau t, t=v-v0
        # the coin
        K0=s.calK(G(0),G(0)); W=[[G(1),0,0],[0,G(1),0],[0,0,G(1)]]
        n2=[2,2,4]                                           # K = sum f_a K_ab f_b^*, f_a=g_a/n_a
        KK=mm(mm(g3,[[K0[a][b]/(n2[a]*n2[b]) for b in range(3)] for a in range(3)]),ct(g3))
        A=[[KK[i][j]+(I if i==j else 0) for j in range(4)] for i in range(4)]; B=[[KK[i][j]-(I if i==j else 0) for j in range(4)] for i in range(4)]
        Y=solve([[A[j][i] for j in range(4)] for i in range(4)],[[B[j][i] for j in range(4)] for i in range(4)])
        s.C=[[Y[j][i]+Fr(1,2) for j in range(4)] for i in range(4)]
        CC=mm(s.C,ct(s.C)); assert all((CC[i][j]-(1 if i==j else 0)).zero() for i in range(4) for j in range(4))
        # check: det calK = cX (X-X0+tau1 t)(X-X0+tau2 t)
        s.cX=-8*s.q; 
        for (X,v) in [(G(1,2),G(3,1)),(G(0,1),G(5)),(G(2),G(0,3)),(G(-1),G(-2,1)),(G(7),G(1)),(G(0),G(0))]:
            t=v-s.v0; assert (det3(s.calK(X,v))-s.cX*(X-s.X0+s.tau[0]*t)*(X-s.X0+s.tau[1]*t)).zero()
    def calK(s,X,v):
        a=-2*(X-s.X0); b=2*(v-s.v0)
        return [[2*s.p,2*s.c12,s.G1+a],[2*s.c12.c(),2*s.q,s.G2+b],[s.G1.c()+a,s.G2.c()+b,4*s.h]]
    def T(s,X,v):
        """(K_T+i) g adj(calK) g^* (K_T-i)"""
        k=[X,-X,v,-v]; m=mm(mm(g3,adj3(s.calK(X,v))),ct(g3)); return [[(k[i]+I)*m[i][j]*(k[j]-I) for j in range(4)] for i in range(4)]
    def points(s):
        """second critical vector, Hessians at both points"""
        D=[(s.X0+I)/(s.X0-I),None,(s.v0+I)/(s.v0-I),None]; D[1]=D[0].inv(); D[3]=D[2].inv(); s.D=D
        A=[[ (1 if i==j else 0)-D[i]*s.C[i][j] for j in range(4)] for i in range(4)]; s.A2=A
        A1=[[ (1 if i==j else 0)-s.C[i][j] for j in range(4)] for i in range(4)]; s.A1=A1
        a3=adj3(s.calK(G(s.X0),G(s.v0))); j=next(j for j in range(3) if not a3[j][j].zero()); b=[a3[i][j] for i in range(3)]
        # relation a=K_T b, y=(Cy+y)/2+(y-Cy)/2 = K_T b + i b
        gb=[sum((g3[i][k]*b[k] for k in range(3)),G()) for i in range(4)]; k=[s.X0,-s.X0,s.v0,-s.v0]; u=[(k[i]+I)*gb[i] for i in range(4)]
        assert all(sum((A[i][j]*u[j] for j in range(4)),G()).zero() for i in range(4))
        assert (u[0]*u[0].c()-u[1]*u[1].c()).zero() and (u[2]*u[2].c()-u[3]*u[3].c()).zero()
        s.u=[u1,u]; s.n2=[Fr(1),sum((e*e.c()).r for e in u)]
        H1=[[-s.p.r/2,-s.c12.r/2],[-s.c12.r/2,-s.q.r/2]]              # E = -arg(eigenvalue)
        fX,fv=1+s.X0**2,1+s.v0**2; w=[fX/2,fX/2,fv/2,fv/2]
        ds=sum((a3[a][b_]*sum((g3[i][b_].c()*w[i]*g3[i][a] for i in range(4)),G()) for a in range(3) for b_ in range(3)),G()); assert ds.i==0
        r=-s.cX.r/ds.r; st=(s.tau[0]+s.tau[1]); pt=s.tau[0]*s.tau[1]; assert st.i==0 and pt.i==0
        H2=[[r*fX*fX/2,r*st.r*fX*fv/4],[r*st.r*fX*fv/4,r*pt.r*fv*fv/2]]
        s.H=[H1,H2]; s.ds=ds.r
        s.dH=[h[0][0]*h[1][1]-h[0][1]**2 for h in s.H]; s.sH=[rsqrt(abs(d)) for d in s.dH]
        s.eps=[(G(-1) if d<0 else (I if h[0][0]>0 else -I)) for d,h in zip(s.dH,s.H)]
        s.typ=[('S' if d<0 else ('m' if h[0][0]>0 else 'M')) for d,h in zip(s.dH,s.H)]
    def tau_in(s,sign):
        if s.dq>0: return next(t for t in s.tau if t.i*sign>0)
        L=[]
        for t in s.tau:
            X=s.X0-t*sign; v=G(s.v0+sign); a=adj3(s.calK(X,v)); tr=sum((a[i][i] for i in range(3)),G()); o=s.tau[1] if t is s.tau[0] else s.tau[0]
            dX=s.cX*(o-t)*sign                                    # d/dX det on the line X-X0=-t*(v-v0)
            if (dX*tr).r>0: L.append(t)
        assert len(L)==1; return L[0]
    def M0(s):
        PI=arb.pi(); out=[[acb(0)]*4 for _ in range(4)]; X0,v0=s.X0,s.v0; t3,t4=I-v0,-I-v0; rho={}; rinf={}
        def add(p,R,side):
            for i in range(4):
                for j in range(4):
                    if side>0: out[i][j]=out[i][j]-R[i][j].ball()*(-p).ball().log()/PI
                    else: out[i][j]=out[i][j]+R[i][j].ball()*p.ball().log()/PI
        for side in (1,-1):
            tau=s.tau_in(side); oth=s.tau[1] if tau is s.tau[0] else s.tau[0]; D1=s.cX*(oth-tau)      # d_X det = D1*t
            t1,t2=(X0-I)/tau,(X0+I)/tau; tot=[[G() for _ in range(4)] for _ in range(4)]
            def res2(t,fac): Tm=s.T(X0-tau*t,v0+t); return [[Tm[i][j]*fac for j in range(4)] for i in range(4)]
            P=[(t1,1/(tau*tau*(t1-t2)*(1+(v0+t1)*(v0+t1))*D1*t1)),(t2,1/(tau*tau*(t2-t1)*(1+(v0+t2)*(v0+t2))*D1*t2)),
               (t3,1/((1+(X0-tau*t3)*(X0-tau*t3))*(t3-t4)*D1*t3)),(t4,1/((1+(X0-tau*t4)*(X0-tau*t4))*(t4-t3)*D1*t4)),(G(0),1/((1+X0*X0)*(1+v0*v0)*D1))]
            for p,f in P:
                R=res2(p,f); tot=[[tot[i][j]+R[i][j] for j in range(4)] for i in range(4)]
                if p.zero(): rho[side]=R
                else: add(p,R,side)
            # part 1: X=-i
            t5,t6=(X0+I)/s.tau[0],(X0+I)/s.tau[1]; assert t5.i!=0 and t6.i!=0; lead=s.cX*s.tau[0]*s.tau[1]
            for p,f in [(t5,1/((1+(v0+t5)*(v0+t5))*lead*(t5-t6))),(t6,1/((1+(v0+t6)*(v0+t6))*lead*(t6-t5))),(t3,1/((t3-t4)*lead*(t3-t5)*(t3-t6))),(t4,1/((t4-t3)*lead*(t4-t5)*(t4-t6)))]:
                Tm=s.T(-I,v0+p); R=[[Tm[i][j]*f*I/2 for j in range(4)] for i in range(4)]
                if p is t3 or p is t4:
                    v=v0+p; k=[-I,I,v,-v]; e=1/((t3-t4) if p is t3 else (t4-t3))
                    for i in range(4): R[i][i]=R[i][i]+(k[i]-I)*I/2*e
                tot=[[tot[i][j]+R[i][j] for j in range(4)] for i in range(4)]; add(p,R,side)
            rinf[side]=tot
        L2=arb(2).log()
        for (R,h,dh,fac) in [(rho,s.H[1],s.dH[1],(1+v0*v0)**2/4),(rinf,s.H[0],s.dH[0],Fr(1,4))]:
            assert all((R[1][i][j]+R[-1][i][j]).zero() for i in range(4) for j in range(4))
            be=-2*h[0][0]/dh*fac; lb=acb((arb(abs(be.numerator))/be.denominator).log(),(0 if be>0 else -PI))
            for i in range(4):
                for j in range(4): out[i][j]=out[i][j]+R[1][i][j].ball()/PI*(2*L2-lb)
        # check rho = -d u u^*  (exact): d=eps/(2 pi sqrt|det H|)
        for R,k in ((rho,1),(rinf,0)):
            f=-s.eps[k]/(2*s.sH[k]*s.n2[k]); assert all((R[1][i][j]-f*s.u[k][i]*s.u[k][j].c()).zero() for i in range(4) for j in range(4))
        return out
def coinA(p,q,x,y,e1,e2,X0,v0):
    p,q,x,y,e1,e2=map(Fr,(p,q,x,y,e1,e2)); c=G(x,y); k1=(p*e1+c*e2); k2=(c.c()*e1+q*e2); h=2*(p*e1*e1+q*e2*e2+2*x*e1*e2)
    return Coin(p,q,c,4*I*k1,4*I*k2,h,X0,v0)
def coinB(lam,z1,z2,m,h,X0,v0):
    z1,z2,m=g_(z1),g_(z2),g_(m); lam=Fr(lam); return Coin(lam*z1*z1.c(),lam*z2*z2.c(),lam*z1*z2.c(),4*m*z1,4*m*z2,h,X0,v0)
