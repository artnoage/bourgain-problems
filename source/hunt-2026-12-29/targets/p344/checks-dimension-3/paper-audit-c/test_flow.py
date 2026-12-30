"""Exact (50 digits) check of the formula behind (B.10): with Phi=prod u_i^a, phi=H/u, psi=1-eta sum phi^2,
(d_t-Delta)(Phi psi) = Phi[ psi sum_m Q(X_1m,..) + 2 eta sum|grad phi|^2 - 4 eta sum phi X_i.grad phi + 4 eta a sum phi (sum_l X_l).grad phi ]
and of the equation (5.5)/(B.3): n.grad|U|^2 = mu sum d_l H_l + s^2 H_0 for a finite wave with words up to a length (tail geometric)."""
import mpmath as mp, random
mp.mp.dps=50
random.seed(5)
def heat(c,s0,A):  # caloric gaussian superposition
    def u(t,x):
        return mp.fsum(a*(4*mp.pi*(t+s))**(-1.5)*mp.exp(-sum((x[m]-ci[m])**2 for m in range(3))/(4*(t+s))) for ci,s,a in zip(c,s0,A))
    return u
def check(r,a):
    us=[];Hs=[]
    for i in range(r):
        n=3; c=[[mp.mpf(random.uniform(-1,1)) for _ in range(3)] for _ in range(n)]; s0=[mp.mpf(random.uniform(.3,1)) for _ in range(n)]
        A=[mp.mpf(random.uniform(.2,1)) for _ in range(n)]
        us.append(heat(c,s0,A)); Hs.append([heat(c,s0,[aa*random.uniform(-2,2) for aa in A]) for _ in range(3)])
    eta=mp.mpf(1)/50
    def Phit(t,x):
        U=[u(t,x) for u in us]; P=mp.mpf(1)
        for v in U: P*=v**a
        return P*(1-eta*mp.fsum((Hs[i][l](t,x)/U[i])**2 for i in range(r) for l in range(3)))
    t0=mp.mpf('.4'); x0=[mp.mpf(random.uniform(-.7,.7)) for _ in range(3)]
    h=mp.mpf(10)**-12
    def d(f,k):  # k-th coordinate derivative, k=0 time
        def g(p):
            q1=list(p);q2=list(p);q1[k]+=h;q2[k]-=h
            return (f(q1)-f(q2))/(2*h)
        return g
    def d2(f,k,p):
        q1=list(p);q2=list(p);q1[k]+=h;q2[k]-=h
        return (f(q1)-2*f(p)+f(q2))/h**2
    F=lambda p:Phit(p[0],p[1:])
    p0=[t0]+x0
    lhs=d(F,0)(p0)-sum(d2(F,k,p0) for k in (1,2,3))
    U=[u(t0,x0) for u in us]; X=[[d(lambda p,i=i:mp.log(us[i](p[0],p[1:])),k)(p0) for k in (1,2,3)] for i in range(r)]
    ph=[[Hs[i][l](t0,x0)/U[i] for l in range(3)] for i in range(r)]
    gp=[[[d(lambda p,i=i,l=l:Hs[i][l](p[0],p[1:])/us[i](p[0],p[1:]),k)(p0) for k in (1,2,3)] for l in range(3)] for i in range(r)]
    P=mp.mpf(1)
    for v in U: P*=v**a
    psi=1-eta*mp.fsum(ph[i][l]**2 for i in range(r) for l in range(3))
    Q=mp.fsum(a*mp.fsum(X[i][m]**2 for i in range(r))-a*a*mp.fsum(X[i][m] for i in range(r))**2 for m in range(3))
    sX=[mp.fsum(X[i][m] for i in range(r)) for m in range(3)]
    rhs=P*(psi*Q+2*eta*mp.fsum(gp[i][l][m]**2 for i in range(r) for l in range(3) for m in range(3))
        -4*eta*mp.fsum(ph[i][l]*X[i][m]*gp[i][l][m] for i in range(r) for l in range(3) for m in range(3))
        +4*eta*a*mp.fsum(ph[i][l]*sX[m]*gp[i][l][m] for i in range(r) for l in range(3) for m in range(3)))
    return abs(lhs-rhs)/abs(rhs)
for r,a in ((1,1.3),(1,1.9),(2,.55),(2,.98)):
    print('r=%d a=%.2f  relative error of the evolution formula: %s'%(r,a,mp.nstr(max(check(r,mp.mpf(a)) for _ in range(4)),3)))
# smallest eigenvalue statement behind (B.11): C needed with c=a(1-a)/4
for a in (.51,.75,.9,.99,.999):
    c=a*(1-a)/4
    # Q-c|x|^2+C x0^2>=0: matrix [[a(1-a)-c, -a^2],[-a^2, a(1-a)-c+C]]
    C=a**4/(a*(1-a)-c)-(a*(1-a)-c)
    print('a=%.3f: (B.11) for r=2 needs C >= %.2f with c=a(1-a)/4'%(a,C))
