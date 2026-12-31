# Finite-gap test of: D^2 H(h,h) = -48 sum_k Q(mu_k) p_h(mu_k)^2 / (P'(mu_k) R(mu_k)),  omega_n = 8 E(gap n)
# and of the interlacing of the zeros of P and Q.  General branch points e_0<...<e_2N (isoperiodic flow de_i = -2 p_h(e_i)/P(e_i)).
import mpmath as mp, random
mp.mp.dps=30
def polyval(c,x):   # c highest first
    return mp.polyval(c,x)
def gapint(poly,e,k):   # int over gap k (e_{2k-1},e_{2k}) of poly/sqrt|R| dlambda, k=1..N, by Gauss-Chebyshev
    a,b=e[2*k-1],e[2*k]; M=60; s=mp.mpf(0)
    for j in range(M):
        x=(a+b)/2+(b-a)/2*mp.cos(mp.pi*(2*j+1)/(2*M))
        r=mp.mpf(1)
        for i,ei in enumerate(e):
            if i not in (2*k-1,2*k): r*=abs(x-ei)
        s+=polyval(poly,x)/mp.sqrt(r)
    return s*mp.pi/M
def bandint(poly,e,k):  # int over band k (e_{2k-2},e_{2k-1})
    a,b=e[2*k-2],e[2*k-1]; M=60; s=mp.mpf(0)
    for j in range(M):
        x=(a+b)/2+(b-a)/2*mp.cos(mp.pi*(2*j+1)/(2*M))
        r=mp.mpf(1)
        for i,ei in enumerate(e):
            if i not in (2*k-2,2*k-1): r*=abs(x-ei)
        s+=polyval(poly,x)/mp.sqrt(r)
    return s*mp.pi/M
def mono(d): return [mp.mpf(1)]+[mp.mpf(0)]*d
def solveP(e,N):
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
        b[k-1]=-gapint(mono(N),e,k)
    c=mp.lu_solve(A,b); return [mp.mpf(1)]+[c[d] for d in range(N-1,-1,-1)]
def solveQ(e,N):
    # Q monic of degree N+1; coefficient of lambda^N such that E = lambda^{3/2}+O(lambda^{-1/2}): 3/2 Q/sqrt R = 3/2 lambda^{1/2}(1+0/lambda+..)
    q1=-sum(e)/2
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
        b[k-1]=-(gapint(mono(N+1),e,k)+q1*gapint(mono(N),e,k))
    c=mp.lu_solve(A,b); return [mp.mpf(1),q1]+[c[d] for d in range(N-1,-1,-1)]
def data(e,N):
    P=solveP(e,N); Q=solveQ(e,N)
    # signs on the bands: w' >0 on every band with w'=|P|/(2 sqrt|R|); the sign of 1/sqrt R alternates: P has one zero in every gap.
    w=[];E=[];sw=mp.mpf(0);sE=mp.mpf(0)
    for k in range(1,N+1):
        sg=(-1)**(N-k+1)
        sw+=sg*bandint(P,e,k)/2; sE+=sg*bandint(Q,e,k)*mp.mpf(3)/2
        w.append(sw);E.append(sE)
    return P,Q,w,E
def roots(c): return sorted([mp.re(x) for x in mp.polyroots(c,maxsteps=500,extraprec=200)])
def Rval(e,x):
    r=mp.mpf(1)
    for ei in e: r*=(x-ei)
    return r
def ph(e,N,h):   # p_h with int_gap vdot dlambda = pi/2 h_n;  vdot = +- p_h/sqrt|R| ; sign (-1)^(N-n) s.t. v>0
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
        b[k-1]=mp.pi/2*h[k-1]*SG(N,k)
    c=mp.lu_solve(A,b); return [c[d] for d in range(N-1,-1,-1)]
def SG(N,k): return SGN*(-1)**(N-k)
def vdotsign(e,N,P):  # v' = s*P/(2 sqrt|R|) must be >0 just right of the left end of gap k
    out=[]
    for k in range(1,N+1):
        x=e[2*k-1]+(e[2*k]-e[2*k-1])*mp.mpf('1e-6'); out.append(int(mp.sign(polyval(P,x))))
    return out
def action(e,N,P,k):  # I_k = 2/pi int v dlambda = -2/pi int v'(lambda) lambda
    s=vdotsign(e,N,P)[k-1]
    return -2/mp.pi*s*gapint(P+[mp.mpf(0)],e,k)/2
random.seed(5)
for N in (1,2,3,4):
  for trial in range(3):
    pts=sorted(random.uniform(0,10) for _ in range(2*N+1)); e=[mp.mpf(x) for x in pts]
    if min(e[i+1]-e[i] for i in range(2*N))<0.15: 
        e=[mp.mpf(i)+mp.mpf(random.uniform(-0.3,0.3)) for i in range(2*N+1)]
    P,Q,w,E=data(e,N); sg=vdotsign(e,N,P)
    h=[mp.mpf(random.uniform(-1,1)) for _ in range(N)]
    # p_h: vdot = s_k * p_h/ sqrt|R| with the same sign convention as v' = s_k P/(2 sqrt|R|)
    A=mp.matrix(N,N); b=mp.matrix(N,1)
    for k in range(1,N+1):
        for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
        b[k-1]=mp.pi/2*h[k-1]*sg[k-1]
    c=mp.lu_solve(A,b); p=[c[d] for d in range(N-1,-1,-1)]
    mu=roots(P); nu=roots(Q); dP=[P[i]*(N-i) for i in range(N)]
    form=-48*sum(polyval(Q,m)*polyval(p,m)**2/(polyval(dP,m)*Rval(e,m)) for m in mu)
    # flow
    def flow(e,t,n=20):
        e=list(e); dt=t/n
        def f(e):
            P=solveP(e,N); s=vdotsign(e,N,P); A=mp.matrix(N,N); b=mp.matrix(N,1)
            for k in range(1,N+1):
                for d in range(N): A[k-1,d]=gapint(mono(d),e,k)
                b[k-1]=mp.pi/2*h[k-1]*s[k-1]
            c=mp.lu_solve(A,b); p=[c[d] for d in range(N-1,-1,-1)]
            return [-2*polyval(p,x)/polyval(P,x) for x in e]
        for _ in range(n):
            k1=f(e);k2=f([a+dt/2*b for a,b in zip(e,k1)]);k3=f([a+dt/2*b for a,b in zip(e,k2)]);k4=f([a+dt*b for a,b in zip(e,k3)])
            e=[a+dt/6*(x1+2*x2+2*x3+x4) for a,x1,x2,x3,x4 in zip(e,k1,k2,k3,k4)]
        return e
    t=mp.mpf('1e-4'); ep=flow(e,t,2); em=flow(e,-t,2)
    Pp,Qp,wp,Ep=data(ep,N); Pm,Qm,wm,Em=data(em,N)
    fd=8*sum(h[k]*(Ep[k]-Em[k])/(2*t) for k in range(N))
    dI=[(action(ep,N,Pp,k)-action(em,N,Pm,k))/(2*t)-h[k-1] for k in range(1,N+1)]
    inter=all(nu[i]<mu[i]<nu[i+1] for i in range(N))
    rho=[polyval(Q,m)/polyval(dP,m) for m in mu]
    print(N,trial,'formula',mp.nstr(form,14),'finite difference',mp.nstr(fd,14),'| w const',mp.nstr(max(abs(a-b) for a,b in zip(wp,wm)),3),'| dI-h',mp.nstr(max(abs(x) for x in dI),3),'| interlacing',inter,'| rho<0',all(r<0 for r in rho))
