# Random attempts to violate the inequalities of App. A and App. B (series with finitely many terms, |Lambda|=3)
import random, math, itertools, cmath
random.seed(20261231)
s=0.1
N=3
cs=sum(math.exp(-s*math.lgamma(q+1)) for q in range(1,400))
print('c_s =',cs)
def supp(l,m): return frozenset(j for j in range(N) if l[j]!=0 or m[j]!=0)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(F,G):
    H={}
    for (l,m),c in F.items():
        for (l2,m2),d in G.items():
            k=(add(l,l2),add(m,m2)); H[k]=H.get(k,0)+c*d
    return H
def addser(F,G,c=1.0):
    H=dict(F)
    for k,v in G.items(): H[k]=H.get(k,0)+c*v
    return H
zero=(0,)*N
one={(zero,zero):1.0}
def e(j): return tuple(1 if i==j else 0 for i in range(N))
class W:
    def __init__(self):
        self.I=[10**random.uniform(-6,0) for _ in range(N)]
        self.gj=[max(1,10**random.uniform(-1,5)) for _ in range(N)]
    def Wk(self,k,A): return max((self.I[k]/self.I[j])**(s/2) for j in set(A)|{k})
    def g(self,l):
        S=[self.gj[j] for j in range(N) if l[j]!=0]
        return max(S) if S else 1.0
def famnorm(w,sites,wt,sig):
    """|w|_sigma = sum_l g(l) sup_iota sum_m W ||.||^s e^{s sigma |(l,m)|}"""
    byl={}
    for i,F in enumerate(w):
        for (l,m),c in F.items():
            if c==0: continue
            v=wt.Wk(sites[i],supp(l,m))*abs(c)**s*math.exp(s*sig*(sum(map(abs,l))+sum(m)))
            byl.setdefault(l,{}); byl[l][i]=byl[l].get(i,0)+v
    return sum(wt.g(l)*max(d.values()) for l,d in byl.items())
def matnorm(M,sites,sites2,wt,sig):
    byl={}
    for i,row in enumerate(M):
        for i2,F in enumerate(row):
            for (l,m),c in F.items():
                if c==0: continue
                v=wt.Wk(sites[i],set(supp(l,m))|{sites2[i2]})*abs(c)**s*math.exp(s*sig*(sum(map(abs,l))+sum(m)))
                byl.setdefault(l,{}); byl[l][i]=byl[l].get(i,0)+v
    return sum(wt.g(l)*max(d.values()) for l,d in byl.items())
def ham(F,wt,sig):
    byl={}
    for (l,m),c in F.items():
        if c==0: continue
        for k in supp(l,m):
            v=wt.I[k]**(-s)*wt.Wk(k,supp(l,m))*abs(c)**s*math.exp(s*sig*(sum(map(abs,l))+sum(m)))
            byl.setdefault(l,{}); byl[l][k]=byl[l].get(k,0)+v
    return sum(wt.g(l)*max(d.values()) for l,d in byl.items())
def rnd(nt,L=2,Mm=2,scale=1.0):
    F={}
    for _ in range(nt):
        l=tuple(random.choice([0,0,0,1,-1,2,-2][:3+2*L]) for _ in range(N)); m=tuple(random.choice([0,0,0,1,2][:3+Mm]) for _ in range(N))
        F[(l,m)]=scale*10**random.uniform(-3,0)*cmath.exp(1j*random.uniform(0,6.28))
    return F
def expser(a,sgn,Q=5):
    # e^{sgn i a}-1 truncated
    res={}; p=one; f=1.0
    for q in range(1,Q+1):
        p=mul(p,a); f*=q
        res=addser(res,p,(sgn*1j)**q/f)
    return res
def compose(w,a,b,Q=5):
    ep=[expser(x,1,Q) for x in a]; em=[expser(x,-1,Q) for x in a]
    out=[]
    for F in w:
        R={}
        for (l,m),c in F.items():
            P={(l,zero):c}
            for j in range(N):
                fac=addser(one, ep[j] if l[j]>0 else em[j])
                for _ in range(abs(l[j])): P=mul(P,fac)
                yb=addser({(zero,e(j)):1.0},b[j])
                for _ in range(m[j]): P=mul(P,yb)
            R=addser(R,P)
        out.append(R)
    return out
worst={}
def rec(name,ratio):
    worst[name]=max(worst.get(name,0),ratio)
for trial in range(400):
    wt=W(); sig=random.choice([0,0.3,0.7]); 
    sites=[0,1,2]
    # (B.3)
    w=[rnd(2) for _ in range(3)]; w2=[rnd(2) for _ in range(3)]
    M=[[rnd(1) for _ in range(3)] for _ in range(3)]
    Mw=[]
    for i in range(3):
        R={}
        for i2 in range(3): R=addser(R,mul(M[i][i2],w[i2]))
        Mw.append(R)
    rec('(B.3) matrix',famnorm(Mw,sites,wt,sig)/(matnorm(M,sites,sites,wt,sig)*famnorm(w,sites,wt,sig)))
    rec('(B.3) product',famnorm([mul(w[i],w2[i]) for i in range(3)],sites,wt,sig)/(famnorm(w,sites,wt,sig)*famnorm(w2,sites,wt,sig)))
    # (B.7)
    F=rnd(6); d=random.choice([1.0,0.5,0.1])
    fk=[{} for _ in range(3)]; hk=[{} for _ in range(3)]
    for (l,m),c in F.items():
        for k in range(3):
            if m[k]>0:
                mm=tuple(x-(1 if i==k else 0) for i,x in enumerate(m)); fk[k][(l,mm)]=fk[k].get((l,mm),0)+m[k]*c/wt.I[k]
            if l[k]!=0: hk[k][(l,m)]=hk[k].get((l,m),0)-1j*l[k]*c/wt.I[k]
    XF=fk+hk; st=[0,1,2,0,1,2]
    hs=ham(F,wt,sig)
    if hs>0:
        rec('(B.7) 1st',famnorm(XF,st,wt,sig)/((4/d)*ham(F,wt,sig+d)))
        rec('(B.7) 2nd',hs/(3*famnorm(XF,st,wt,sig)))
    # Lemma 21: normalise (a,b) to |.|=u with c_s u = s d/2
    if trial<150:
        d=random.choice([1.0,0.5]); ab=[rnd(1,1,1) for _ in range(6)]
        nab=famnorm(ab,st,wt,sig); u=s*d/(2*cs)
        lam=(u/nab)**(1/s)
        ab=[{k:v*lam for k,v in x.items()} for x in ab]
        w=[rnd(2) for _ in range(3)]
        wc=compose(w,ab[:3],ab[3:],Q=3)
        diff=[addser(wc[i],w[i],-1.0) for i in range(3)]
        rec('Lemma 21 |w o T|',famnorm(wc,sites,wt,sig)/(2*famnorm(w,sites,wt,sig+d)))
        rec('Lemma 21 |w o T-w|',famnorm(diff,sites,wt,sig)/((2*cs*u/(s*d))*famnorm(w,sites,wt,sig+d)))
    # Lemma 25
    eps=(0.25*random.uniform(0.2,1))**(1/s); kap=eps*random.uniform(0,1)**5
    c=[kap*random.uniform(-1,1) for _ in range(3)]
    f=rnd(6,2,2)
    fl={k:v for k,v in f.items() if sum(k[1])<=1 and k!=(zero,zero)}; fh={k:v for k,v in f.items() if sum(k[1])>=2}
    def S(F):
        R={}
        for (l,m),cc in F.items():
            P={(l,zero):cc/eps}
            for j in range(3):
                for _ in range(m[j]): P=mul(P,{(zero,zero):c[j],(zero,e(j)):eps})
            R=addser(R,P)
        return R
    if fl: rec('Lemma 25 (1)',ham(S(fl),wt,sig)/(2*eps**-s*ham(fl,wt,sig)))
    if fh:
        SS=S(fh); lo={k:v for k,v in SS.items() if sum(k[1])<=1}; hi={k:v for k,v in SS.items() if sum(k[1])>=2}
        if kap>0: rec('Lemma 25 (2)',ham(lo,wt,sig)/((2*kap**s+eps**-s*kap**(2*s))*ham(fh,wt,sig)))
        rec('Lemma 25 (3)',ham(hi,wt,sig)/(4*eps**s*ham(fh,wt,sig)))
for k,v in worst.items(): print(f'{k:<24} largest ratio lhs/rhs = {v:.4f}', 'OK' if v<=1+1e-9 else 'VIOLATED')
# (B.13) and Lemma 24(b): see lemma24_b13.py (logarithms, no underflow)
