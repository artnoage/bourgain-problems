#!/usr/bin/env python3
# Checks for Part 7 (Benjamin-Ono).  Not needed for the proof.
#  1  exact integers: moments (40.1), chains, supports
#  2  exact integers: Lemma 40.2 (Gram matrix, linear form), several chains together with low modes
#  3  exact rationals: linear terms at the reference actions (40.8); identity (35.5)
#  4  40-digit arithmetic: the vector field of (40.5), computed from the definition (40.2) of P in the variables
#     zeta_n, against the reduced equations (40.11), (40.12); invariance of the subspace; low modes
#  5  exact rationals: (40.17) from the product formula; the block formula and the limit of the change of E_4
#  6  floating point: (B3), (B4), (39.3), (40.17) for the matrix of the Lax operator of a trigonometric polynomial
#  7  exact rationals: v_0, v_N, D1 of 34.1 for small m; exponents of rho and l
import random, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, mpc
random.seed(7)
A=[0,4,7,11]; B=[1,2,9,10]
def q(t):
    d={}
    for a in A: d[t+a]=1
    for b in B: d[t+b]=-1
    return d
def D(c): return {k:2*v for k,v in q(24*c+1).items()}
def Y(c): return {k:2*v for k,v in q(24*c+13).items()}
def add(*terms):
    r={}
    for co,v in terms:
        for k,x in v.items():
            r[k]=r.get(k,0)+co*x
    return {k:x for k,x in r.items() if x!=0}
def S(g,N):
    s=[0]*(N+2)
    for n in range(N,0,-1): s[n]=s[n+1]+g.get(n,0)
    return s
def ok(name,cond):
    print(('ok   ' if cond else 'FAIL ')+name)
    if not cond: sys.exit(1)

# 1
ok('moments r=0..3 vanish',all(sum(n**r*x for n,x in V(c).items())==0 for V in (D,Y) for c in range(40) for r in range(4)))
ok('fourth moment of 2q is 1440',all(sum(n**4*x for n,x in V(c).items())==1440 for V in (D,Y) for c in range(40)))
def nu_j(c):
    x=c+1; nu=0
    while x%2==0: x//=2; nu+=1
    return nu,(x-1)//2
def succ(c): return c+2**(nu_j(c)[0]+1)
ok('chains: c_j=2^nu(2j+1)-1, successor',all(succ(2**nu*(2*j+1)-1)==2**nu*(2*j+3)-1 and nu_j(2**nu*(2*j+1)-1)==(nu,j) for nu in range(7) for j in range(30)))
ok('every cell in exactly one chain',all(2**nu_j(c)[0]*(2*nu_j(c)[1]+1)-1==c for c in range(5000)))
ok('n<=72n\' in neighbouring cells',all(24*(c+1)<=72*(24*c2+1) for c in range(2000) for c2 in (c,succ(c)))
   and all(24*(succ(c)+1)<=72*(24*c+1) for c in range(2000)))
ok('b_c not in the supports',all(24*c+4 not in D(c) and 24*c+4 not in Y(c) for c in range(20)))

# 2
s=S(q(13),60)
ok('Lemma 40.2(a)',{n-13:s[n] for n in range(1,61) if s[n]}=={1:-1,8:-1,9:-1,3:1,4:1,11:1})
cells=sorted({2**nu*(2*j+1)-1 for nu in range(4) for j in range(4)})
N=24*(max(cells)+1)
vec=[D(c) for c in cells]+[Y(c) for c in cells]
SS=[S(v,N) for v in vec]
ok('Lemma 40.2(b): Gram matrix = 24 Id (%d vectors)'%len(vec),all(sum(a*b for a,b in zip(SS[i],SS[k]))==(24 if i==k else 0) for i in range(len(vec)) for k in range(len(vec))))
g={n:random.randint(0,50) for n in range(1,N+1)}; sg=S(g,N)
def lin(g,t): return sum(g.get(t+a,0) for a in (4,5,6,7))-sum(g.get(t+a,0) for a in (1,2,9,10))
ok('Lemma 40.2(c)',all(sum(a*b for a,b in zip(sg,S(q(t),N)))==lin(g,t) for t in range(1,N-12,5)))

# 3
def setup(nu,m,rho,low):
    c=[2**nu*(2*j+1)-1 for j in range(m+2)]
    J={}
    for j in range(m+2):
        for t,use in ((24*c[j]+1,j<=m),(24*c[j]+13,True)):
            if use:
                for a in A+B: J[t+a]=(12 if a in (4,7) else 6)*rho[j]
    J[24*c[m]+4]=rho[-1]
    vecs=[D(c[j]) for j in range(m+1)]+[Y(c[j]) for j in range(m+2)]
    return c,J,vecs
good=True
for nu in range(4):
    for m in (1,2,4):
        rho=[Fr(random.randint(1,60),7) for _ in range(m+3)]
        c,J,vecs=setup(nu,m,rho,0)
        N=24*(c[-1]+1); g=dict(J)
        for n in range(1,24*(2**nu-1)+1): g[n]=Fr(random.randint(0,99),11)     # arbitrary low modes
        sg=S(g,N)
        good&=all(sum(a*b for a,b in zip(sg,S(v,N)))==0 for v in vecs)
ok('linear terms vanish at the reference actions, for arbitrary low modes',good)
mp.dps=40
def rnd(a=-3,b=3): return mpf(random.uniform(a,b))
a,b=rnd(),rnd()
ok('identity (35.5)',abs(mp.cos(a)+mp.cos(b)-mp.cos(a+b)/2-mp.cos(a-b)/2-(1-(1-mp.cos(a))*(1-mp.cos(b))))<mpf(10)**-35)

# 4
def monomials(cmax):
    """list of (coefficient, exponent of gammas {n:e}, k) with P = sum coeff * prod gamma^e * Re zeta^k"""
    L=[]
    for c in range(cmax+1):
        p=succ(c); Dc,Dp,Yc,Yp=D(c),D(p),Y(c),Y(p)
        one=lambda *V:{n:sum(1 for v in V if n in v) for v0 in V for n in v0}
        L.append((-mpf(1),{},add((1,Dc),(-2,Dp))))
        L.append((-mpf(1),{24*c+4:1},Yp))
        L.append((-mpf(1),one(Dc,Yc,Yp),add((1,Yp),(-1,Yc))))
        L.append((-mpf(1),one(Yc,Yp),add((1,Yp),(1,Yc),(-1,Dc))))
        L.append((mpf(1)/2,{n:2 for n in Yc},add((2,Yp),(-1,Dc))))
        L.append((mpf(1)/2,{n:2 for n in Yp},add((1,Dc),(-2,Yc))))
    return L
def dP(L,z):
    """dP/d conj(zeta_n) for all n, and P;  z: dict n->zeta (missing = 0)"""
    out={}; P=mpf(0)
    for co,ge,k in L:
        al={}; be={}
        for n,e in ge.items(): al[n]=al.get(n,0)+e; be[n]=be.get(n,0)+e
        for n,x in k.items():
            if x>0: al[n]=al.get(n,0)+x
            else: be[n]=be.get(n,0)-x
        modes=set(al)|set(be)
        zero=[n for n in modes if z.get(n,0)==0]
        # multiplicity of a vanishing mode is always >=2, so the derivative vanishes too
        assert all(al.get(n,0)+be.get(n,0)>=2 for n in modes)
        if zero: continue
        M=mpc(co)
        for n in modes: M*=z[n]**al.get(n,0)*mp.conj(z[n])**be.get(n,0)
        P+=M.real
        for n in modes:
            out[n]=out.get(n,mpc(0))+(be.get(n,0)*M+al.get(n,0)*mp.conj(M))/(2*mp.conj(z[n]))
    return out,P
def field(L,z,eps,N):
    g={n:abs(x)**2 for n,x in z.items()}
    d,P=dP(L,z); f={}
    for n in range(1,N+1):
        if z.get(n,0)==0:
            assert n not in d; f[n]=mpc(0); continue
        om=n**2-2*sum(min(k,n)*x for k,x in g.items())
        f[n]=mpc(0,1)*(om*z[n]+eps*d.get(n,mpc(0)))
    return f,P
def test_reduction(nu,m,Nlow,kappa,eps):
    rho=[max(mpf(2)**-j,mpf('0.3')) for j in range(m+2)]+[mpf('0.3')]
    c,J,vecs=setup(nu,m,rho,0)
    N=24*(c[-1]+1); L=monomials(c[-1])
    P=[mpf(random.uniform(-1,1))*rho[j] for j in range(m+1)]+[mpf(random.uniform(-1,1))*rho[j] for j in range(m+2)]
    Delta=lambda P:{n:sum(p*v.get(n,0) for p,v in zip(P,vecs)) for n in J}
    De=Delta(P)
    z={}
    for n in J: z[n]=mp.sqrt(kappa*(J[n]+De[n]))*mp.expj(rnd())
    for n in range(1,24*Nlow+1): z[n]=mpc(rnd(-1,1),rnd(-1,1))
    f,_=field(L,z,eps,N)
    phi={n:mp.arg(x) for n,x in z.items()}
    X=[sum(v[n]*phi[n] for n in v) for v in vecs]
    b=24*c[m]+4
    def H(Q,X):
        De=Delta(Q); g={n:kappa*(J[n]+De[n]) for n in J}
        pr=lambda v:mp.fprod(g[n] for n in v)
        d=X[:m+1]; y=X[m+1:]
        val=sum(pr(vecs[j])*pr(vecs[j+1])**2*mp.cos(d[j]-2*d[j+1]) for j in range(m))
        val+=g[b]*pr(vecs[m+1+m+1])*mp.cos(y[m+1])
        for j in range(m+1):
            A_=y[j+1]-y[j]; B_=y[j+1]+y[j]-d[j]
            val+=pr(vecs[j])*(pr(vecs[m+1+j])*pr(vecs[m+2+j]))**2*(1-(1-mp.cos(A_))*(1-mp.cos(B_)))
        return sum(x*x for x in Q)/2+eps/(48*kappa**2)*val
    h=mpf(10)**-13
    def grad(fun,x):
        r=[]
        for i in range(len(x)):
            u=list(x);w=list(x);u[i]+=h;w[i]-=h
            r.append((fun(u)-fun(w))/(2*h))
        return r
    HX=grad(lambda x:H(P,x),X); HP=grad(lambda x:H(x,X),P)
    Pdot=[48*kappa*x for x in HX]; Xdot=[-48*kappa*x for x in HP]
    dg=Delta(Pdot)
    e1=max(abs(2*(mp.conj(z[n])*f[n]).real-kappa*dg[n]) for n in J)
    s1=max(abs(kappa*dg[n]) for n in J)
    e2=max(abs(sum(v[n]*(f[n]/z[n]).imag for n in v)-xd) for v,xd in zip(vecs,Xdot))
    s2=max(abs(x) for x in Xdot)
    # low modes: only through M=sum_E gamma
    M=kappa*sum(J.values()); zl={n:z[n] for n in range(1,24*Nlow+1)}
    e3=mpf(0)
    if Nlow:
        dl,_=dP(L,zl)
        for n in zl:
            r=mpc(0,1)*((n**2-2*sum(min(k,n)*abs(x)**2 for k,x in zl.items())-2*n*M)*zl[n]+eps*dl.get(n,mpc(0)))
            e3=max(e3,abs(r-f[n]))
    print('   nu=%d m=%d low cells=%d: errors %s (size %s), %s (size %s), low modes %s'%(nu,m,Nlow,mp.nstr(e1,3),mp.nstr(s1,3),mp.nstr(e2,3),mp.nstr(s2,3),mp.nstr(e3,3)))
    return e1<mpf(10)**-18*(1+s1) and e2<mpf(10)**-18*(1+s2) and e3<mpf(10)**-25
r=True
for nu,m,Nl in ((0,1,0),(0,2,0),(1,1,1),(1,2,1),(2,1,3),(2,1,2)):
    r&=test_reduction(nu,m,Nl,mpf('0.35'),mpf('0.7'))
ok('vector field from (40.2) = reduced equations (40.12), subspace invariant, low modes separate',r)

# 5
def E_from_product(g,Nmax):
    """E_0..E_4 of <(1+eta L)^-1 1|1> = 1/(1+eta lam_0) prod (1-eta gam_n/(1+eta lam_n)), power series, exact"""
    s=S(g,Nmax); K=5
    mul=lambda a,b:[sum(a[i]*b[k-i] for i in range(k+1)) for k in range(K)]
    geo=lambda x:[(-x)**k for k in range(K)]
    r=geo(-s[1])
    for n in range(1,Nmax+1):
        lam=n-s[n+1]; gg=geo(lam)
        r=mul(r,[Fr(1)]+[-g.get(n,0)*gg[k-1] for k in range(1,K)])
    return [(-1)**k*r[k] for k in range(K)]
good=True
for _ in range(20):
    Nm=random.randint(1,12); g={n:Fr(random.randint(0,30),random.randint(1,9)) for n in range(1,Nm+1)}
    E=E_from_product(g,Nm); s=S(g,Nm)
    good&=E[0]==1 and E[1]==0 and E[2]==sum(n*g[n] for n in g) and E[3]==sum(n*n*g[n] for n in g)-sum(x*x for x in s)
    good&=E[4]-E[2]**2/2==sum(n**3*g[n] for n in g)-3*sum((n-Fr(1,2))*s[n]**2 for n in range(1,Nm+1))+sum(x**3 for x in s)
ok('(40.17), E_2, E_3 from the product formula',good)
def E4red(g,N):
    s=S(g,N); return -3*sum((n-Fr(1,2))*s[n]**2 for n in range(1,N+1)),sum(x**3 for x in s)
# block formula for one configuration, exact, chain nu=0, no switch mode
m=6; rho=[Fr(1,2**j) for j in range(m+3)]; c,J,vecs=setup(0,m,rho,0); del J[24*c[m]+4]; N=24*(c[-1]+1)
P=[Fr(random.randint(-9,9),10)*rho[j] for j in range(m+1)]+[Fr(random.randint(-9,9),10)*rho[j] for j in range(m+2)]
g={n:J[n]+sum(p*v.get(n,0) for p,v in zip(P,vecs)) for n in J}
a=E4red(g,N); a0=E4red(J,N)
two=three=Fr(0)
for j in range(m+2):
    RY=sum(120*rho[i] for i in range(j+1,m+2))
    if j==m: RY=60*rho[m+1]
    if j<m: RY=sum(120*rho[i] for i in range(j+1,m+1))+60*rho[m+1]
    if j<=m:
        t=24*c[j]+1; p=P[j]; two-=p*p*(72*t+396); three+=p*p*(2160*rho[j]+72*(RY+60*rho[j]))
    t=24*c[j]+13; p=P[m+1+j]; R=RY if j<=m else 0
    two-=p*p*(72*t+396); three+=p*p*(2160*rho[j]+72*R)
ok('block formula for E_4 (exact)',a[0]-a0[0]==two and a[1]-a0[1]==three)
# limit
lim2=-(Fr(6,11)*(2160+1530)-Fr(3,4)*2160); lim3=Fr(6,11)*(17280+4050)-Fr(3,4)*17280
ok('limit -4320/11, -14580/11',lim2==Fr(-4320,11) and lim3==Fr(-14580,11))
m=40; rho=[Fr(1,2**j) for j in range(m+3)]; c,J,vecs=setup(0,m,rho,0); N=24*(c[-1]+1)
mp.dps=30
def conf(mu,y0):
    P=[mu*mpf(1)/2**j for j in range(m+1)]+[mu*y0,mu*y0]+[mpf(0)]*m
    g={n:mpf(J[n].numerator)/J[n].denominator for n in J}
    for p,v in zip(P,vecs):
        for n,x in v.items(): g[n]+=p*x
    s=[mpf(0)]*(N+2)
    for n in range(N,0,-1): s[n]=s[n+1]+g.get(n,0)
    return -3*sum((n-mpf(1)/2)*s[n]**2 for n in range(1,N+1)),sum(x**3 for x in s)
u=conf(mp.sqrt(mpf(3)/4),mpf(0)); w=conf(mp.sqrt(mpf(6)/11),mpf(1)/2)
print('   change of E_4 for m=40: kappa^2 *',mp.nstr(w[0]-u[0],12),' kappa^3 *',mp.nstr(w[1]-u[1],12),'  (-4320/11 = %.8f, -14580/11 = %.8f)'%(-4320/11,-14580/11))
ok('limit from the full sums',abs(w[0]-u[0]+mpf(4320)/11)<1e-8 and abs(w[1]-u[1]+mpf(14580)/11)<1e-8)

# 6
import numpy as np
rng=np.random.default_rng(3); M=400; good=True
for trial in range(4):
    uh={0:0}
    for k in range(1,5):
        z=(rng.normal()+1j*rng.normal())*0.6/k; uh[k]=z; uh[-k]=np.conj(z)
    L=np.diag(np.arange(M).astype(complex))
    for a_ in range(M):
        for k,v in uh.items():
            if 0<=a_-k<M: L[a_,a_-k]-=v
    lam=np.linalg.eigvalsh(L)[:70]; g=lam[1:]-lam[:-1]-1; n=np.arange(1,len(g)+1); s=np.cumsum(g[::-1])[::-1]
    norm2=sum(abs(v)**2 for v in uh.values()); x=np.arange(256)*2*np.pi/256
    u_=sum(v*np.exp(1j*k*x) for k,v in uh.items()).real
    HB=0.5*sum(abs(k)*abs(v)**2 for k,v in uh.items())-np.mean(u_**3)/3
    Pu=np.zeros(M,complex)
    for k,v in uh.items():
        if k>=0: Pu[k]=v
    E4=np.linalg.norm(L@Pu)**2
    errs=[abs(lam[0]+s[0]),abs(norm2-2*np.sum(n*g)),abs(HB-np.sum(n**2*g)+np.sum(s**2)),abs(E4-np.sum(n**3*g)+3*np.sum((n-.5)*s**2)-np.sum(s**3)-norm2**2/8)]
    print('   Lax matrix, |u|^2=%.4f, H=%.4f, E4=%.4f, min gamma=%.1e, errors:'%(norm2,HB,E4,g.min()),' '.join('%.1e'%e for e in errs))
    good&=max(errs)<1e-6 and g.min()>-1e-9
ok('(39.3), (B4), (B3), (40.17) numerically',good)

# 7
good=True
for m in range(1,11):
    for i in range(2**(m-1)+1):
        x=Fr(i,2**m); th=[x]
        for j in range(m+1): th.append(min(th[-1],Fr(1,2**j)-th[-1]))
        good&=all((th[j+1]-th[j])*(th[j+1]+th[j]-Fr(1,2**j))==0 for j in range(m+1)) and th[m+1]==0 and all(0<=th[j]<=Fr(1,2**j) for j in range(m+2))
        if i==0: good&=all(t==0 for t in th)
        if i==2**(m-1) and m>=2: good&=th[0]==th[1]==Fr(1,2) and all(t==0 for t in th[2:])
ok('directions v_i of 34.1, v_0, v_N',good)
ok('exponents: 164+40=204, 31+204(2s+3)=408s+643',4*41+40==204 and all(31+204*(2*s+3)==408*s+643 for s in range(5)))
be=Fr(1,1150); ok('Remark 40.5: 102 beta<0.089, 30 beta<0.027, 0.7214/0.911<1, factor 0.98',102*be<Fr(89,1000) and 30*be<Fr(27,1000) and Fr(102,115)/(1-102*be)<Fr(98,100))
print('all checks passed')
