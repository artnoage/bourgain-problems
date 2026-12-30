# Section 8, Step 4: for every set partition pi of {1..n} (n=4,5) into independent groups, take centred matrices W_m
# that depend only on the variable of their group, and compare the summand with the claim. Exact finite expectations.
import numpy as np, itertools
rng=np.random.default_rng(1); N=3; S=3
def partitions(s):
    if not s: yield []; return
    a,rest=s[0],s[1:]
    for p in partitions(rest):
        yield [[a]]+p
        for i in range(len(p)): yield p[:i]+[[a]+p[i]]+p[i+1:]
H=rng.normal(size=(N,N)); H=H+H.T
def summand(n,pi):
    g={m:i for i,b in enumerate(pi) for m in b}
    prob=[(lambda q:q/q.sum())(rng.random(S)) for _ in pi]
    W={}
    for m in range(1,n+1):
        w=rng.normal(size=(S,N,N)); w-=np.einsum('s,sij->ij',prob[g[m]],w); W[m]=w
    def E(ms):
        tot=np.zeros((N,N))
        for st in itertools.product(range(S),repeat=len(pi)):
            pr=np.prod([prob[i][st[i]] for i in range(len(pi))])
            A=W[ms[0]][st[g[ms[0]]]]
            for m in ms[1:]: A=A@H@W[m][st[g[m]]]
            tot+=pr*A
        return tot
    r=range(1,n+1); full=E(list(r))
    if n==4: return full, full-E([1,2])@H@E([3,4])
    return full, full-E([1,2])@H@E([3,4,5])-E([1,2,3])@H@E([4,5])
for n in (4,5):
    ok=True; surv=[]
    for pi in partitions(list(range(1,n+1))):
        full,s=summand(n,pi); g={m:i for i,b in enumerate(pi) for m in b}
        if g[1]==g[n] and all(len(b)>1 for b in pi): continue
        zero=np.abs(s).max()<1e-10
        if zero: continue
        surv.append('|'.join(''.join(map(str,sorted(b))) for b in sorted(pi)))
        ok&=np.abs(s-full).max()<1e-10
    print('n=%d'%n,'partitions with 1,n separated or a singleton whose summand is not 0:',sorted(surv),' summand = full expectation:',ok)
