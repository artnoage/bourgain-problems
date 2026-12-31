# Compare the full vector field zeta' = i dG/d(conj zeta), G = H_BO + eps P (all cells, from the definition (3.2),(3.3); equation (6.6))
# with the reduced equations (6.11),(6.12) of the paper; and the same for NLS with (5.7).
# mpmath, 100 digits. Independent program (the public check7.py was not opened).
import mpmath as mp, random
mp.mp.dps=100
random.seed(7)
A=(0,4,7,11);B=(1,2,9,10)
def blk(t): 
    d={t+a:2 for a in A}; d.update({t+b:-2 for b in B}); return d
D=lambda c: blk(24*c+1)
Y=lambda c: blk(24*c+13)
b=lambda c: 24*c+4
def nxt(c):
    e=c+1;p=1
    while e%2==0: e//=2;p*=2
    return c+2*p
def comb(*pairs):
    r={}
    for v,s in pairs:
        for k,x in v.items(): r[k]=r.get(k,0)+s*x
    return {k:x for k,x in r.items() if x}
def prodI(S,g):
    r=mp.mpf(1)
    for n in S: r*=g[n]
    return r
def terms(cells):
    """list of (coefficient, dict n->power of I_n, exponent vector k) : P = sum coeff * prod I^p * Re zeta^k"""
    T=[]
    for c in cells:
        cp=nxt(c)
        T.append((-1,{},comb((D(c),1),(D(cp),-2))))
        T.append((-1,{b(c):1},Y(cp)))
        SD,SY,SYp=D(c),Y(c),Y(cp)
        T.append((-1,{n:1 for n in list(SD)+list(SY)+list(SYp)},comb((Y(cp),1),(Y(c),-1))))
        T.append((-1,{n:1 for n in list(SY)+list(SYp)},comb((Y(cp),1),(Y(c),1),(D(c),-1))))
        T.append((mp.mpf(1)/2,{n:2 for n in SY},comb((Y(cp),2),(D(c),-1))))
        T.append((mp.mpf(1)/2,{n:2 for n in SYp},comb((D(c),1),(Y(c),-2))))
    return T
def P_and_grads(T,g,ph):
    """value, dP/dgamma_n, dP/dphi_n for modes with gamma>0; monomials with a mode of gamma=0 vanish with all first derivatives used here"""
    val=mp.mpf(0); dg={n:mp.mpf(0) for n in g}; df={n:mp.mpf(0) for n in g}
    for co,pw,k in T:
        if any(n not in g for n in list(pw)+list(k)): continue
        e={n:mp.mpf(pw.get(n,0))+mp.mpf(abs(k.get(n,0)))/2 for n in set(pw)|set(k)}
        m=mp.mpf(co)
        for n,x in e.items(): m*=g[n]**x
        th=sum(k[n]*ph[n] for n in k); cs,sn=mp.cos(th),mp.sin(th)
        val+=m*cs
        for n,x in e.items(): dg[n]+=x*m*cs/g[n]
        for n,x in k.items(): df[n]-=x*m*sn
    return val,dg,df
def HP(P,X,ka,eps,q,g_of,chain,m,E):
    pass
def test(eq,nu,m,low):
    chain=[2**nu*(2*j+1)-1 for j in range(m+2)]
    assert all(nxt(chain[j])==chain[j+1] for j in range(m+1))
    ka=mp.mpf(random.uniform(0.3,1.2)); rho=mp.mpf('0.3'); eps=None
    S=[('d',j) for j in range(m+1)]+[('y',j) for j in range(m+2)]
    vec={('d',j):D(chain[j]) for j in range(m+1)}; vec.update({('y',j):Y(chain[j]) for j in range(m+2)})
    rj=[max(mp.mpf(2)**(-j),rho) for j in range(m+2)]
    J={}
    for s in S:
        for n in vec[s]:
            r=(n-1)%24+1
            J[n]=(12 if (eq=='BO' and r in (5,8,17,20)) else 6)*rj[s[1]]
    J[b(chain[m])]=rho
    P={s:mp.mpf(random.uniform(-1,1))*rj[s[1]] for s in S}
    g={n:ka*(J[n]+sum(P[s]*vec[s].get(n,0) for s in S)) for n in J}
    ph={n:mp.mpf(random.uniform(0,6.28)) for n in J}
    g0=dict(g)
    if low:
        for n in range(1,24*chain[0]+1): g[n]=mp.mpf(random.uniform(0.1,2)); ph[n]=mp.mpf(random.uniform(0,6.28))
    X={s:sum(vec[s][n]*ph[n] for n in vec[s]) for s in S}
    cells=range(0,chain[-1]+3)
    T=terms(cells)
    val,dg,df=P_and_grads(T,g,ph)
    eps=1/max(abs(x) for x in dg.values())   # both parts of the field have a visible size
    # full field
    if eq=='BO':
        om={n:n*n-2*sum(min(k,n)*g[k] for k in g) for n in g}
    else:
        M=sum(g.values()); om={n:4*mp.pi**2*n*n+4*M-2*g[n] for n in g}
    phd={n:om[n]+eps*dg[n] for n in g}; gd={n:-eps*df[n] for n in g}
    # reduced
    q=48 if eq=='BO' else 64
    def h(P_,X_,quad=True):
        gg={n:ka*(J[n]+sum(P_[s]*vec[s].get(n,0) for s in S)) for n in J}
        # P_E from (3.8)
        I=lambda v: prodI(v,gg)
        d=[X_[('d',j)] for j in range(m+1)]; y=[X_[('y',j)] for j in range(m+2)]
        w=mp.mpf(0)
        for j in range(m): w+=I(D(chain[j]))*I(D(chain[j+1]))**2*mp.cos(d[j]-2*d[j+1])
        w+=gg[b(chain[m])]*I(Y(chain[m+1]))*mp.cos(y[m+1])
        for j in range(m+1):
            Aj=y[j+1]-y[j];Bj=y[j+1]+y[j]-d[j]
            w+=I(D(chain[j]))*I(Y(chain[j]))**2*I(Y(chain[j+1]))**2*(1-(1-mp.cos(Aj))*(1-mp.cos(Bj)))
        return (sum(x*x for x in P_.values())/2 if quad else 0)+eps/(q*ka**2)*w
    err1=err2=mp.mpf(0); mx=mp.mpf(0)
    for s in S:
        hh=mp.mpf(10)**(-15)
        def dif(which):
            def f(t):
                P2=dict(P);X2=dict(X)
                (P2 if which=='P' else X2)[s]+=t
                return h(P2,X2)
            return (8*(f(hh)-f(-hh))-(f(2*hh)-f(-2*hh)))/(12*hh)
        Xd=sum(vec[s][n]*phd[n] for n in vec[s])
        want=-q*ka*dif('P')
        err1=max(err1,abs(Xd-want)/(1+abs(want)))
        # P-dot from the actions: gamma' = kappa Delta(P')
        n0=list(vec[s])[0]
        Pd=gd[n0]/(ka*vec[s][n0])
        for n in vec[s]: assert abs(gd[n]-ka*vec[s][n]*Pd)<=mp.mpf(10)**(-25)*(abs(gd[n])+mp.mpf(10)**(-300))
        # derivative in X of eps*P_E only
        want2=q*ka*dif('X') if False else None
        def fX(t):
            X2=dict(X);X2[s]+=t; return h(P,X2,False)
        dX=(8*(fX(hh)-fX(-hh))-(fX(2*hh)-fX(-2*hh)))/(12*hh)
        want2=q*ka*dX
        err2=max(err2,abs(Pd-want2)/(abs(want2)+mp.mpf(10)**(-30))); mx=max(mx,abs(want2))
    lowerr=max([abs(gd[n]) for n in g if n not in J]+[0])
    print(eq,"nu=%d m=%d low modes %s: rel. error of X' %s, of P' %s; |b-mode action'|=%s; sum gamma'=%s, sum n gamma'=%s (scale %s)"%(nu,m,low,mp.nstr(err1,3),mp.nstr(err2,3),mp.nstr(abs(gd[b(chain[m])]),3),mp.nstr(sum(gd.values()),3),mp.nstr(sum(n*x for n,x in gd.items()),3),mp.nstr(mx,3)))
for nu,m,low in ((0,1,False),(0,2,False),(1,1,True),(1,2,False)):
    test('BO',nu,m,low)
for m in (1,2): test('NLS',0,m,False)
