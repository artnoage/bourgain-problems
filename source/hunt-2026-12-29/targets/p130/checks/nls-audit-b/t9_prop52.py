# Proposition 5.2(d): test of |q'^lambda|_[j] <= 2*4^|lambda| I_j^{1/2} j^{3/2} Pi(lambda)^{-3/2} for families g satisfying (5.10)
import itertools, math, random
random.seed(8)
def mul(A,B):
    R={}
    for a,x in A.items():
        for b,y in B.items():
            k=tuple(i+j for i,j in zip(a,b)); R[k]=R.get(k,0)+x*y
    return R
def conj(A): return {tuple(-i for i in a):x.conjugate() for a,x in A.items()}
mx=0; mxd=0
for tr in range(300):
    N=random.choice([2,3,4,5]); M=random.choice([4,8,16,30])
    I=[random.uniform(.5,1)*(j+1)**(-M) for j in range(N)]
    eps=.1
    ls=[tuple(random.choice([0,0,0,1,-1,2]) for _ in range(N)) for _ in range(4)]
    g=[{} for _ in range(N)]
    for l in ls:
        S=[j for j in range(N) if l[j]]
        w=math.exp(sum(map(abs,l))/2)*max([j+1 for j in S]+[1])
        for k in range(N):
            c=max(math.sqrt(I[k]/I[j]) for j in S+[k])
            g[k][l]=g[k].get(l,0)+eps/len(ls)/w/c*random.choice([1,-1,1j])
    q=[]
    for k in range(N):
        e=[0]*N; e[k]=-1; e=tuple(e)
        d={e:1+0j}
        for l,x in g[k].items():
            kk=tuple(i+j for i,j in zip(e,l)); d[kk]=d.get(kk,0)+x
        q.append({a:x*math.sqrt(I[k]) for a,x in d.items()})
    for _ in range(6):
        deg=random.choice([3,4]); idx=[random.randrange(N) for _ in range(deg)]
        P={(0,)*N:1+0j}
        for i in idx: P=mul(P,q[i] if random.random()<.5 else conj(q[i]))
        Pi=math.prod(i+1 for i in idx)
        for j in range(N):
            lhs=sum(abs(x) for a,x in P.items() if a[j]!=0)
            rhs=2*4**deg*math.sqrt(I[j])*(j+1)**1.5*Pi**-1.5
            mx=max(mx,lhs/rhs)
    for k in range(N):
        for j in range(N):
            lhs=sum(abs(x) for a,x in q[k].items() if a[j]!=0); mxd=max(mxd,lhs/(2*min(math.sqrt(I[k]),math.sqrt(I[j]))))
print("monomial bound: max ratio",mx,"  |q'_k|_[j]<=2min: max ratio",mxd)
