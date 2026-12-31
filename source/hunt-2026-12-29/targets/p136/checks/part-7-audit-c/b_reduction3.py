# Own test of Step 2 of Proposition 40.4 for a chain nu>=1 with non-zero low modes.
# Full system: zeta' = i omega_n zeta + eps X_P, with P from the DEFINITION (40.2) (list of monomials), in the
# variables z_n = exp(-i n^2 t) zeta_n (every monomial of P is invariant under this rotation).
# Reduced system: (40.12) with P_E written from (40.3).
import numpy as np, sys
from scipy.integrate import solve_ivp
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3)
def q(t):
    d={}
    for a in (0,4,7,11): d[t+a]=d.get(t+a,0)+1
    for b in (1,2,9,10): d[t+b]=d.get(t+b,0)-1
    return d
def vec(*terms):            # sum of coef*dict
    r={}
    for c,d in terms:
        for k,v in d.items(): r[k]=r.get(k,0)+c*v
    return {k:v for k,v in r.items() if v}
D=lambda c: {k:2*v for k,v in q(24*c+1).items()}
Y=lambda c: {k:2*v for k,v in q(24*c+13).items()}
b=lambda c: 24*c+4
def succ(c):
    nu=0; x=c+1
    while x%2==0: x//=2; nu+=1
    return c+2**(nu+1)
# monomials: coefficient, exponents of zeta, exponents of conj zeta;  P = sum coef*Re(...)
def mono(coef,k,gammas):    # gammas: dict mode->power of gamma
    e={};f={}
    for n,v in k.items():
        if v>0: e[n]=e.get(n,0)+v
        else: f[n]=f.get(n,0)-v
    for n,p in gammas.items(): e[n]=e.get(n,0)+p; f[n]=f.get(n,0)+p
    return (coef,e,f)
def gset(D_,p=1): return {n:p for n in D_}
def gsum(*ds):
    r={}
    for d in ds:
        for k,v in d.items(): r[k]=r.get(k,0)+v
    return r
def terms(c):
    cp=succ(c); T=[]
    T.append(mono(-1,vec((1,D(c)),(-2,D(cp))),{}))
    T.append(mono(-1,Y(cp),{b(c):1}))
    T.append(mono(-1,vec((1,Y(cp)),(-1,Y(c))),gsum(gset(D(c)),gset(Y(c)),gset(Y(cp)))))
    T.append(mono(-1,vec((1,Y(cp)),(1,Y(c)),(-1,D(c))),gsum(gset(Y(c)),gset(Y(cp)))))
    T.append(mono(+.5,vec((2,Y(cp)),(-1,D(c))),gset(Y(c),2)))
    T.append(mono(+.5,vec((1,D(c)),(-2,Y(c))),gset(Y(cp),2)))
    return T
def run(nu,Np,m,kappa,eps,Tend,lowamp):
    cells=[2**nu*(2*j+1)-1 for j in range(m+2)]
    assert Np<=2**nu-1
    rho=[2.0**-j for j in range(m+2)]; rhos=rho[m]        # rho = value for the switch mode
    J={}
    for j,c in enumerate(cells):
        for n in (list(D(c)) if j<=m else [])+list(Y(c)):
            J[n]=(12 if n-24*c in (5,8,17,20) else 6)*rho[j]
    J[b(cells[m])]=rhos
    E=sorted(J)
    low=list(range(1,24*Np+1))
    modes=low+E; idx={n:i for i,n in enumerate(modes)}
    allT=[]
    for c in range(cells[-1]+1):
        for (co,e,f) in terms(c):
            if all(n in idx for n in set(e)|set(f)): allT.append((co,np.array([idx[n] for n in e]),np.array(list(e.values())),np.array([idx[n] for n in f]),np.array(list(f.values())),c))
    print(f"nu={nu} N'={Np} m={m}: cells of the group {cells}, {len(modes)} modes, {len(allT)} monomials, of these low: {sum(1 for t in allT if t[5] not in cells)}")
    narr=np.array(modes,float); mink=np.minimum.outer(narr,narr)
    def XP(z):                      # i dP/d(conj z_n)
        g=np.zeros(len(z),complex); zc=np.conj(z)
        for co,ei,ev,fi,fv,_ in allT:
            mz=np.prod(z[ei]**ev)*np.prod(zc[fi]**fv)
            # Re m = (m + conj m)/2
            np.add.at(g,fi,co*.5*fv*mz/zc[fi])
            np.add.at(g,ei,co*.5*ev*np.conj(mz)/zc[ei])
        return 1j*g
    def full(t,y):
        z=y[:len(y)//2]+1j*y[len(y)//2:]
        dz=-2j*(mink@abs(z)**2)*z+eps*XP(z)
        return np.concatenate([dz.real,dz.imag])
    # initial data
    nP=2*m+3
    P0=np.concatenate([.3*np.array(rho[:m+1])*rng.uniform(-1,1,m+1),.3*np.array(rho)*rng.uniform(-1,1,m+2)])
    def gam(P):
        g={n:J[n] for n in E}
        for j,c in enumerate(cells):
            if j<=m:
                for n,v in D(c).items(): g[n]+=P[j]*v
            for n,v in Y(c).items(): g[n]+=P[m+1+j]*v
        return g
    phi={n:rng.uniform(0,2*np.pi) for n in E}
    X0=np.array([sum(v*phi[n] for n,v in D(c).items()) for c in cells[:m+1]]+[sum(v*phi[n] for n,v in Y(c).items()) for c in cells])
    g0=gam(P0)
    z0=np.array([lowamp*np.exp(2j*np.pi*rng.uniform()) for n in low]+[np.sqrt(kappa*g0[n])*np.exp(1j*phi[n]) for n in E])
    # reduced system
    def PE(P,X):
        g=gam(P); G=lambda S: np.prod([kappa*g[n] for n in S])
        d=X[:m+1]; y=X[m+1:]; s=0
        for j in range(m): s+=G(D(cells[j]))*G(D(cells[j+1]))**2*np.cos(d[j]-2*d[j+1])
        s+=kappa*g[b(cells[m])]*G(Y(cells[m+1]))*np.cos(y[m+1])
        for j in range(m+1):
            A=y[j+1]-y[j]; B=y[j+1]+y[j]-d[j]
            s+=G(D(cells[j]))*G(Y(cells[j]))**2*G(Y(cells[j+1]))**2*(1-(1-np.cos(A))*(1-np.cos(B)))
        return -s
    H=lambda P,X: .5*P@P-eps/(48*kappa**2)*PE(P,X)
    def grad(fun,x,h=1e-3):          # 8th order central differences
        g=np.zeros(len(x)); c=[4/5,-1/5,4/105,-1/280]
        for i in range(len(x)):
            for k,ck in enumerate(c,1):
                e=np.zeros(len(x)); e[i]=k*h
                g[i]+=ck*(fun(x+e)-fun(x-e))/h
        return g
    def red(t,w):
        P,X=w[:nP],w[nP:]
        return np.concatenate([48*kappa*grad(lambda x:H(P,x),X,2e-2),-48*kappa*grad(lambda p:H(p,X),P,2e-3)])
    ts=np.linspace(0,Tend,6)
    r=solve_ivp(red,(0,Tend),np.concatenate([P0,X0]),method='DOP853',rtol=1e-11,atol=1e-13,t_eval=ts)
    f=solve_ivp(full,(0,Tend),np.concatenate([z0.real,z0.imag]),method='DOP853',rtol=1e-11,atol=1e-13,t_eval=ts)
    print("  steps full",f.nfev,"reduced",r.nfev)
    L=len(z0); nl=len(low)
    for i,t in enumerate(ts):
        z=f.y[:L,i]+1j*f.y[L:,i]; a=abs(z)**2
        g=gam(r.y[:nP,i]); pred=np.array([kappa*g[n] for n in E])
        dlow=max(abs(a[:nl]-abs(z0[:nl])**2)) if nl else 0
        print(f"  t={t:.4f} max|gamma-pred| on E {max(abs(a[nl:]-pred)):.1e}   change on E {max(abs(a[nl:]-abs(z0[nl:])**2)):.3f}   change of low actions {dlow:.3f}   min action/kappa on E {min(a[nl:])/kappa:.3f} (reduced {min(pred)/kappa:.3f})")
k=int(sys.argv[2])
if k==0: run(1,1,1,.2,8.0,.02,.97)
if k==1: run(2,3,1,.2,8.0,.02,.97)
if k==2: run(1,1,1,.2,1.0,.1,.97)
if k==3: run(2,3,1,.2,1.0,.1,.97)
