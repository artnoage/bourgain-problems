# Random tests of (4.2),(4.3),(4.6),(4.7),(4.8) with exact-coefficient sparse series, high precision.
import random, math
import mpmath as mp
mp.mp.dps=260
s=mp.mpf(1)/10
cs=mp.nsum(lambda q: mp.factorial(q)**(-s),[1,300]) if False else sum(mp.factorial(q)**(-s) for q in range(1,400))
c1=s/(4*cs); c2=c1/8
random.seed(5)
def add(A,B,c=1):
    R=dict(A)
    for k,v in B.items():
        R[k]=R.get(k,mp.mpf(0))+c*v
    return {k:v for k,v in R.items() if v!=0}
def mul(A,B):
    R={}
    for (l,m),v in A.items():
        for (l2,m2),v2 in B.items():
            k=(tuple(a+b for a,b in zip(l,l2)),tuple(a+b for a,b in zip(m,m2)))
            R[k]=R.get(k,mp.mpf(0))+v*v2
    return R
class Sys:
    def __init__(s_,N,I,p,tau_g):
        s_.N=N; s_.I=I; s_.p=p; s_.gg=tau_g
    def g(self,l):
        S=[j for j in range(self.N) if l[j]!=0]
        if not S: return mp.mpf(1)
        return max(self.p[j] for j in S)*max(self.gg[j] for j in S)
    def W(self,k,S):
        return max((self.I[k]/self.I[j])**(s/2) for j in set(S)|{k})
    def supp(self,key):
        l,m=key; return [j for j in range(self.N) if l[j]!=0 or m[j]!=0]
    def deg(self,key):
        l,m=key; return sum(abs(x) for x in l)+sum(m)
    # family: list of (site, series)
    def fam(self,w,sig):
        ls={}
        for i,(k,F) in enumerate(w):
            for key,v in F.items():
                x=self.W(k,self.supp(key))*abs(v)**s*mp.e**(s*sig*self.deg(key))
                ls.setdefault(key[0],{}).setdefault(i,mp.mpf(0)); ls[key[0]][i]+=x
        return sum(self.g(l)*max(d.values()) for l,d in ls.items()) if ls else mp.mpf(0)
    def mat(self,M,rows,cols,sig):   # M[(i,j)] series; rows, cols lists of sites
        ls={}
        for (i,j),F in M.items():
            for key,v in F.items():
                x=self.W(rows[i],set(self.supp(key))|{cols[j]})*abs(v)**s*mp.e**(s*sig*self.deg(key))
                ls.setdefault(key[0],{}).setdefault(i,mp.mpf(0)); ls[key[0]][i]+=x
        return sum(self.g(l)*max(d.values()) for l,d in ls.items()) if ls else mp.mpf(0)
    def ham(self,F,sig):
        ls={}
        for key,v in F.items():
            for k in self.supp(key):
                x=self.I[k]**(-s)*self.W(k,self.supp(key))*abs(v)**s*mp.e**(s*sig*self.deg(key))
                ls.setdefault(key[0],{}).setdefault(k,mp.mpf(0)); ls[key[0]][k]+=x
        return sum(self.g(l)*max(d.values()) for l,d in ls.items()) if ls else mp.mpf(0)
    def dth(self,F,k):
        return {key:v*mp.mpc(0,key[0][k]) for key,v in F.items() if key[0][k]!=0}
    def dy(self,F,k):
        R={}
        for (l,m),v in F.items():
            if m[k]>0:
                mm=list(m); mm[k]-=1; R[(l,tuple(mm))]=v*m[k]
        return R
    def XF(self,F):
        w=[]
        for k in range(self.N):
            w.append((k,{a:b/self.I[k] for a,b in self.dy(F,k).items()}))
        for k in range(self.N):
            w.append((k,{a:-b/self.I[k] for a,b in self.dth(F,k).items()}))
        return w
    def pb(self,F,G):
        R={}
        for k in range(self.N):
            R=add(R,mul(self.dth(F,k),self.dy(G,k)),1/self.I[k])
            R=add(R,mul(self.dy(F,k),self.dth(G,k)),-1/self.I[k])
        return R
def rl(N,L): return tuple(random.choice([0]*2+list(range(-L,L+1))) for _ in range(N))
def rm(N,L): return tuple(random.choice([0]*3+list(range(0,L+1))) for _ in range(N))
def rs(N,n,L,scale=40):
    F={}
    for _ in range(n):
        F[(rl(N,L),rm(N,2))]=mp.mpc(random.uniform(-1,1),random.uniform(-1,1))*mp.mpf(10)**(-random.uniform(0,scale))
    return F
def rsys(N):
    M=random.choice([0,5,30])
    I=[mp.mpf(random.uniform(.5,1))*mp.mpf(j+1)**(-M) for j in range(N)]
    if random.random()<.5: random.shuffle(I)
    return Sys(N,I,[mp.mpf(random.choice([1,j+1,1000])) for j in range(N)],[mp.mpf(random.choice([1,1,10**6])) for j in range(N)])
bad=0; T=0; mx={}
def chk(name,lhs,rhs):
    global bad,T
    T+=1
    r=lhs/rhs if rhs!=0 else mp.mpf(0)
    mx[name]=max(mx.get(name,mp.mpf(0)),r)
    if lhs>rhs*(1+mp.mpf(10)**(-50)): bad+=1; print("VIOLATION",name,mp.nstr(r,5))
for trial in range(150):
    N=random.choice([1,2,3,4]); S=rsys(N)
    # (4.2)
    A=[j for j in range(N) if random.random()<.4]; B=[j for j in range(N) if random.random()<.4]; j=random.randrange(N); k=random.choice(A+[j])
    chk("(4.2)",S.W(j,A+B),S.W(j,A)*S.W(k,B))
    # (4.3)
    nr=random.choice([1,2,3]); nc=random.choice([1,2,3]); rows=[random.randrange(N) for _ in range(nr)]; cols=[random.randrange(N) for _ in range(nc)]
    M={(i,j):rs(N,random.choice([1,2,3]),2) for i in range(nr) for j in range(nc)}
    w=[(cols[j],rs(N,random.choice([1,2,3]),2)) for j in range(nc)]
    Mw=[]
    for i in range(nr):
        R={}
        for j in range(nc): R=add(R,mul(M[(i,j)],w[j][1]))
        Mw.append((rows[i],R))
    sig=mp.mpf(random.choice([0,.5,1]))
    chk("(4.3)mat",S.fam(Mw,sig),S.mat(M,rows,cols,sig)*S.fam(w,sig))
    w2=[(cols[j],rs(N,2,2)) for j in range(nc)]
    chk("(4.3)prod",S.fam([(cols[j],mul(w[j][1],w2[j][1])) for j in range(nc)],sig),S.fam(w,sig)*S.fam(w2,sig))
    # (4.6)
    F=rs(N,4,3); d=mp.mpf(random.choice([1,.3,.05,.001])); 
    chk("(4.6)a",S.fam(S.XF(F),sig),4/d*S.ham(F,sig+d)); chk("(4.6)b",S.ham(F,sig),3*S.fam(S.XF(F),sig))
    # bracket (first order part of (4.8)): [[{G,F}]]_sig <= C d^-3 ...
    G=rs(N,4,3)
    chk("(4.8) first order, C=7913",S.ham(S.pb(G,F),mp.mpf(.4)),7913*d**-3*S.ham(F,mp.mpf(.4)+3*d)*S.ham(G,mp.mpf(.4)+3*d))
print("tests",T,"violations",bad)
for a,b in mx.items(): print(f"  max ratio lhs/rhs {a:35s} {mp.nstr(b,6)}")
