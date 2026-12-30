# Remark (1) in 1.3 and (1.8), (1.9): explicit solutions, tau=+-1, direct check on a finite box (interior equations)
import numpy as np
rng=np.random.default_rng(1)
N=12
def make_v(sym=None, cr=0.0):
    K=4; a=rng.normal(size=K+1); b=rng.normal(size=K+1)
    if sym=='refl':
        return lambda x: sum(a[k]*np.cos(2*np.pi*k*(x-cr/2)) for k in range(K+1))
    return lambda x: sum(a[k]*np.cos(2*np.pi*k*x)+b[k]*np.sin(2*np.pi*k*x) for k in range(K+1))
om=(np.sqrt(5)-1)/2
def apply_H(v1,v2,th,U,psi,n):
    # n=(n1,n2), psi a function on Z^2
    n1,n2=n
    return psi(n1+1,n2)+psi(n1-1,n2)+psi(n1,n2+1)+psi(n1,n2-1)+(v1(th[0]+n1*om)+v2(th[1]+n2*om)+U(n1,n2))*psi(n1,n2)
def test(tau,sym,which,p):
    cr=0.37; v=make_v('refl' if sym else None,cr)
    c=0.2345; E0=0.777
    v1=v; v2=lambda x: E0-v(tau*x+c)
    u=lambda d: 0.3*np.exp(-abs(d))*np.cos(d+0.3)
    th1=0.123456
    if which=='A':   # tau=+1, theta2-theta1+c-p om in Z
        assert tau==1
        th2=th1-c+p*om+3
        U=lambda n1,n2: u(n1-n2)
        K=lambda n1,n2: 1.0 if n1-n2==p else 0.0     # psi for K-operator
        lam=u(p)
    if which=='B':   # refl symmetric, tau=-1: vartheta1+vartheta2-c_r+p om in Z
        assert tau==-1 and sym
        # vartheta1=th1, vartheta2=-th2+c
        th2=c-(cr-p*om-th1+2)
        U=lambda n1,n2: u(n1-n2)
        K=lambda n1,n2: 1.0 if n1+n2==p else 0.0
        lam=u(p)
    if which=='C':   # tau=-1, U=0, vartheta1-vartheta2+p om in Z
        assert tau==-1
        th2=c-(th1+p*om+1)
        U=lambda n1,n2: 0.0
        K=lambda n1,n2: 1.0 if n1-n2==p else 0.0
        lam=0.0
    # (V psi)(n1,n2)=(-1)^{n2} psi(n1,tau n2) ; V^2=1 ; H-E0 = V K V^{-1}: solution of H is V^{-1}psi=V psi
    psi=lambda n1,n2: (-1.0)**(n2%2)*K(n1,tau*n2)
    err=0
    for n1 in range(-N,N+1):
        for n2 in range(-N,N+1):
            err=max(err,abs(apply_H(v1,v2,(th1,th2),U,psi,(n1,n2))-(E0+lam)*psi(n1,n2)))
    return err
for p in (0,1,-3,5):
    print('p',p,'A tau=+1 nonsym',test(1,False,'A',p),' B tau=-1 refl',test(-1,True,'B',p),' C tau=-1 nonsym U=0',test(-1,False,'C',p))
# (1.8): random psi
def test18(tau):
    v=make_v(); c=0.31; E0=-0.4
    v1=v; v2=lambda x: E0-v(tau*x+c)
    th=(0.1,0.7)
    Um=rng.normal(size=(4*N+1,4*N+1)); U=lambda a,b: Um[a+2*N,b+2*N]
    P=rng.normal(size=(4*N+1,4*N+1)); psi=lambda a,b: P[a+2*N,b+2*N]
    # V(H-E0)V^-1 psi at n
    Vpsi=lambda a,b: (-1.0)**(b%2)*psi(a,tau*b)
    err=0
    for n1 in range(-N,N+1):
        for n2 in range(-N,N+1):
            lhs=(-1.0)**(n2%2)*(apply_H(v1,v2,th,U,Vpsi,(n1,tau*n2))-E0*Vpsi(n1,tau*n2))
            vt=(th[0],tau*th[1]+c)
            rhs=psi(n1+1,n2)+psi(n1-1,n2)+v(vt[0]+n1*om)*psi(n1,n2)-(psi(n1,n2+1)+psi(n1,n2-1)+v(vt[1]+n2*om)*psi(n1,n2))+U(n1,tau*n2)*psi(n1,n2)
            err=max(err,abs(lhs-rhs))
    return err
print('(1.8) tau=1',test18(1),'tau=-1',test18(-1))
