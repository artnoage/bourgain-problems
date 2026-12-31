# Test program of the author of the paper p136-drift-of-actions-non-local-perturbations. Subject: the reduced equations against the full equations, for the three equations. Evidence, not a part of a proof.
"""Independent test of the reduced equations of the paper (three equations) at random points.
sP is evaluated from its definition by monomials zeta^k; derivatives by complex-step/finite differences."""
import numpy as np, itertools
rng=np.random.default_rng(5)
def q(t):
    return {**{t+a:1 for a in (0,4,7,11)}, **{t+b:-1 for b in (1,2,9,10)}}
def cellBO(c): 
    return ({n:2*s for n,s in q(24*c+1).items()},{n:2*s for n,s in q(24*c+13).items()},24*c+4)
def tau(a): return (-1)**bin(a).count('1')
import math
def rj(j): return max(5,int(math.floor(0.5*math.log2(j+1))))
def cellTM(j):
    s=sum(2*2**(rj(i)+1)+1 for i in range(j)); be=2**(rj(j)+1)
    n=lambda i:2*i+1
    return ({n(s+a):2*tau(a) for a in range(be)},{n(s+be+a):2*tau(a) for a in range(be)},n(s+2*be))
def comb(*terms):
    d={}
    for c,v in terms:
        for n,x in v.items(): d[n]=d.get(n,0)+c*x
    return {n:x for n,x in d.items() if x}
def logmono(k,logI,ph):   # log modulus and phase of zeta^k
    return sum(abs(x)/2*logI[n] for n,x in k.items()), sum(x*ph[n] for n,x in k.items())
def minusP(cells,b_last,m,logI,ph):
    """-sP on the subspace E of a chain, from the definition; terms with a mode outside E vanish"""
    L=lambda S: sum(logI[n] for n in S)
    val=0.0
    for j in range(m+1):
        D,Y,b=cells[j]; Yp=cells[j+1][1]
        if j<m:
            Dp=cells[j+1][0]; a,p=logmono(comb((1,D),(-2,Dp)),logI,ph); val+=np.exp(a)*np.cos(p)
        else:
            a,p=logmono(Yp,logI,ph); val+=np.exp(a+logI[b])*np.cos(p)
        a,p=logmono(comb((1,Yp),(-1,Y)),logI,ph); val+=np.exp(a+L(D)+L(Y)+L(Yp))*np.cos(p)
        a,p=logmono(comb((1,Yp),(1,Y),(-1,D)),logI,ph); val+=np.exp(a+L(Y)+L(Yp))*np.cos(p)
        a,p=logmono(comb((2,Yp),(-1,D)),logI,ph); val-=0.5*np.exp(a+2*L(Y))*np.cos(p)
        a,p=logmono(comb((1,D),(-2,Y)),logI,ph); val-=0.5*np.exp(a+2*L(Yp))*np.cos(p)
    return val
def test(name,cells,m,H0grad,q0,signs,omega,beta0,kappa,eps):
    """H0grad(I)-> dict of derivative of the integrable part (without linear part which D,Y annihilate)"""
    E=set()
    for j in range(m+1): E|=set(cells[j][0])
    for j in range(m+2): E|=set(cells[j][1])
    b=cells[m][2]; E.add(b); E=sorted(E)
    S=[cells[j][0] for j in range(m+1)]+[cells[j][1] for j in range(m+2)]
    cc=np.array([len(s)/beta0 for s in S])
    P=rng.uniform(-.3,.3,len(S)); ph={n:rng.uniform(0,6.28) for n in E}
    J={n:0. for n in E}
    for j in range(m+2):
        for blk in ((cells[j][0],) if j<=m else ())+(cells[j][1],):
            for n in blk: J[n]=omega(n)*1.0
    J[b]=0.7
    for k,s in enumerate(S):
        for n,x in s.items(): J[n]+=P[k]*x
    I={n:kappa*J[n] for n in E}
    X=np.array([sum(x*ph[n] for n,x in s.items()) for s in S])
    f=lambda I_,ph_: -minusP(cells,b,m,{n:np.log(I_[n]) for n in E},ph_)
    dI={};dph={}
    for n in E:
        h=1e-5*I[n]; a=dict(I);a[n]+=h;c=dict(I);c[n]-=h; dI[n]=(f(a,ph)-f(c,ph))/(2*h)
        h=1e-5; a=dict(ph);a[n]+=h;c=dict(ph);c[n]-=h; dph[n]=(f(I,a)-f(I,c))/(2*h)
    g=H0grad(I,E)
    sI,sph=signs         # dI/dt = sI*dH/dph ; dph/dt = sph*dH/dI
    Idot={n:sI*eps*dph[n] for n in E}; phdot={n:sph*(g[n]+eps*dI[n]) for n in E}
    # full system -> P', X'
    Pd=np.array([sum(x*Idot[n] for n,x in s.items())/sum(x*x for x in s.values())/kappa for s in S])
    res={n:Idot[n]-kappa*sum(Pd[k]*s.get(n,0) for k,s in enumerate(S)) for n in E}
    Xd=np.array([sum(x*phdot[n] for n,x in s.items()) for s in S])
    # reduced hamiltonian H=1/2|P|_c^2-(eps/(q kappa^2)) sP_E(kappa(J0+Delta(P)),X)
    J0={n:J[n]-sum(P[k]*s.get(n,0) for k,s in enumerate(S)) for n in E}
    Dm=np.array([[s.get(n,0) for n in E] for s in S],float)
    Gram=Dm@Dm.T
    def red(P_,X_):
        J_={n:J0[n]+sum(P_[k]*s.get(n,0) for k,s in enumerate(S)) for n in E}
        d=X_-X; c=np.linalg.solve(Gram,d); ph_={n:ph[n]+float(c@Dm[:,i]) for i,n in enumerate(E)}
        return .5*np.sum(cc*P_**2)-eps/(q0*kappa**2)*f({n:kappa*J_[n] for n in E},ph_)
    dHP=np.zeros(len(S));dHX=np.zeros(len(S))
    for k in range(len(S)):
        e=np.zeros(len(S));e[k]=1e-5
        dHP[k]=(red(P+e,X)-red(P-e,X))/2e-5; dHX[k]=(red(P,X+e)-red(P,X-e))/2e-5
    return Pd,Xd,dHP,dHX,max(abs(v) for v in res.values())
for m in (1,2):
    # Benjamin-Ono: dP/dt=48k dH/dX, dX/dt=-48k dH/dP
    for nu in (0,1):
        cells=[cellBO(2**nu*(2*j+1)-1) for j in range(m+2)]
        def gBO(I,E):
            return {n: n**2-2*sum(min(k,n)*I[k] for k in E) for n in E}
        om=lambda n: 12. if n%24 in (5,8,17,20) else 6.
        ka=.31
        # scale of sP: eps huge so that both terms are comparable
        Pd,Xd,HP,HX,r=test('BO',cells,m,gBO,48,(-1,1),om,8,ka,1.0e-30)
        print('BO m',m,'nu',nu,'eps~0: X',np.max(abs(Xd+48*ka*HP)))
        for eps in (1e-22,1e-18,1e-14):
            Pd,Xd,HP,HX,r=test('BO',cells,m,gBO,48,(-1,1),om,8,ka,eps)
            print('   eps',eps,'|Xd+48kH_P|',np.max(abs(Xd+48*ka*HP)),'|Xd|',np.max(abs(Xd)),'|Pd-48kH_X|/|Pd|',np.max(abs(Pd-48*ka*HX))/np.max(abs(Pd)),'res/|Pd|',r/np.max(abs(Pd)))
    # NLS: sigma=-64 k t: dP/dsigma=-dH/dX
    cells=[cellBO(2*j) for j in range(m+2)]
    def gN(I,E): return {n: 39.4784176*n**2+4*sum(I.values())-2*I[n] for n in E}
    ka=.31
    for eps in (1e-22,1e-14):
        Pd,Xd,HP,HX,r=test('NLS',cells,m,gN,64,(-1,1),lambda n:6.,8,ka,eps)
        print('NLS m',m,'eps',eps,np.max(abs(Xd/(-64*ka)-HP)),np.max(abs(Pd/(-64*ka)+HX))/np.max(abs(Pd/(64*ka))))
m=1
cells=[cellTM(j) for j in range(m+2)]
def gK(I,E): return {n: -6*I[n] for n in E}   # linear part (2 pi n)^3 is annihilated: tested separately
ka=.17
for eps in (1e-12,1e-8,1e-4,1.0):
    Pd,Xd,HP,HX,r=test('KdV',cells,m,gK,1536,(1,-1),lambda n:6.,64,ka,eps)
    print('KdV m',m,'eps',eps,np.max(abs(Xd/(1536*ka)-HP)),np.max(abs(Pd))/1,np.max(abs(Pd/(1536*ka)+HX))/max(1e-300,np.max(abs(Pd/(1536*ka)))))
for j in range(3):
    D,Y,b=cellTM(j)
    print(j,[sum(x*n**k for n,x in D.items()) for k in range(6)],[sum(x*n**k for n,x in Y.items()) for k in range(6)],min(Y),max(Y))
