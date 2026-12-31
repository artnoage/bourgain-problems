# Pointwise comparison (no time integration) of the vector field (40.5), computed from the DEFINITION (40.2) with 50 digits,
# with the reduced equations (40.11), (40.12): for random P, random phases of the modes in E, random low modes.
import random
from mpmath import mp, mpf, mpc, cos, sin, pi, exp, sqrt
mp.dps=50
random.seed(11)
R=lambda a,b: mpf(random.uniform(a,b))
def q(t):
    d={}
    for a in (0,4,7,11): d[t+a]=d.get(t+a,0)+1
    for b in (1,2,9,10): d[t+b]=d.get(t+b,0)-1
    return d
def vec(*terms):
    r={}
    for c,d in terms:
        for k,v in d.items(): r[k]=r.get(k,0)+c*v
    return {k:v for k,v in r.items() if v}
D=lambda c: {k:2*v for k,v in q(24*c+1).items()}
Y=lambda c: {k:2*v for k,v in q(24*c+13).items()}
b=lambda c: 24*c+4
def succ(c):
    nu=0;x=c+1
    while x%2==0: x//=2; nu+=1
    return c+2**(nu+1)
def mono(coef,k,g):
    e={};f={}
    for n,v in k.items():
        if v>0: e[n]=e.get(n,0)+v
        else: f[n]=f.get(n,0)-v
    for n,p in g.items(): e[n]=e.get(n,0)+p; f[n]=f.get(n,0)+p
    return (mpf(coef),e,f)
def gs(*ds):
    r={}
    for d,p in ds:
        for n in d: r[n]=r.get(n,0)+p
    return r
def terms(c):
    p=succ(c)
    return [mono(-1,vec((1,D(c)),(-2,D(p))),{}), mono(-1,Y(p),{b(c):1}),
        mono(-1,vec((1,Y(p)),(-1,Y(c))),gs((D(c),1),(Y(c),1),(Y(p),1))),
        mono(-1,vec((1,Y(p)),(1,Y(c)),(-1,D(c))),gs((Y(c),1),(Y(p),1))),
        mono(.5,vec((2,Y(p)),(-1,D(c))),gs((Y(c),2))), mono(.5,vec((1,D(c)),(-2,Y(c))),gs((Y(p),2)))]
def XP(z):                # i dP/d conj(z_n)
    g={n:mpc(0) for n in z}; used=0; low=0
    for c in range(max(z)//24+1):
        for co,e,f in terms(c):
            if not all(n in z for n in set(e)|set(f)): continue
            used+=1
            m=mpc(1)
            for n,p in e.items(): m*=z[n]**p
            for n,p in f.items(): m*=mp.conj(z[n])**p
            for n,p in f.items(): g[n]+=co/2*p*m/mp.conj(z[n])
            for n,p in e.items(): g[n]+=co/2*p*mp.conj(m)/mp.conj(z[n])
    return {n:1j*v for n,v in g.items()},used
def test(nu,Np,m,kappa,eps):
    cells=[2**nu*(2*j+1)-1 for j in range(m+2)]; assert Np<=2**nu-1
    rho=[mpf(2)**-j for j in range(m+2)]
    J={}
    for j,c in enumerate(cells):
        for n in (list(D(c)) if j<=m else [])+list(Y(c)): J[n]=(12 if n-24*c in (5,8,17,20) else 6)*rho[j]
    J[b(cells[m])]=rho[m]
    vs=[D(c) for c in cells[:m+1]]+[Y(c) for c in cells]
    P=[R(-1,1)*rho[j]*mpf(9)/10 for j in range(m+1)]+[R(-1,1)*rho[j]*mpf(9)/10 for j in range(m+2)]
    gJ=dict(J)
    for p,v in zip(P,vs):
        for n,x in v.items(): gJ[n]+=p*x
    assert min(gJ.values())>0
    phi={n:R(0,6.28) for n in J}
    z={n:sqrt(kappa*g)*exp(1j*phi[n]) for n,g in gJ.items()}
    for n in range(1,24*Np+1): z[n]=sqrt(R(.7,1.3))*exp(1j*R(0,6.28))
    X=[sum(x*phi[n] for n,x in v.items()) for v in vs]
    # full field
    xp,used=XP(z)
    a={n:abs(v)**2 for n,v in z.items()}
    dg={};dphi={}
    for n in J:
        om=n*n-2*sum(min(k,n)*v for k,v in a.items())
        dz=1j*om*z[n]+eps*xp[n]
        w=dz/z[n]; dphi[n]=w.imag; dg[n]=2*a[n]*w.real
    # reduced field: H(P,X)=|P|^2/2 - eps/(48 kappa^2) P_E, derivatives written out by hand
    G=lambda v: mp.fprod(kappa*gJ[n] for n in v)
    d=X[:m+1]; y=X[m+1:]
    # -P_E = sum_i T_i, T_i = (prod gamma^powers)*trig ; list (powers dict over index of block, extra, trig, dtrig/dX)
    def T():
        out=[]
        for j in range(m): out.append(({('d',j):1,('d',j+1):2},mpf(1),cos(d[j]-2*d[j+1]),{('d',j):-sin(d[j]-2*d[j+1]),('d',j+1):2*sin(d[j]-2*d[j+1])}))
        out.append(({('y',m+1):1},kappa*gJ[b(cells[m])],cos(y[m+1]),{('y',m+1):-sin(y[m+1])}))
        for j in range(m+1):
            A=y[j+1]-y[j];B=y[j+1]+y[j]-d[j]
            FA=-sin(A)*(1-cos(B)); FB=-sin(B)*(1-cos(A))       # derivative of 1-(1-cosA)(1-cosB)
            out.append(({('d',j):1,('y',j):2,('y',j+1):2},mpf(1),1-(1-cos(A))*(1-cos(B)),{('d',j):-FB,('y',j):-FA+FB,('y',j+1):FA+FB}))
        return out
    idx={**{('d',j):j for j in range(m+1)},**{('y',j):m+1+j for j in range(m+2)}}
    dPE_dX=[mpf(0)]*len(P); dPE_dP=[mpf(0)]*len(P)
    for pw,ex,tr,dtr in T():
        amp=ex
        for k,pp in pw.items(): amp*=G(vs[idx[k]])**pp
        for k,v in dtr.items(): dPE_dX[idx[k]]-=amp*v
        for k,pp in pw.items():
            i=idx[k]; dPE_dP[i]-=amp*tr*pp*sum(x/gJ[n] for n,x in vs[i].items())
    dP=[48*kappa*(-eps/(48*kappa**2))*v for v in dPE_dX]
    dX=[-48*kappa*(P[i]-eps/(48*kappa**2)*dPE_dP[i]) for i in range(len(P))]
    e1=max(abs(dg[n]-kappa*sum(dP[i]*v.get(n,0) for i,v in enumerate(vs))) for n in J)
    e2=max(abs(sum(x*dphi[n] for n,x in v.items())-dX[i]) for i,v in enumerate(vs))
    print(f"nu={nu} N'={Np} m={m} kappa={mp.nstr(kappa,2)}: {used:3d} monomials, max|dgamma|={mp.nstr(max(abs(v) for v in dg.values()),3)}, max|dX|={mp.nstr(max(abs(v) for v in dX),3)}, part of eps in dX {mp.nstr(max(abs(dX[i]+48*kappa*P[i]) for i in range(len(P))),3)}: errors {mp.nstr(e1,2)}, {mp.nstr(e2,2)}")
for nu,Np,m in ((0,0,1),(0,0,3),(1,1,1),(1,1,3),(2,3,2),(2,1,2),(3,7,1)):
    for kappa,eps in ((mpf(1)/5,mpf(8)),(mpf(1)/2,mpf(1)/1000)): test(nu,Np,m,kappa,eps)
