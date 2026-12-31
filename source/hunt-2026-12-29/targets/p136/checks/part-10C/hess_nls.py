# Defocusing NLS, finite-gap test of  D^2 H(h,h) = 4 (sum h)^2 + 16 sum_k rho_k p(mu_k)^2/|R(mu_k)|,  dH/dI_k = 4 e_k
# branch points e_0<...<e_{2N-1}, gaps (e_{2k-2},e_{2k-1}); w' = P/sqrt R, E' = 2Q/sqrt R, w = lambda+O(1/lambda), E = lambda^2+O(1/lambda)
import mpmath as mp, random
mp.mp.dps=30
def seg(poly,e,i,j,M=70):   # int over (e_i,e_j) of poly/sqrt|R|, Gauss-Chebyshev
    a,b=e[i],e[j]; s=mp.mpf(0)
    for m in range(M):
        x=(a+b)/2+(b-a)/2*mp.cos(mp.pi*(2*m+1)/(2*M)); r=mp.mpf(1)
        for l,el in enumerate(e):
            if l not in (i,j): r*=abs(x-el)
        s+=mp.polyval(poly,x)/mp.sqrt(r)
    return s*mp.pi/M
gap=lambda poly,e,k: seg(poly,e,2*k-2,2*k-1)
band=lambda poly,e,k: seg(poly,e,2*k-1,2*k)      # between gap k and gap k+1
mono=lambda d:[mp.mpf(1)]+[mp.mpf(0)]*d
def solve(e,N,lead):   # lead: list of (coef,degree); returns lower coefficients (degree N-1..0) such that all gap integrals vanish
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gap(mono(d),e,k)
        b[k-1]=-sum(c*gap(mono(d),e,k) for c,d in lead)
    c=mp.lu_solve(A,b); return [c[d] for d in range(N-1,-1,-1)]
def Rv(e,x):
    r=mp.mpf(1)
    for ei in e: r*=(x-ei)
    return r
def data(e,N):
    s=sum(e); P=[mp.mpf(1)]+solve(e,N,[(1,N)]); Q=[mp.mpf(1),-s/2]+solve(e,N,[(1,N+1),(-s/2,N)])
    b=e[-1]
    # values at the last branch point: w(b)=b-int_b^oo (w'-1), E(b)=b^2-int_b^oo(E'-2 lambda); substitution lambda=b+t^2/(1-t)^2... use mp.quad with lambda=b+y^2
    # lambda=b-1+1/(1-y^2), 0<y<1: smooth integrands
    red=lambda x: mp.sqrt(mp.fprod(x-ei for ei in e[:-1]))
    def fw(y):
        u=1-y*y; x=b-1+1/u; S=red(x)*y/mp.sqrt(u)       # sqrt(x-b)=y/sqrt(u)
        return (mp.polyval(P,x)-S)/S*2*y/u**2
    def fE(y):
        u=1-y*y; x=b-1+1/u; S=red(x)*y/mp.sqrt(u)
        return (2*mp.polyval(Q,x)-2*x*S)/S*2*y/u**2
    nodes=GL
    wb=b-sum(wt*fw(y) for y,wt in nodes); Eb=b*b-sum(wt*fE(y) for y,wt in nodes)
    w=[None]*N;E=[None]*N; w[N-1]=wb;E[N-1]=Eb
    for k in range(N-1,0,-1):
        sg=(-1)**(N-k)
        w[k-1]=w[k]-sg*band(P,e,k); E[k-1]=E[k]-2*sg*band(Q,e,k)
    return P,Q,w,E
def pvec(e,N,P,h):
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        x=e[2*k-2]+(e[2*k-1]-e[2*k-2])*mp.mpf('1e-6'); s=mp.sign(mp.polyval(P,x))
        for d in range(N): A[k-1,d]=gap(mono(d),e,k)
        b[k-1]=mp.pi/2*h[k-1]*s
    c=mp.lu_solve(A,b); return [c[d] for d in range(N-1,-1,-1)]
def action(e,N,P,k):
    x=e[2*k-2]+(e[2*k-1]-e[2*k-2])*mp.mpf('1e-6'); s=mp.sign(mp.polyval(P,x))
    return -2/mp.pi*s*gap(P+[mp.mpf(0)],e,k)
import numpy as np
def gl(n):
    out=[]
    xs,_=np.polynomial.legendre.leggauss(n)
    for x0 in xs:
        x=mp.mpf(float(x0))
        for _ in range(4):
            p0,p1=mp.mpf(1),x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); x=x-p1/dp
        out.append(((x+1)/2,1/((1-x*x)*dp*dp)))
    return out
GL=gl(60)
random.seed(3)
for N in (1,2,3,4):
  for trial in range(2):
    e=[mp.mpf(i)*mp.mpf('0.9')-N+mp.mpf(random.uniform(-0.33,0.33)) for i in range(2*N)]
    h=[mp.mpf(random.uniform(-1,1)) for _ in range(N)]
    P,Q,w,E=data(e,N); p=pvec(e,N,P,h)
    mu=[mp.re(x) for x in mp.polyroots(P,maxsteps=500,extraprec=200)]; dP=[P[i]*(N-i) for i in range(N)]
    rho=[mp.polyval(Q,m)/mp.polyval(dP,m) for m in mu]
    form=4*sum(h)**2+16*sum(r*mp.polyval(p,m)**2/abs(Rv(e,m)) for r,m in zip(rho,mu))
    def flow(e,t,n=2):
        f=lambda e:(lambda P:(lambda p:[-mp.polyval(p,x)/mp.polyval(P,x) for x in e])(pvec(e,N,P,h)))([mp.mpf(1)]+solve(e,N,[(1,N)]))
        dt=t/n
        for _ in range(n):
            k1=f(e);k2=f([a+dt/2*b for a,b in zip(e,k1)]);k3=f([a+dt/2*b for a,b in zip(e,k2)]);k4=f([a+dt*b for a,b in zip(e,k3)])
            e=[a+dt/6*(x1+2*x2+2*x3+x4) for a,x1,x2,x3,x4 in zip(e,k1,k2,k3,k4)]
        return e
    t=mp.mpf('1e-4'); ep=flow(e,t); em=flow(e,-t); Pp,Qp,wp,Ep=data(ep,N); Pm,Qm,wm,Em=data(em,N)
    fd=4*sum(h[k]*(Ep[k]-Em[k])/(2*t) for k in range(N))
    dI=max(abs((action(ep,N,Pp,k)-action(em,N,Pm,k))/(2*t)-h[k-1]) for k in range(1,N+1))
    print(N,trial,'formula',mp.nstr(form,12),'finite diff',mp.nstr(fd,12),'| dw',mp.nstr(max(abs(a-b) for a,b in zip(wp,wm)),3),'| dI-h',mp.nstr(dI,3),'| rho<0',all(r<0 for r in rho),flush=True)
