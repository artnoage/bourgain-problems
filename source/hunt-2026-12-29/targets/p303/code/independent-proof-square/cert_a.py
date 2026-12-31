"""Fold coin: exact Gaussian rational coin, K=M_reg(omega_0) as a finite sum of residues (algebraic numbers), B_3 in ball arithmetic.
a=b=1, K11=K22=1, K12=-1+iy.  calK(X,v)=[[2,2c12,G1-2X],[.,2,G2+2v],[.,.,4h]];  det calK = A (tau^2 - (v-vs)/c), tau=X-v-ws."""
from cert_c import *
PI=arb.pi(); J=acb(0,1)
class FoldCoin:
    calK=Coin.calK; T=Coin.T
    def __init__(s,y,G1,G2,h,e=1):
        s.p=s.q=G(e); s.c12=G(-e,y); s.G1,s.G2,s.h=g_(G1),g_(G2),g_(h); s.X0=s.v0=Fr(0)
        K0=s.calK(G(0),G(0)); n2=[2,2,4]; KK=mm(mm(g3,[[K0[a][b]/(n2[a]*n2[b]) for b in range(3)] for a in range(3)]),ct(g3)); s.KK=KK
        A=[[KK[i][j]+(I if i==j else 0) for j in range(4)] for i in range(4)]; B=[[KK[i][j]-(I if i==j else 0) for j in range(4)] for i in range(4)]
        Y=solve([[A[j][i] for j in range(4)] for i in range(4)],[[B[j][i] for j in range(4)] for i in range(4)])
        s.C=[[Y[j][i]+Fr(1,2) for j in range(4)] for i in range(4)]
        CC=mm(s.C,ct(s.C)); assert all((CC[i][j]-(1 if i==j else 0)).zero() for i in range(4) for j in range(4))
        # det = a2 w^2 + a1 w + b1 v + a0 , w=X-v
        d=lambda X,v: det3(s.calK(g_(X),g_(v)))
        a0=d(0,0); f1,fm=d(1,0),d(-1,0); a2=(f1+fm)/2-a0; a1=(f1-fm)/2; b1=d(1,1)-a0
        for (X,v) in [(G(1,2),G(3,1)),(G(0,1),G(5)),(G(2),G(0,3)),(G(-1),G(-2,1)),(G(7),G(1))]:
            w=X-v; assert (d(X,v)-(a2*w*w+a1*w+b1*v+a0)).zero()
        assert a2.i==a1.i==b1.i==a0.i==0 and b1.r!=0
        s.A=a2.r; s.ws=-a1.r/(2*a2.r); s.c=-a2.r/b1.r; s.vs=-(a0.r-a1.r**2/(4*a2.r))/b1.r       # v=vs+c tau^2
    def Kreg(s):
        """finite part of M at z=1"""
        c,vs,ws=s.c,s.vs,s.ws; r4=range(4); out=[[acb(0)]*4 for _ in r4]
        Tb=lambda X,v: s.Tball(X,v)
        # side of the real branch: X_in on v beyond vs ; sign rule d_X det * tr adj calK >0 , d_X det = 2 A tau
        up=1 if c>0 else -1                       # real roots for v>vs (c>0) resp. v<vs
        def tr(tau): v=vs+c*tau*tau; a=adj3(s.calK(G(v+ws+tau),G(v))); return sum((a[i][i] for i in range(3)),G()).r
        sig=[sg for sg in (1,-1) if s.A*sg*tr(Fr(sg)*Fr(1,1000))>0]; assert len(sig)==1; sig=sig[0]; s.sig=sig
        # the path in tau: c>0: v from -inf to vs : tau from -i inf to 0, then 0 to sig inf.   c<0: v from -inf to vs: tau from sig inf to 0, then 0 to -i inf
        # integrand f dtau, f = (c/A) T(X,v)/(pi (1+v^2)(1+X^2)) ; poles v=+-i, X=+-i
        pol=[]
        for e in (J,-J):
            r=((e-ab(vs))/ab(c)).sqrt(); pol+=[('v',e,r),('v',e,-r)]
            D=(1-4*ab(c)*(ab(vs+ws)-e)).sqrt(); pol+=[('X',e,(-1+D)/(2*ab(c))),('X',e,(-1-D)/(2*ab(c)))]
        n=0
        for kind,e,t in pol:
            assert not (t.real.contains(0) or t.imag.contains(0))
            if t.imag<0 and (t.real*sig)>0:
                n+=1; v=ab(vs)+ab(c)*t*t; X=v+ab(ws)+t; Tm=Tb(X,v)
                den=(2*e*2*ab(c)*t*(1+X*X)) if kind=='v' else (2*e*(2*ab(c)*t+1)*(1+v*v))
                fac=ab(c)/ab(s.A)/PI/den*2*PI*J*(-1 if sig>0 else 1)*(1 if c>0 else -1)
                for i in r4:
                    for j in r4: out[i][j]=out[i][j]+Tm[i][j]*fac
        s.npol=n
        # part 1: int dv/(pi(1+v^2)) G(-i,v), G=(i/2)[(K_T-i)+T/det] ; residues in the upper half plane v (closing), growth cancels
        # det(-i,v)=A((-i-v-ws)^2-(v-vs)/c) , roots v1,v2
        A_=ab(s.A); b=2*(J+ab(ws))-1/ab(c); q=(J+ab(ws))**2+ab(vs)/ab(c); Dd=(b*b-4*q).sqrt(); v1,v2=(-b+Dd)/2,(-b-Dd)/2; s.rv=(v1,v2)
        # integrand h(v)=G(-i,v)/(pi(1+v^2)) = O(v^-2): integral = 2 pi i sum of residues in Im v>0
        for t,o in ((v1,v2),(v2,v1)):
            assert not t.imag.contains(0)
            if t.imag>0:
                Tm=Tb(-J,t); fac=J/2/(PI*(1+t*t)*A_*(t-o))*2*PI*J
                for i in r4:
                    for j in r4: out[i][j]=out[i][j]+Tm[i][j]*fac
        t=J; Tm=Tb(-J,t); dt=A_*(t-v1)*(t-v2); k=[-J,J,t,-t]
        for i in r4:
            for j in r4: out[i][j]=out[i][j]+(J/2*((k[i]-J if i==j else 0)+Tm[i][j]/dt))/(PI*2*J)*2*PI*J
        return acb_mat(out)
    def Tball(s,X,v):
        a=lambda z: z.ball() if isinstance(z,G) else acb(z)
        kk=[[a(g_(e)) for e in r] for r in s.calK(G(0),G(0))]; kk[0][2]=kk[0][2]-2*X; kk[2][0]=kk[2][0]-2*X; kk[1][2]=kk[1][2]+2*v; kk[2][1]=kk[2][1]+2*v
        def m(i,j):
            r=[q for q in range(3) if q!=j]; c_=[q for q in range(3) if q!=i]; return (kk[r[0]][c_[0]]*kk[r[1]][c_[1]]-kk[r[0]][c_[1]]*kk[r[1]][c_[0]])*(-1)**(i+j)
        ad=acb_mat([[m(i,j) for j in range(3)] for i in range(3)]); g=acb_mat([[e.ball() for e in r] for r in g3]); M=g*ad*g.transpose(); k=[X,-X,v,-v]
        return [[(k[i]+J)*M[i,j]*(k[j]-J) for j in range(4)] for i in range(4)]
def ab(f): f=Fr(f); return acb(arb(f.numerator)/f.denominator)
def bv(x): return acb_mat([[e.ball()] for e in x])
def expansion(c):
    """exact Taylor coefficients (order<=4) of u, E=i log lambda in k=x e+y n, e=(1,1), n=(1,-1)"""
    from math import factorial,comb
    u0=[G(Fr(1,2))]*4; C=c.C; r4=range(4); ms=[(i,d-i) for d in range(5) for i in range(d,-1,-1)]
    # generator x (Z1+Z2)+ y (Z1-Z2)
    ga=[1,-1,1,-1]; gb=[1,-1,-1,1]
    pw=lambda n: [G(1),I,G(-1),-I][n%4]
    Dq={(i,j):[pw(i+j)*Fr(ga[m]**i*gb[m]**j,factorial(i)*factorial(j)) for m in r4] for (i,j) in ms}
    A=[[C[i][j]-(1 if i==j else 0)+u0[i]*u0[j].c() for j in r4] for i in r4]
    mv=lambda M,x: [sum((M[i][j]*x[j] for j in r4),G()) for i in r4]
    u={(0,0):u0}; lam={(0,0):G(1)}; Cu={(0,0):mv(C,u0)}
    for m in ms[1:]:
        rhs=[G()]*4
        for q in ms:
            r=(m[0]-q[0],m[1]-q[1])
            if q==(0,0) or min(r)<0: continue
            rhs=[a+Dq[q][i]*Cu[r][i] for i,a in enumerate(rhs)]
        lm=sum((u0[i].c()*rhs[i] for i in r4),G())
        for q in ms:
            r=(m[0]-q[0],m[1]-q[1])
            if q==(0,0) or min(r)<0 or r==(0,0): continue
            rhs=[a-lam[q]*u[r][i] for i,a in enumerate(rhs)]
        lam[m]=lm; u[m]=[z[0] for z in solve(A,[[lm*u0[i]-rhs[i]] for i in r4])]; Cu[m]=mv(C,u[m])
    def mul(a,b):
        o={}
        for x,v in a.items():
            for y,w in b.items():
                z=(x[0]+y[0],x[1]+y[1])
                if sum(z)<=4: o[z]=o.get(z,G())+v*w
        return o
    x={k:v for k,v in lam.items() if k!=(0,0)}; L={}; p={(0,0):G(1)}
    for n in range(1,5):
        p=mul(p,x)
        for k_,v in p.items(): L[k_]=L.get(k_,G())+v*Fr((-1)**(n+1),n)
    E={k_:I*v for k_,v in L.items()}; assert all(v.i==0 for v in E.values())
    return u,{k_:v.r for k_,v in E.items()}
def data(c):
    u,E=expansion(c); assert all(E.get(k,0)==0 for k in ((1,0),(0,1),(2,0),(1,1))) and E[(0,2)]>0
    sg=1 if E[(3,0)]>0 else -1      # orientation of x
    e=lambda a,b: E[(a,b)]*sg**a; U=lambda a,b: bv(u[(a,b)])*(sg**a)
    ar=lambda f: arb(Fr(f).numerator)/Fr(f).denominator
    c3,E02,E21,E12,E40=e(3,0),e(0,2),e(2,1),e(1,2),e(4,0); ph=-E21/(2*E02); c4=E40+E21*ph+E02*ph*ph
    g1=1/ar(c3).root(3); g2=-ar(c4/(3*c3))*g1*g1; j1=(2*g2/g1-ar(E12/(2*E02))*g1)/2; j0=(2*g1/ar(E02).sqrt()/(4*PI*PI)).sqrt()
    c.E=E; c.c3=c3
    return {(0,0):U(0,0)*j0,(1,0):(U(1,0)*g1+U(0,0)*j1)*j0,(2,0):(U(1,0)*g2+(U(2,0)+U(0,1)*ar(ph))*g1*g1+U(1,0)*(j1*g1))*j0,(0,1):U(0,1)*(j0/ar(E02).sqrt())}
# ---- Puiseux series: dict (w,k)-> matrix, meaning s^{(w-4k)/6} t^k
W=5
def fcoef(m,yy):
    """F_{m,yy}=int int x^m y^yy/(s-y^2-x^3+3tx): {(w,k):coef}"""
    q=lambda a: arb(Fr(a).numerator)/Fr(a).denominator
    BB=lambda p,r: q(p).gamma()*q(r).gamma()*q(p+r).rgamma()
    e=Fr(-1,2) if yy==0 else Fr(1,2); out={}
    for k in range(4):
        b=e-k; a=Fr(m+k+1,3); JJ=acb(BB(a,b+1)/3+(-1)**(m+k)*BB(a,-b-a)/3)+(acb(0,1)*PI*q(b)).exp()*BB(b+1,-a-b)/3
        bi=Fr(1)
        for r in range(k): bi=bi*(e-r)/(r+1)
        w=int(2*(m+k+1)+6*b)+4*k
        if -1<=w<=W: out[(w,k)]=-J*PI*q(bi)*3**k*JJ
    return out
def smul(A,B):
    R={}
    for (w,k),x in A.items():
        for (w2,k2),y in B.items():
            if w+w2<=W and k+k2<=3: R[(w+w2,k+k2)]=R[(w+w2,k+k2)]+x*y if (w+w2,k+k2) in R else x*y
    return R
def sadd(A,B,c=1):
    R=dict(A)
    for k,x in B.items(): R[k]=R[k]+x*c if k in R else x*c
    return R
def Nseries(K,U):
    """N=M^-1 up to weight W; M=K+i sum F_{ij}. Uses N0=(K+f u0u0^*)^-1 = Ninf + v0 beta/(kap+f), f=i F_0"""
    H=lambda A: A.transpose().conjugate() if hasattr(A,'conjugate') else acb_mat([[A[i,j].conjugate() for i in range(A.nrows())] for j in range(A.ncols())])
    u0=U[(0,0)]; Ki=K.inv(); kap=1/(H(u0)*Ki*u0)[0,0]; Ninf=Ki-Ki*u0*H(u0)*Ki*kap; v0b=Ki*u0*H(u0)*Ki*(kap*kap)
    f=[(w,k,c) for (w,k),c in fcoef(0,0).items()]; lead=J*[c for w,k,c in f if (w,k)==(-1,0)][0]
    # 1/(kap+f)= (1/lead) s^{1/6} * 1/(1+rest)
    one={(0,0):acb_mat([[1]])}; rest={(1,0):acb_mat([[kap/lead]])}
    for w,k,c in f:
        if (w,k)!=(-1,0): rest=sadd(rest,{(w+1,k):acb_mat([[J*c/lead]])})
    inv=one; p=one
    # rest has terms of weight 0 with t^k, k=1..3: up to W+3 factors contribute
    for _ in range(W+3): p=smul(p,{a:-x for a,x in rest.items()}); inv=sadd(inv,p)
    assert not smul(p,{a:-x for a,x in rest.items()})
    iv={(w+1,k):x[0,0]/lead for (w,k),x in inv.items() if w+1<=W}
    N0=sadd({(0,0):Ninf},{a:v0b*x for a,x in iv.items()})
    # perturbation  M-K-f u0u0^*
    E={}
    for a,x in U.items():
        for b,y in U.items():
            m,n=a[0]+b[0],a[1]+b[1]
            if (m,n)==(0,0) or n%2: continue
            for key,c in fcoef(m,n).items(): E=sadd(E,{key:x*H(y)*(J*c)})
    N=N0; P=N0
    for _ in range(2*W): P={a:x*(-1) for a,x in smul(smul(P,E),N0).items()}; N=sadd(N,P)
    # a posteriori: (K+f u0u0^*+E) N = 1 for all weights -1..W-1 (weight W needs N of weight W+1)
    Mx=sadd({(0,0):K},{(w,k):u0*H(u0)*(J*c) for w,k,c in f}); Mx=sadd(Mx,E); T=smul(Mx,N)
    for (w,k),x in T.items():
        if w<=W-1:
            for i in range(4):
                for j in range(4):
                    e=x[i,j]-(1 if (w,k)==(0,0) and i==j else 0)
                    assert e.contains(0) and float(abs(e).upper())<1e-25,(w,k,i,j,e)
    return N,H
def B3(K,U,kk=3):
    N,H=Nseries(K,U); R=acb_mat(4,4)
    for (w,a),x in N.items():
        for (w2,b),y in N.items():
            j=w2-4*b
            if a+b==kk and (w-4*a)+j==-6 and w>=1 and w2>=1: R=R+H(x)*y*(1-(J*PI*j/3).exp())
    return R
if __name__=='__main__':
    import numpy as np
    c=FoldCoin(1,G(0,2),G(0,1),Fr(0),e=-1); K=c.Kreg(); U=data(c)
    for kk in (0,1,2): print('B_%d contains 0:'%kk,all(B3(K,U,kk)[i,j].contains(0) for i in range(4) for j in range(4)))
    B=B3(K,U); f=lambda M: np.array([[complex(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
    Bn=f(B); print('hermitian defect %.1e'%abs(Bn-Bn.conj().T).max(),'eig',np.linalg.eigvalsh((Bn+Bn.conj().T)/2),'radius',max(float(B[i,j].rad()) for i in range(4) for j in range(4)))
