# real coins on pair walls (normal form 2.2 / Lemma 4.2) and high precision M(s;C)
import numpy as np, gmpy2, mpmath as mp
from gmpy2 import mpc, mpfr
PREC=220
gmpy2.get_context().precision=PREC; mp.mp.prec=PREC
def tomp(z): 
    return mp.mpc(mp.mpf(z.real) if not isinstance(z,(int,float)) else z, mp.mpf(z.imag) if not isinstance(z,(int,float)) else 0)
def H(A): return A.transpose_conj()
def fbasis(a,b):
    a=mp.mpf(a); b=mp.mpf(b); n=mp.sqrt(a*a+b*b); ah=a/n; bh=b/n; r2=mp.sqrt(2)
    f=mp.matrix([[1/r2,0,bh/r2],[-1/r2,0,bh/r2],[0,1/r2,-ah/r2],[0,-1/r2,-ah/r2]])
    u=mp.matrix([a,a,b,b])
    return f,u,ah,bh
def coin_from_K(a,b,K):
    f,u,ah,bh=fbasis(a,b); n2=2*(mp.mpf(a)**2+mp.mpf(b)**2)
    I3=mp.eye(3); C2=(K-1j*I3)*(K+1j*I3)**-1
    return u*u.T/n2+f*C2*H(f)
def Dk(k1,k2): return mp.diag([mp.exp(1j*k1),mp.exp(-1j*k1),mp.exp(1j*k2),mp.exp(-1j*k2)])
Z1=mp.diag([1,-1,0,0]); Z2=mp.diag([0,0,1,-1])
def crit_data(C,k):
    """critical point at k (energy 0): returns u (norm 1), Hessian H, du_alpha (perp to u)"""
    U=Dk(*k)*C
    A=mp.eye(4)-U
    # kernel by inverse iteration with (A^*A + tiny)
    B=H(A)*A; x=mp.matrix([1,mp.mpf('0.3')+0.2j,0.7-0.1j,-0.4+0.5j]); 
    lu=(B+mp.eye(4)*mp.mpf(10)**-40)
    for _ in range(4):
        x=mp.lu_solve(lu,x); x=x/mp.norm(x)
    u=x; res=mp.norm(A*u)
    # eigenvalues simple? second smallest singular value
    P=mp.eye(4)-u*H(u); Ai=(A+u*H(u))**-1          # (A + uu^*)^{-1} inverts A on u^perp (A normal)
    du=[P*(Ai*(P*(Z*u*1j))) for Z in (Z1,Z2)]
    bal=[abs((H(u)*Z*u)[0]) for Z in (Z1,Z2)]
    Hs=mp.matrix(2,2)
    for al,Z in enumerate((Z1,Z2)):
        for be in range(2): Hs[al,be]=-2*mp.re((H(du[be])*Z*u)[0])
    return u,Hs,du,res,bal
def predicted(C,ks):
    dat=[crit_data(C,k) for k in ks]; us=[d[0] for d in dat]
    # F = orthonormal basis of span(u1,u2)^perp
    V=mp.matrix(4,2)
    for i in range(4): V[i,0]=us[0][i]; V[i,1]=us[1][i]
    P=mp.eye(4)-V*(H(V)*V)**-1*H(V)
    cols=[]
    for j in range(4):
        v=P[:,j]
        for c in cols: v=v-c*(H(c)*v)[0]
        if mp.norm(v)>0.1 and len(cols)<2: cols.append(v/mp.norm(v))
    F=mp.matrix(4,2)
    for i in range(4): F[i,0]=cols[0][i]; F[i,1]=cols[1][i]
    ds=[];als=[];S0=mp.matrix(4,4)
    for (u,Hs,du,res,bal) in dat:
        det=mp.det(Hs)
        eps=-1 if det<0 else (1j if Hs[0,0]>0 else -1j)
        d=mp.mpc(eps)/(2*mp.pi*mp.sqrt(abs(det))); ds.append(d)
        Hi=Hs**-1; y=[H(F)*v for v in du]; al=mp.matrix(2,2)
        for i in range(2):
            for j in range(2): al+=Hi[i,j]*(y[i]*H(y[j]))
        als.append(d*al); S0+=d*(u*H(u))
    return dat,V,F,ds,als,S0
def M_of_s(C,s,N):
    """M(s;C), Im s>0 : k1-integral by residues, k2-integral by the trapezoidal rule with N points (gmpy2 object arrays)"""
    w=mp.exp(1j*mp.mpmathify(s)); g=lambda z: mpc(gmpy2.mpfr(str(mp.nstr(mp.re(z),70))),gmpy2.mpfr(str(mp.nstr(mp.im(z),70))))
    c=np.array([[g(C[i,j]) for j in range(4)] for i in range(4)],dtype=object); w=g(w)
    pi=gmpy2.const_pi()
    z=np.array([gmpy2.rect(mpfr(1),2*pi*k/N) for k in range(N)],dtype=object); zi=np.array([x.conjugate() for x in z],dtype=object)
    # N2 = diag(1/z2,z2) - w C22
    n11=zi-w*c[2,2]; n12=-w*c[2,3]; n21=-w*c[3,2]; n22=z-w*c[3,3]; dt=n11*n22-n12*n21
    i11=n22/dt; i12=-n12/dt; i21=-n21/dt; i22=n11/dt
    wc12=w*c[:2,2:]; wc21=w*c[2:,:2]
    def mul(A,B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
    Ni=[[i11,i12],[i21,i22]]; W12=[[wc12[0,0],wc12[0,1]],[wc12[1,0],wc12[1,1]]]; W21=[[wc21[0,0],wc21[0,1]],[wc21[1,0],wc21[1,1]]]
    NW21=mul(Ni,W21); W12N=mul(W12,Ni); X=mul(W12,NW21)
    g11=w*c[0,0]+X[0][0]; g12=w*c[0,1]+X[0][1]; g21=w*c[1,0]+X[1][0]; g22=w*c[1,1]+X[1][1]
    dG=g11*g22-g12*g21; p=1+dG; disc=p*p-4*g11*g22
    rt=np.array([gmpy2.sqrt(x) for x in disc],dtype=object)
    r1=(p+rt)/(2*g11); r2=(p-rt)/(2*g11)
    zeta=np.array([x if abs(x)<abs(y) else y for x,y in zip(r1,r2)],dtype=object); other=np.array([y if abs(x)<abs(y) else x for x,y in zip(r1,r2)],dtype=object)
    assert max(abs(x) for x in zeta)<1 and min(abs(x) for x in other)>1
    qp=2*g11*zeta-p
    S=[[-(zeta-g22)/qp,-g12/qp],[-g21/qp,-(1/g22+1/(zeta*qp)-g11/qp)]]
    SL=[[-(1/qp-1-g22/(zeta*qp)),-(g12*zeta/qp)],[-g21*(1/g22+1/(zeta*qp)),-(1-g11*zeta)/qp]]
    f=[[None]*4 for _ in range(4)]
    A12=mul(S,W12N); A21=mul(NW21,SL); A22=mul(NW21,A12)
    for i in range(2):
        for j in range(2):
            lam=[zi,z][j]
            f[i][j]=SL[i][j]; f[i][2+j]=A12[i][j]*lam; f[2+i][j]=A21[i][j]; f[2+i][2+j]=(Ni[i][j]+A22[i][j])*lam
    out=mp.matrix(4,4)
    for i in range(4):
        for j in range(4):
            v=sum(f[i][j][1:],f[i][j][0])/N; out[i,j]=mp.mpc(mp.mpf(str(v.real)),mp.mpf(str(v.imag)))
    return out
def classA(a,b,p,q,x,y,eta,r0):
    Kp=mp.matrix([[p,mp.mpc(x,y)],[mp.mpc(x,-y),q]]); B=mp.matrix([[1,0,1j*mp.mpf(eta[0])],[0,1,1j*mp.mpf(eta[1])]])
    K=H(B)*Kp*B; K[0,2]+=r0[0];K[2,0]+=r0[0];K[1,2]+=r0[1];K[2,1]+=r0[1]; return K
def classB(lam,z,mu,K33,r0):
    z=[mp.mpmathify(z[0]),mp.mpmathify(z[1])]; K=mp.matrix(3,3)
    for i in range(2):
        for j in range(2): K[i,j]=lam*z[i]*mp.conj(z[j])
        K[i,2]=r0[i]+mu*z[i]; K[2,i]=mp.conj(K[i,2])
    K[2,2]=K33; return K
def k_from_r0(a,b,r0):
    n=mp.sqrt(mp.mpf(a)**2+mp.mpf(b)**2); ah=a/n; bh=b/n
    X=r0[0]/bh; v=-r0[1]/ah
    return (2*mp.acot(X),2*mp.acot(v))
def classC0(a,b,p,x,y,k1,k2,K33):
    K=mp.matrix([[p,mp.mpc(x,y),k1],[mp.mpc(x,-y),0,k2],[mp.conj(k1),mp.conj(k2),K33]])
    n=mp.sqrt(mp.mpf(a)**2+mp.mpf(b)**2); ah=a/n
    # adj(K') = [[q,-K12],[-K21,p]], m = Re(adj(K')k)
    m1=mp.re(-mp.mpc(x,y)*k2); m2=mp.re(-mp.mpc(x,-y)*k1+p*k2)
    v0=m1/(ah*x); detKp=-(x*x+y*y); kv=mp.matrix([k1,k2]); adj=mp.matrix([[0,-mp.mpc(x,y)],[-mp.mpc(x,-y),p]])
    cp=K33*detKp-mp.re((H(kv)*adj*kv)[0])-p*m1**2/mp.mpf(x)**2-2*m1*m2/x
    return K,(mp.mpf(0),2*mp.acot(v0)),cp
