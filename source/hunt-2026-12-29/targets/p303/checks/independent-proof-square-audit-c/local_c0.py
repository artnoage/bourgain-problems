# Case II: the data alpha_j^(2), ct_j^(i) of (6.18) computed from their definition (period integrals of the true a_j(s,t)) versus the formulas of 8.4
from coin import *
mp.mp.dps=60
mpf=mp.mpf; mpc_=mp.mpc
def coin_C0(p,K12,v0,k13,k23,K33):
    return mp.matrix([[p,K12,k13],[mp.conj(K12),0,k23],[mp.conj(k13),mp.conj(k23),K33]])
def residue_mat(C,w,k2,which):
    """R(zeta)=Res_{z1=zeta} (1-w D C)^{-1}/z1 for the two roots; which = selector function(z_a,z_b)->root"""
    z2=mp.exp(1j*k2)
    c=C
    N2=mp.matrix([[1/z2-w*c[2,2],-w*c[2,3]],[-w*c[3,2],z2-w*c[3,3]]]); Ni=N2**-1
    c12=w*c[0:2,2:4]; c21=w*c[2:4,0:2]
    G=w*c[0:2,0:2]+c12*Ni*c21
    g11,g12,g21,g22=G[0,0],G[0,1],G[1,0],G[1,1]
    dG=g11*g22-g12*g21; pp=1+dG; disc=pp*pp-4*g11*g22; rt=mp.sqrt(disc)
    ra=(pp+rt)/(2*g11); rb=(pp-rt)/(2*g11)
    z=which(ra,rb)
    qp=2*g11*z-pp
    # S2^{-1} = (-z/q)[[z-g22,g12],[g21,1/z-g11]]; residue of S2^{-1}/z1 at root: (-1/q')[[..]]
    S=mp.matrix([[-(z-g22)/qp,-g12/qp],[-g21/qp,-(1/z-g11)/qp]])
    Lam=mp.diag([1/z,z]); Lam2=mp.diag([1/z2,z2])
    A=S*Lam; B=S*c12*Ni*Lam2; Cc=Ni*c21*S*Lam; D=Ni*c21*S*c12*Ni*Lam2
    R=mp.matrix(4,4)
    for i in range(2):
        for j in range(2): R[i,j]=A[i,j]; R[i,2+j]=B[i,j]; R[2+i,j]=Cc[i,j]; R[2+i,2+j]=D[i,j]
    return R,z,(ra,rb)
def a_of(C,s,k2c,rho=mpf('0.12'),N=240):
    """a_j(s,t) = -(1/2pi) (1/2 pi i) oint R(zeta) dk2, sheet = root inside |z1|<1 at k2c+rho (decided at s=+i small)"""
    w=mp.exp(1j*s)
    # decide sheet at k2c+rho with s0 = i*1e-6
    w0=mp.exp(-mpf('1e-7'))
    _,z0,_=residue_mat(C,w0,k2c+rho,lambda a,b: a if abs(a)<abs(b) else b)
    tot=mp.matrix(4,4); prev=z0
    for n in range(N):
        e=mp.expj(2*mp.pi*n/N); k=k2c+rho*e
        R,z,_=residue_mat(C,w,k,lambda a,b: a if abs(a-prev)<abs(b-prev) else b)
        prev=z; tot+=R*(rho*e/N)          # (1/2 pi i) oint f dk = mean of f*(k-k2c)
    return tot*(-1/(2*mp.pi))
def newton_crit(C,k,it=60):
    """critical point near k: returns k, omega, u (norm 1)"""
    k=mp.matrix(k); lam=mpf(0)
    u=None
    for _ in range(it):
        U=Dk(k[0],k[1])*C
        # eigenvector with eigenvalue near exp(-i lam): inverse iteration
        x=mp.matrix([1,mpf('0.3')+0.2j,0.7-0.1j,-0.4+0.5j]) if u is None else u
        for _ in range(3):
            sh=(H(x)*U*x)[0]/(H(x)*x)[0] if u is not None else mp.expj(-lam)
            A=U-(sh+mpf(10)**-45)*mp.eye(4)
            x=mp.lu_solve(A,x); x=x/mp.norm(x)
        for _ in range(3):
            sh=(H(x)*U*x)[0]; A=U-(sh+mpf(10)**-50)*mp.eye(4); x=mp.lu_solve(A,x); x=x/mp.norm(x)
        u=x; ev=(H(u)*U*u)[0]; om=-mp.arg(ev)
        Un=mp.eye(4)-U/ev; P=mp.eye(4)-u*H(u); Ai=(Un+u*H(u))**-1
        du=[P*(Ai*(P*(Z*u*1j))) for Z in (Z1,Z2)]
        g=mp.matrix([-(H(u)*Z*u)[0].real for Z in (Z1,Z2)])
        Hs=mp.matrix(2,2)
        for al,Z in enumerate((Z1,Z2)):
            for be in range(2): Hs[al,be]=-2*mp.re((H(du[be])*Z*u)[0])
        st=mp.lu_solve(Hs,-g); k=k+st
        if mp.norm(st)<mpf(10)**-52: break
    return k,om,u,Hs
def data_84(K,v0,C):
    """formulas of 8.4 (a=b=1): returns u1,u2,delta_*,d1,d2, functions for F^# a_j F and F^# a_j (second/first order), given F"""
    u1=mp.matrix([1,1,1,1]); bb=mp.matrix([0,0,1,-1])
    f,_,_,_=fbasis(1,1); Kop=f*K*H(f)                       # K extended by 0 to u1
    # u(v): (1-C)u=2i b, kernel u1 ; (1+C)u on u1-perp = -iK(1-C)u = 2 K b ; so u = (1/2)[(1-C)u+(1+C)u] = i b + K b + c u1 ; c fixed by D(0,k2)C u=u
    base=1j*bb+Kop*bb
    # at kappa=(0,k2), cot(k2/2)=v : x_N = -i v eta_N with x=(1+C)u, eta=(1-C)u=2i b -> x_N = 2v ; x = 2Kb + 2c u1 -> c = v-(K b)_N
    c=v0-(Kop*bb)[2]
    u2=base+c*u1
    return u1,u2,bb,Kop
def run(K,v0,name):
    C=coin_from_K(1,1,K); k2=2*mp.acot(v0)
    u1,u2,bb,Kop=data_84(K,v0,C)
    U=Dk(0,k2)*C
    print(name,' residual of u2 at x2: %s, balance %s, (1-C)u2-2ib: %s'%(mp.nstr(mp.norm(U*u2-u2),3),mp.nstr(abs((H(u2)*Z1*u2)[0])+abs((H(u2)*Z2*u2)[0]),3),mp.nstr(mp.norm(u2-C*u2-2j*bb),3)))
    ds=2*mp.re(u2[1]-u2[0]); n2=mp.re((H(u2)*u2)[0])
    d1=-1/(mp.pi*abs(ds)); d2=-1/(mp.pi*abs(ds)*(1+v0**2)); sg=mp.sign(ds); s1,s2=sg,-sg
    # (1.5) check
    for kk,uu,dd in ((( 0,0),u1,d1),((0,k2),u2,d2)):
        u,Hs,du,res,bal=crit_data(C,kk); det=mp.det(Hs); print('    d: 8.4 %s   (1.5) %s'%(mp.nstr(dd,15),mp.nstr(-1/(2*mp.pi*mp.sqrt(-det)*mp.re((H(uu)*uu)[0])),15)))
    # frame at t=0
    V=mp.matrix(4,2)
    for i in range(4): V[i,0]=u1[i]; V[i,1]=u2[i]
    def Fof(V,ref=None):
        P=mp.eye(4)-V*(H(V)*V)**-1*H(V)
        if ref is None:
            cols=[]
            for j in range(4):
                v=P[:,j]
                for c in cols: v=v-c*(H(c)*v)[0]
                if mp.norm(v)>0.1 and len(cols)<2: cols.append(v/mp.norm(v))
            F=mp.matrix(4,2)
            for i in range(4): F[i,0]=cols[0][i]; F[i,1]=cols[1][i]
            return F
        X=P*ref; S=H(X)*X; # inverse square root of a 2x2 matrix close to 1
        E=S-mp.eye(2); 
        return X*(mp.eye(2)-E/2+E*E*mpf(3)/8)
    F=Fof(V); PF=F*H(F)
    # formulas of 8.4
    uv=lambda tau: u2+tau*u1
    def h12(u):
        uE,uW=u[0],u[1]; return mp.matrix([uE,-uW,-(uE-uW)/2,-(uE-uW)/2]),mp.matrix([uE,uW,-(uE+uW)/2,-(uE+uW)/2])
    KI=lambda x: Kop*x+1j*(x-u1*(H(u1)*x)[0]/4)
    def nrm2(v): # |u(v)|^2 as polynomial in tau (real tau)
        return lambda tau: n2+2*tau*mp.re((H(u1)*u2)[0])+4*tau**2
    def nrm_c(tau): return n2+tau*((H(u1)*u2)[0]+(H(u2)*u1)[0])+4*tau**2
    def q_and_qs(tau,s,t,FF):
        """F^# q and (F^# q)^# as holomorphic functions of tau (real parameters s,t)"""
        def q(tau):
            u=uv(tau); k1=(s*nrm_c(tau)-t*n2)/(ds*tau); a,b=h12(u)
            return H(FF)*(KI(a)*(k1/2)+KI(b)*(s/2)-bb*(t*n2/4))
        return q(tau),H(q(mp.conj(tau)))
    def res(func,which,N=160):
        # residue at v=v0 (tau=0) or v=infinity of func(tau) dv/((1+v^2) tau)
        tot=None
        r=mpf('0.2') if which==2 else mpf(40)
        for n in range(N):
            e=mp.expj(2*mp.pi*(n+mpf('0.5'))/N); tau=r*e; v=v0+tau
            val=func(tau)*(tau/((1+v*v)*tau)/N)
            tot=val if tot is None else tot+val
        return tot if which==2 else -tot       # residue at infinity = - (1/2 pi i) oint over a large circle
    def form_FaF(j,s,t):
        sj={1:s1,2:s2}[j]
        f=lambda tau: (lambda ab: ab[0]*ab[1])(q_and_qs(tau,s,t,F))
        return res(f,j)*(sj/(mp.pi*ds))
    def form_Fa(j,s,t):
        sj={1:s1,2:s2}[j]
        f=lambda tau: q_and_qs(tau,s,t,F)[0]*H(uv(mp.conj(tau)))
        return res(f,j)*(sj/(mp.pi*ds))
    # true data
    t=mpf(10)**-14
    f,_,_,_=fbasis(1,1); Kt=K.copy(); b3=H(f)*bb; Kt=K-(b3*H(b3))*(t*n2/8); Ct=coin_from_K(1,1,Kt)
    kk,om,ut,Hs=newton_crit(Ct,[mpf(0),k2]); print('    omega_2(t)/t =',mp.nstr(om/t,12),'  kappa shift',mp.nstr(kk[0]/t,6),mp.nstr((kk[1]-k2)/t,6))
    Vt=mp.matrix(4,2)
    ph=(H(ut)*u2)[0]; ut=ut*ph/abs(ph)*mp.norm(u2)
    for i in range(4): Vt[i,0]=u1[i]; Vt[i,1]=ut[i]
    Ft=Fof(Vt,F)
    for xi in (mpf('0.3'),mpf('0.8'),mpf('-0.7')):
        s=t*xi
        for j,kc,omj in ((1,mpf(0),mpf(0)),(2,k2,om)):
            a=a_of(Ct,s,kc)
            A=H(Ft)*a*Ft; B=H(Ft)*a
            fA=form_FaF(j,xi,mpf(1)); fB=form_Fa(j,xi,mpf(1))
            print('    xi=%5s j=%d : |F^#a_jF|/t^2=%s  err vs 8.4: %s ;  |F^#a_j|/t=%s err vs 8.4: %s'%(mp.nstr(xi,3),j,mp.nstr(mp.mnorm(A,'f')/t**2,8),mp.nstr(mp.mnorm(A/t**2-fA,'f'),3),mp.nstr(mp.mnorm(B,'f')/t,8),mp.nstr(mp.mnorm(B/t-fB,'f'),3)))
    return
r2=mp.sqrt(2)
if __name__=="__main__":
    for nm,cp in (('C+',mpf(5)/8),('C-',-mpf(5)/8)):
        K=coin_C0(mpf(1),mpc_(1,mpf(1)/2),mpf(1)/3,mpc_(mpf(3)/20,mpf(7)/10)/(2*r2),mpc_(-mpf(1)/6,1)/(2*r2),(1-16*cp)/20)
        run(K,mpf(1)/3,nm)
