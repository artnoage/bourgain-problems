"""4.2 'Submersions' on real coins.  Coins are built from the normal form 3.1 (a,T).  delta, resp. (u,v), of C exp(ihH) are read off from the critical values near m (no unfolding theory used)
and compared with h*2Re<psi,H phi>, resp. h*(2Re<chi,H phi>+<psi,H psi>-|psi|^2<phi,H phi>) and h*2Re<psi,H phi>."""
import mpmath as mp, random, sys
mp.mp.dps=60
def rnd(): return mp.mpf(random.uniform(-1,1))
def coin(a,T):
    b=mp.sqrt(1-a*a); r=1/mp.sqrt(2)
    phi=mp.matrix([a*r,a*r,b*r,b*r]); Q=mp.matrix(4,3)
    for i,x in enumerate([r,-r,0,0]): Q[i,0]=x
    for i,x in enumerate([0,0,r,-r]): Q[i,1]=x
    for i,x in enumerate([b*r,b*r,-a*r,-a*r]): Q[i,2]=x
    V=(T+mp.mpc(0,1)*mp.eye(3))*((T-mp.mpc(0,1)*mp.eye(3))**-1)
    return phi*phi.H+Q*V*Q.H,phi,b
def D(k): return mp.diag([mp.expj(k[0]),mp.expj(-k[0]),mp.expj(k[1]),mp.expj(-k[1])])
SG=((1,-1,0,0),(0,0,1,-1))
def eig(C,phi,k,om=0):
    """phase om near om0 and eigenvector with <phi,Phi>=1 of D(k)C; k may be complex (Newton)"""
    U=D(k)*C; Phi=phi.copy(); om=mp.mpc(om); I=mp.mpc(0,1)
    for _ in range(60):
        l=mp.expj(om); A=mp.matrix(5,5); r=mp.matrix(5,1); UP=U*Phi
        for i in range(4):
            for j in range(4): A[i,j]=U[i,j]-(l if i==j else 0)
            A[i,4]=-I*l*Phi[i]; r[i]=-(UP[i]-l*Phi[i]); A[4,i]=mp.conj(phi[i])
        A[4,4]=0; r[4]=1-sum(mp.conj(phi[i])*Phi[i] for i in range(4))
        x=mp.lu_solve(A,r)
        for i in range(4): Phi[i]+=x[i]
        om+=x[4]
        if mp.norm(x)<mp.mpf(10)**-55: break
    return om,Phi
def deriv(C,phi,k,om=0):
    """om, gradient d om/dk_i (also for complex k and non-unitary C: left eigenvector)"""
    om,Phi=eig(C,phi,k,om); U=D(k)*C; l=mp.expj(om)
    # left eigenvector: Psi^T (U-l)=0
    A=(U-l*mp.eye(4)).T; B=mp.matrix(5,4); rhs=mp.matrix(5,1)
    for i in range(4):
        for j in range(4): B[i,j]=A[i,j]
        B[4,i]=Phi[i]
    rhs[4]=1
    M=B[1:5,0:4] if False else None
    # least squares by normal equations of the consistent system
    BH=B.H; Psi=mp.lu_solve(BH*B,BH*rhs)
    g=[sum(Psi[i]*SG[c][i]*Phi[i] for i in range(4)) for c in (0,1)]
    return om,Phi,g
def newton_crit(C,phi,k,om=0):
    k=[mp.mpc(k[0]),mp.mpc(k[1])]
    for it in range(40):
        om,Phi,g=deriv(C,phi,k,om); h=mp.mpf(10)**-25; J=mp.matrix(2,2)
        for j in (0,1):
            kp=list(k); kp[j]+=h; km=list(k); km[j]-=h; gp=deriv(C,phi,kp,om)[2]; gm=deriv(C,phi,km,om)[2]
            for i in (0,1): J[i,j]=(gp[i]-gm[i])/(2*h)
        d=mp.lu_solve(J,mp.matrix([-g[0],-g[1]])); k=[k[0]+d[0],k[1]+d[1]]
        if abs(d[0])+abs(d[1])<mp.mpf(10)**-40: break
    return k,deriv(C,phi,k,om)[0]
def herm():
    H=mp.matrix(4,4)
    for i in range(4):
        H[i,i]=rnd()
        for j in range(i): H[i,j]=mp.mpc(rnd(),rnd()); H[j,i]=mp.conj(H[i,j])
    return H
ip=lambda x,y: sum(mp.conj(x[i])*y[i] for i in range(4))
def line(C,phi,n):
    """Taylor data of om and Phi along k=qn by central differences (error O(h^2))"""
    h=mp.mpf(10)**-9; f={j:eig(C,phi,[j*h*n[0],j*h*n[1]]) for j in range(-3,4)}
    w={j:f[j][0].real for j in f}; c1=(w[1]-w[-1])/(2*h); c2=(w[1]-2*w[0]+w[-1])/h**2/2; c3=(w[2]-2*w[1]+2*w[-1]-w[-2])/(2*h**3)/6; c4=(w[2]-4*w[1]+6*w[0]-4*w[-1]+w[-2])/h**4/24
    P1=(8*(f[1][1]-f[-1][1])-(f[2][1]-f[-2][1]))/(12*h); P2=(f[1][1]-2*f[0][1]+f[-1][1])/h**2/2
    return c1,c2,c3,c4,P1,P2
if __name__=='__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1); N=int(sys.argv[2]) if len(sys.argv)>2 else 6
    print('--- A_2: delta from the two critical values')
    for t in range(N):
        a=mp.mpf(random.uniform(0.2,0.95)); v=[mp.mpf(random.uniform(0.4,1.5)),mp.mpf(random.choice([-1,1])*random.uniform(0.4,1.5))]; tau=mp.mpf(random.choice([-1,1])*random.uniform(0.4,1.5)); sg=random.choice([-1,1])
        x=[rnd(),rnd()]; y=[rnd(),rnd()]; T00=2*rnd(); T=mp.matrix(3,3)
        T[0,0]=sg*v[0]**2; T[1,1]=sg*v[1]**2; T[0,1]=mp.mpc(sg*v[0]*v[1],tau); T[1,0]=mp.conj(T[0,1]); T[2,2]=T00
        for i in (0,1): T[i,2]=mp.mpc(x[i],y[i]); T[2,i]=mp.conj(T[i,2])
        C,phi,b=coin(a,T); n=[b*v[1],-a*v[0]]
        # sign of X^2 must be +: transversal second derivative
        c2t=line(C,phi,[n[1],-n[0]])[1]
        if c2t<0: C=C.apply(mp.conj); n=[-n[0],-n[1]]; c2t=line(C,phi,[n[1],-n[0]])[1]
        c1,c2,c3,c4,P1,P2=line(C,phi,n); cub=-c3; s=mp.sign(cub)*abs(cub)**(mp.mpf(1)/3); psi=P1/s; dk=[n[0]/s,n[1]/s]     # Y=s q, om=-Y^3
        H=herm(); pred=2*ip(psi,H*phi).real; h=mp.mpf(10)**-14*mp.sign(pred); Ch=C*mp.expm(mp.mpc(0,1)*h*H); d=h*pred; yc=mp.sqrt(d/3)
        w=[newton_crit(Ch,phi,[e*yc*dk[0],e*yc*dk[1]])[1] for e in (1,-1)]; delta=(3*mp.sqrt(3)*abs((w[0]-w[1]).real)/4)**(mp.mpf(2)/3)
        print('null dir. check c1 %s c2 %s; |psi| %s; imaginary part of the critical values %s; delta/h num %s  formula %s  rel.diff %s'%(mp.nstr(c1,2),mp.nstr(c2,2),mp.nstr(mp.norm(psi),4),mp.nstr(max(abs(z.imag) for z in w),2),mp.nstr(delta/abs(h),12),mp.nstr(abs(pred),12),mp.nstr(abs(delta/abs(h)/abs(pred)-1),2)),flush=True)
    print('--- symmetric A_3^-: (u,v) from the three critical values')
    for t in range(N):
        a=mp.mpf(random.uniform(0.2,0.95)); v=[mp.mpf(random.uniform(0.4,1.5)),mp.mpf(random.choice([-1,1])*random.uniform(0.4,1.5))]; tau=mp.mpf(random.choice([-1,1])*random.uniform(0.4,1.5)); sg=random.choice([-1,1])
        T=mp.matrix(3,3); T[0,0]=sg*v[0]**2; T[1,1]=sg*v[1]**2; T[0,1]=mp.mpc(sg*v[0]*v[1],tau); T[1,0]=mp.conj(T[0,1]); T[2,2]=-sg*mp.mpf(random.uniform(0.3,2))
        C,phi,b=coin(a,T); n=[b*v[1],-a*v[0]]
        if line(C,phi,[n[1],-n[0]])[1]<0: C=C.apply(mp.conj)
        c1,c2,c3,c4,P1,P2=line(C,phi,n); s=(-c4)**(mp.mpf(1)/4); psi=P1/s; chi=P2/s**2; dk=[n[0]/s,n[1]/s]
        Pm=lambda z: mp.matrix([z[1],z[0],z[3],z[2]])
        par=(mp.norm(Pm(psi)+psi)/mp.norm(psi),mp.norm(Pm(chi)-chi)/mp.norm(chi),abs(ip(phi,chi)))
        H=herm(); dv=2*ip(psi,H*phi).real; du=(2*ip(chi,H*phi)+ip(psi,H*psi)-mp.norm(psi)**2*ip(phi,H*phi)).real
        h=mp.mpf(10)**-14; Ch=C*mp.expm(mp.mpc(0,1)*h*H); u0,v0=h*du,h*dv; ys=mp.polyroots([-4,0,2*u0,v0],maxsteps=500,extraprec=200)
        w=[newton_crit(Ch,phi,[yy*dk[0],yy*dk[1]],0)[1] for yy in ys]
        # solve for (c,u,v): c-y^4+u y^2+v y at the critical points = w_i ; Newton with numerical Jacobian, scaled unknowns
        def cv(p):
            c,uu,vv=p; r=[]
            for y0 in ys:
                yy=y0
                for _ in range(60):
                    dd=(-4*yy**3+2*uu*yy+vv)/(-12*yy**2+2*uu); yy-=dd
                    if abs(dd)<mp.mpf(10)**-55: break
                r.append(c-yy**4+uu*yy**2+vv*yy)
            return r
        p=[h*ip(phi,H*phi).real,u0,v0]
        for _ in range(30):
            r=cv(p); J=mp.matrix(3,3)
            for j in range(3):
                e=abs(p[j])*mp.mpf(10)**-20; q=list(p); q[j]+=e; rr=cv(q)
                for i in range(3): J[i,j]=(rr[i]-r[i])/e
            dlt=mp.lu_solve(J,mp.matrix([w[i]-r[i] for i in range(3)])); p=[p[j]+dlt[j] for j in range(3)]
            if max(abs(dlt[j]/p[j]) for j in range(3))<mp.mpf(10)**-25: break
        print('c2 %s c3 %s; parities %s; |chi| %s; v/h num %s formula %s; u/h num %s formula %s; rel.diff v %s u %s'%(mp.nstr(c2,2),mp.nstr(c3,2),[mp.nstr(z,2) for z in par],mp.nstr(mp.norm(chi),4),mp.nstr((p[2]/h).real,10),mp.nstr(dv,10),mp.nstr((p[1]/h).real,8),mp.nstr(du,8),mp.nstr(abs(p[2]/h/dv-1),2),mp.nstr(abs(p[1]/h/du-1),2)),flush=True)
