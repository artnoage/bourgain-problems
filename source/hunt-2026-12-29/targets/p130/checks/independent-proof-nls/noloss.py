# randomized test of Lemma 5: quasi-norm of {B,F} (s-th powers of multiplicities) against N_{sigma+delta}(B) * N_sigma(nu_1^{2s}|F|^s), F low-high
import random, math, time, sys
from collections import defaultdict, Counter
random.seed(2026)
s=.4; sigma=0.5; delta=0.5
def lab(m): return sorted((x[0] for x in m.elements()),reverse=True)
def lh(m):
    l=lab(m); return l[0]**2>4*sum(x*x for x in l[1:])
def key(m): return tuple(sorted(m.items()))
def N(fam,g,sig):
    O=defaultdict(lambda: defaultdict(float)); R=defaultdict(float)
    for k,v in fam.items():
        m=Counter(dict(k)); d=sum(m.values()); gm=1
        for x,c in m.items(): gm*=g[x[0]]**c
        for x in m:
            R[x]+=gm/g[x[0]]**2*math.exp(sig*(d-2))*v
            for y in m:
                if y==x and m[x]<2: continue
                o=m.copy(); o[x]-=1; o[y]-=1; o=+o
                O[key(o)][x]+=v
    t=0
    for o,dd in O.items():
        w=1; n=0
        for x,c in o: w*=g[x[0]]**c; n+=c
        t+=w*math.exp(sig*n)*max(dd.values())
    return t+max(R.values())
T0=time.time(); best=0; cnt=0; rec=None
while time.time()-T0<float(sys.argv[1]):
    J=random.choice([6,20,80]); g={j:0.3*j**-random.choice([1.2,2,3]) for j in range(1,J+1)}
    F={}; B={}
    for _ in range(random.choice([1,2,6,15])):
        h=random.randint(max(3,J//2),J); m=Counter({(h,random.choice([1,-1])):1})
        budget=h*h/4-1
        while budget>1 and random.random()<0.97:
            j=min(int(math.sqrt(budget)),max(1,int(random.expovariate(1/random.choice([.5,2,6]))))) 
            c=random.randint(1,max(1,min(25,int(budget/j/j*random.random())))); m[(j,random.choice([1,-1]))]+=c; budget-=c*j*j
            if sum(m.values())>60: break
        if sum(m.values())<2 or not lh(m): continue
        F[key(m)]=random.random()
    labs=[x for k in F for x,_ in k]
    if not labs: continue
    for _ in range(random.choice([1,3,10,30])):
        m=Counter(); x=random.choice(labs); m[(x[0],-x[1])]+=1
        for _ in range(random.choice([1,2,3,5])): m[(random.randint(1,J),random.choice([1,-1]))]+=1
        B[key(m)]=random.random()
    res=defaultdict(float)
    for kb,vb in B.items():
        mb=Counter(dict(kb))
        for kf,vf in F.items():
            mf=Counter(dict(kf))
            for x in mb:
                y=(x[0],-x[1])
                if y in mf:
                    r=mb.copy(); r[x]-=1; r2=mf.copy(); r2[y]-=1; q=+(r+r2)
                    if sum(q.values())>=2: res[key(q)]+=(mb[x]*mf[y])**s*vb*vf
    if not res: continue
    F2={k:v*max(x[0] for x,_ in k)**(2*s) for k,v in F.items()}
    ratio=N(res,g,sigma)/(N(B,g,sigma+delta)*N(F2,g,sigma)); cnt+=1
    if ratio>best: best=ratio; rec=(J,len(F),len(B),max(sum(c for _,c in k) for k in F))
print('trials',cnt,'max ratio',best,rec)
