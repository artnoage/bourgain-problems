# Finite-gap test of the steps of Part 10A (general branch points e_0<...<e_{2N}):
#  (1) D^2H*(h,h) = 48 sum rho_k vdot(mu_k)^2  against finite differences (isoperiodic flow),
#  (2) rho_k<0 and the identity  -rho_k sigma_k(G_k) = int (l-mu_k)^2 [1+sum_{j!=k} (-rho_j)/((l-mu_j)(mu_k-mu_j))] dsigma_k,
#  (3) B_k = |R(mu_k)|/(|rho_k|P'(mu_k)^2) <= 2 exp(4 s_k) (l_k^+-l_0)^{3/2}/(l_k^- - l_0)^{1/2}, s_k = 1/2 sum_{j!=k} gamma_j/dist(G_j,G_k),
#  (4) partial fractions + Cauchy-Schwarz: |f|^2 <= (1/12)(-D^2H*) sum B_k/|l-mu_k|^2, f = 2 p_h/P,
#  (5) h_n = (i/pi) contour integral of f w'.
import mpmath as mp, random, importlib.util, io, contextlib
mp.mp.dps=30
src=open('hess.py').read().split("random.seed(5)")[0]
exec(src)
random.seed(11)
def mk(N):
    while True:
        pts=sorted(random.uniform(0,2.5*N) for _ in range(2*N+1))
        if min(pts[i+1]-pts[i] for i in range(2*N))>0.05: return [mp.mpf(x) for x in pts]
def pvec(e,N,P,h):
    s=vdotsign(e,N,P); A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
        b[k-1]=mp.pi/2*h[k-1]*s[k-1]
    c=mp.lu_solve(A,b); return [c[d] for d in range(N-1,-1,-1)]
def gapmean(fun,e,k,M=80):   # int over gap k of fun(l)/sqrt|R| dl
    a,b=e[2*k-1],e[2*k]; s=mp.mpf(0)
    for j in range(M):
        x=(a+b)/2+(b-a)/2*mp.cos(mp.pi*(2*j+1)/(2*M)); r=mp.mpf(1)
        for i,ei in enumerate(e):
            if i not in (2*k-1,2*k): r*=abs(x-ei)
        s+=fun(x)/mp.sqrt(r)
    return s*mp.pi/M
def sqrtR(e,N,x):  # analytic off gaps and (-oo,e0], ~ x^{N+1/2}
    r=mp.sqrt(x-e[0])
    for k in range(1,N+1):
        a,b=e[2*k-1],e[2*k]; c=(a+b)/2; d=(b-a)/2
        r*=(x-c)*mp.sqrt(1-(d/(x-c))**2)
    return r
def flow(e,N,h,t,n):
    e=list(e); dt=t/n
    def f(e):
        P=solveP(e,N); p=pvec(e,N,P,h); return [-2*polyval(p,x)/polyval(P,x) for x in e]
    for _ in range(n):
        k1=f(e);k2=f([a+dt/2*b for a,b in zip(e,k1)]);k3=f([a+dt/2*b for a,b in zip(e,k2)]);k4=f([a+dt*b for a,b in zip(e,k3)])
        e=[a+dt/6*(x1+2*x2+2*x3+x4) for a,x1,x2,x3,x4 in zip(e,k1,k2,k3,k4)]
    return e
for N in (1,2,3,4,5):
  for trial in range(3):
    e=mk(N); P,Q,w,E=data(e,N); mu=roots(P); dP=[P[i]*(N-i) for i in range(N)]
    h=[mp.mpf(random.uniform(-1,1)) for _ in range(N)]; p=pvec(e,N,P,h)
    rho=[polyval(Q,m)/polyval(dP,m) for m in mu]
    v2=[polyval(p,m)**2/abs(Rval(e,m)) for m in mu]
    form=48*sum(r*v for r,v in zip(rho,v2))
    t=mp.mpf('1e-4'); ep=flow(e,N,h,t,2); em=flow(e,N,h,-t,2); Ep=data(ep,N)[3]; Em=data(em,N)[3]
    fd=8*sum(h[k]*(Ep[k]-Em[k])/(2*t) for k in range(N))
    # (2)
    err2=0; ok2=all(r<0 for r in rho); lowr=mp.inf
    for k in range(1,N+1):
        m=mu[k-1]; Pk=lambda x: abs(mp.fprod([x-mu[j] for j in range(N) if j!=k-1]))
        sig=gapmean(Pk,e,k); var=gapmean(lambda x: Pk(x)*(x-m)**2,e,k)
        rhs=gapmean(lambda x: Pk(x)*(x-m)**2*(1+sum(-rho[j]/((x-mu[j])*(m-mu[j])) for j in range(N) if j!=k-1)),e,k)
        err2=max(err2,abs(-rho[k-1]*sig-rhs)/abs(rhs)); lowr=min(lowr,-rho[k-1]/(var/sig))
    # (3)
    B=[abs(Rval(e,mu[k]))/(abs(rho[k])*polyval(dP,mu[k])**2) for k in range(N)]; rat=0
    for k in range(1,N+1):
        s=0
        for j in range(1,N+1):
            if j!=k:
                d=e[2*k-1]-e[2*j] if j<k else e[2*j-1]-e[2*k]; s+=(e[2*j]-e[2*j-1])/d/2
        bound=2*mp.exp(4*s)*(e[2*k]-e[0])**1.5/mp.sqrt(e[2*k-1]-e[0]); rat=max(rat,B[k-1]/bound)
    # (4),(5)
    r4=0
    for _ in range(20):
        x=mp.mpc(random.uniform(-3,2.5*N+3),random.uniform(-2,2)); f=2*polyval(p,x)/polyval(P,x)
        r4=max(r4,abs(f)**2/(-form/12*sum(b/abs(x-m)**2 for b,m in zip(B,mu))))
    err5=0
    for k in range(1,N+1):
        a,b=e[2*k-1],e[2*k]; lo=(e[2*k-2]+a)/2; hi=(b+e[2*k+1])/2 if k<N else b+1; c=(lo+hi)/2; rad=(hi-lo)/2; M=400; s=0
        for j in range(M):
            x=c+rad*mp.expjpi(2*mp.mpf(j)/M); dx=rad*mp.expjpi(2*mp.mpf(j)/M)*2j*mp.pi/M
            s+=2*polyval(p,x)/polyval(P,x)*polyval(P,x)/(2*sqrtR(e,N,x))*dx
        err5=max(err5,abs(1j/mp.pi*s-h[k-1]))
    print(N,trial,'(1) rel.err',mp.nstr(abs(form-fd)/abs(fd),3),'(2) rho<0',ok2,'identity',mp.nstr(err2,3),'min |rho|/var',mp.nstr(lowr,4),'(3) B/bound',mp.nstr(rat,3),'(4) max ratio',mp.nstr(r4,3),'(5)',mp.nstr(err5,3))
