"""Class (C0): K22=0.  calK=[[2p,2c,G1-2X],[.,0,G2+2t],[.,.,4h]], t=v-v0, Re(c G2)=0: level curve = {X=infinity} + {16 x t X = Q(t)}; second saddle at X=infinity, t=0."""
from cert_c import *
class CoinC0(Coin):
    def __init__(s,p,c12,G1,G2,h,v0):
        s.p,s.q,s.c12,s.G1,s.G2,s.h,s.X0,s.v0=g_(p),G(0),g_(c12),g_(G1),g_(G2),g_(h),Fr(0),Fr(v0); s.x=s.c12.r
        assert (s.c12*s.G2).r==0
        K0=s.calK(G(0),G(0)); n2=[2,2,4]
        s.KK=KK=mm(mm(g3,[[K0[a][b]/(n2[a]*n2[b]) for b in range(3)] for a in range(3)]),ct(g3))      # = sum f_a K_ab f_b^* - (K_T at X=v=0 : 0)
        A=[[KK[i][j]+(I if i==j else 0) for j in range(4)] for i in range(4)]; B=[[KK[i][j]-(I if i==j else 0) for j in range(4)] for i in range(4)]
        Y=solve([[A[j][i] for j in range(4)] for i in range(4)],[[B[j][i] for j in range(4)] for i in range(4)])
        s.C=[[Y[j][i]+Fr(1,2) for j in range(4)] for i in range(4)]
        CC=mm(s.C,ct(s.C)); assert all((CC[i][j]-(1 if i==j else 0)).zero() for i in range(4) for j in range(4))
        # det calK = -16 x t X + q2 t^2+q1 t+q0
        s.q2=-8*s.p.r; s.q1=8*(s.c12*s.G1.c()).r-8*(s.p*s.G2).r; s.q0=(-2*s.p*s.G2*s.G2.c()-16*s.h*s.c12*s.c12.c()).r+4*(s.c12*s.G2*s.G1.c()).r
        for (X,t) in [(G(1,2),G(3,1)),(G(0,1),G(5)),(G(2),G(0,3)),(G(-1),G(-2,1)),(G(7),G(1))]:
            assert (det3(s.calK(X,s.v0+t))-(-16*s.x*t*X+s.q2*t*t+s.q1*t+s.q0)).zero()
        # roots of Q(t)=16 x t X at X=+-i  (required to be Gaussian rational): t = [-(q1 -+ 16 i x) +- sqrt(..)]/(2 q2)
        s.rt={}
        for sg in (1,-1):
            b=G(s.q1,-16*s.x*sg); dsc=b*b-4*s.q2*s.q0; w=gsqrt(dsc); s.rt[sg]=[(-b+w)/(2*s.q2),(-b-w)/(2*s.q2)]
    def Tinf(s,v):
        """lim T(X,v)/(1+X^2), X->infinity (T has degree 2 in X)"""
        f=lambda X: s.T(G(X),v)
        A,B,E,Fq=f(1),f(-1),f(0),f(2)
        R=[[(A[i][j]+B[i][j])/2-E[i][j] for j in range(4)] for i in range(4)]; L=[[(A[i][j]-B[i][j])/2 for j in range(4)] for i in range(4)]
        assert all((Fq[i][j]-(4*R[i][j]+2*L[i][j]+E[i][j])).zero() for i in range(4) for j in range(4)); return R
    def points(s):
        y=(s.v0+I)/(s.v0-I); D=[G(1),G(1),y,y.inv()]; s.D=D
        s.A2=A=[[ (1 if i==j else 0)-D[i]*s.C[i][j] for j in range(4)] for i in range(4)]; s.A1=[[ (1 if i==j else 0)-s.C[i][j] for j in range(4)] for i in range(4)]
        b=[G(0),G(0),G(1),G(-1)]; Kb=[sum((s.KK[i][j]*b[j] for j in range(4)),G()) for i in range(4)]; e=s.v0-Kb[2]; a=[k+e for k in Kb]; assert (a[3]-s.v0).zero()
        u=[a[i]+I*b[i] for i in range(4)]
        assert all(sum((A[i][j]*u[j] for j in range(4)),G()).zero() for i in range(4)) and (u[0]*u[0].c()-u[1]*u[1].c()).zero() and (u[2]*u[2].c()-u[3]*u[3].c()).zero()
        s.u=[u1,u]; s.n2=[Fr(1),sum((z*z.c()).r for z in u)]
        H1=[[-s.p.r/2,-s.x/2],[-s.x/2,Fr(0)]]
        # E=-det/d_s det, d_s det = tr(g adj g^* diag(1+X^2,1+X^2,1+v^2,1+v^2))/2 ~ X^2 sigma, X=2/k1, v-v0=-(1+v0^2)/2 k2
        fv=1+s.v0**2; ad=lambda X: mm(mm(g3,adj3(s.calK(G(X),G(s.v0)))),ct(g3)); a0,a1,am=ad(0),ad(1),ad(-1)
        sig=((a0[0][0]+a0[1][1])+fv*((a1[2][2]+am[2][2])/2-a0[2][2]+(a1[3][3]+am[3][3])/2-a0[3][3]))/2; assert sig.i==0 and (a1[0][0]-a0[0][0]).zero() and (a1[1][1]-a0[1][1]).zero(); sig=sig.r
        H2=[[-s.q0/(2*sig),-(-16*s.x)*(-fv/2)/(2*sig)],[-(-16*s.x)*(-fv/2)/(2*sig),Fr(0)]]
        s.H=[H1,H2]; s.dH=[h[0][0]*h[1][1]-h[0][1]**2 for h in s.H]; s.sH=[rsqrt(abs(d)) for d in s.dH]; s.eps=[G(-1),G(-1)]; s.typ=['S','S']; s.sig=sig
    def M0(s):
        PI=arb.pi(); out=[[acb(0)]*4 for _ in range(4)]; v0=s.v0; t3,t4=I-v0,-I-v0; rho={}; rinf={}; r4=range(4); s.fin={}
        def add(p,R,side):
            for i in r4:
                for j in r4:
                    if side>0: out[i][j]=out[i][j]-R[i][j].ball()*(-p).ball().log()/PI
                    else: out[i][j]=out[i][j]+R[i][j].ball()*p.ball().log()/PI
        X1=lambda t: (s.q2*t*t+s.q1*t+s.q0)/(16*s.x*t)
        for side in (1,-1):
            t=G(side); a=adj3(s.calK(X1(t),v0+t)); tr=sum((a[i][i] for i in range(3)),G()); fin=(-16*s.x*side*tr).r>0; s.fin[side]=fin
            tot=[[G() for _ in r4] for _ in r4]; P=[]
            if fin:   # x_in = finite root X1(t): T/((1+X1^2)(1+v^2)(-16 x t)); 1+X1^2=prod(t-roots) q2^2/(256 x^2 t^2)
                rts=s.rt[1]+s.rt[-1]; cst=s.q2**2/(256*s.x**2)
                def f(t,skip):
                    r=G(1)
                    for q in rts:
                        if q is not skip: r=r*(t-q)
                    for q in (t3,t4):
                        if q is not skip: r=r*(t-q)
                    return t/(cst*r*(-16*s.x))                 # = 1/((1+X1^2)(1+v^2)(-16xt)) without the factor (t-skip)
                P=[(q,[[e*f(q,q) for e in row] for row in s.T(X1(q),v0+q)]) for q in rts+[t3,t4]]
                # residue at t=0: T(X1)~X1^2 Tinf
                Ti=s.Tinf(G(v0)); P.append((G(0),[[e/((1+v0*v0)*(-16*s.x)) for e in row] for row in Ti]))
            else:     # line k1=0: eigenvector u2+t(1,1,1,1), residue u u^*/(|u_W|^2-|u_E|^2) = u u^*/(2 t Re(u2_W-u2_E))
                u=s.u[1]; dl=2*(u[1]-u[0]).r; U=lambda t: [[(u[i]+t)*(u[j].c()+t) for j in r4] for i in r4]
                for q,o in ((t3,t4),(t4,t3)): P.append((q,[[e/((q-o)*dl*q) for e in row] for row in U(q)]))
                P.append((G(0),[[e/((1+v0*v0)*dl) for e in row] for row in U(G(0))]))
            t5,t6=s.rt[-1]; lead=s.q2                              # det at X=-i : q2 (t-t5)(t-t6)
            for p,fc in [(t5,1/((1+(v0+t5)*(v0+t5))*lead*(t5-t6))),(t6,1/((1+(v0+t6)*(v0+t6))*lead*(t6-t5))),(t3,1/((t3-t4)*lead*(t3-t5)*(t3-t6))),(t4,1/((t4-t3)*lead*(t4-t5)*(t4-t6)))]:
                Tm=s.T(-I,v0+p); R=[[Tm[i][j]*fc*I/2 for j in r4] for i in r4]
                if p is t3 or p is t4:
                    v=v0+p; k=[-I,I,v,-v]; e=1/((t3-t4) if p is t3 else (t4-t3))
                    for i in r4: R[i][i]=R[i][i]+(k[i]-I)*I/2*e
                P.append((p,R))
            for p,R in P:
                tot=[[tot[i][j]+R[i][j] for j in r4] for i in r4]
                if p.zero(): rho[side]=R
                else: add(p,R,side)
            rinf[side]=tot
        L2=arb(2).log()
        for (R,h,dh,fac,k) in [(rho,s.H[1],s.dH[1],(1+v0*v0)**2/4,1),(rinf,s.H[0],s.dH[0],Fr(1,4),0)]:
            assert all((R[1][i][j]+R[-1][i][j]).zero() for i in r4 for j in r4)
            f=-s.eps[k]/(2*s.sH[k]*s.n2[k]); assert all((R[1][i][j]-f*s.u[k][i]*s.u[k][j].c()).zero() for i in r4 for j in r4)
            be=-2*h[0][0]/dh*fac; lb=acb((arb(abs(be.numerator))/be.denominator).log(),(0 if be>0 else -PI))
            for i in r4:
                for j in r4: out[i][j]=out[i][j]+R[1][i][j].ball()/PI*(2*L2-lb)
        return out
def gsqrt(z):
    n=rsqrt(z.r*z.r+z.i*z.i); a=rsqrt((n+z.r)/2) if n+z.r!=0 else Fr(0); b=z.i/(2*a) if a else rsqrt(-z.r); return G(a,b)
if __name__=='__main__':
    import numpy as np
    c=CoinC0(1,G(1,Fr(1,2)),G(Fr(3,20),Fr(7,10)),G(Fr(1,2),1),Fr(-9,20),Fr(1,3)); c.points(); print('u2',c.u[1],'H',c.H,'roots',c.rt); M=c.M0(); print('finite root chosen on side',c.fin)
    Mn=np.array([[complex(e) for e in r] for r in M])
    print('eigenvalues of the hermitian part of M_0',np.linalg.eigvalsh((Mn+Mn.conj().T)/2)); 
