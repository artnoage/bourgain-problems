# Exact check (rational arithmetic): (i) the lift is multiplicative with sign +;
# (ii) the chain of Section 4 along random words with five letters, both determinants:
#      N_i = O_(l_i)^(-1) N^, e~ L_(i+1) = L_i, Dir(l_i~ L_i) = N^,
#      and l_i~ L_i is the same affine p-plane m(x)+N^ for every i.
from fractions import Fraction as F
import random
random.seed(402)
def rnd(k=6): return F(random.randint(-k,k), random.randint(1,k))
def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def mv(A,v): return [sum(a*b for a,b in zip(r,v)) for r in A]
def T(A): return [list(c) for c in zip(*A)]
def dot(u,v): return sum(a*b for a,b in zip(u,v))
def refl(v):
    n=len(v); s=dot(v,v)
    return [[F(int(i==j))-2*v[i]*v[j]/s for j in range(n)] for i in range(n)]
def rank(M):
    M=[r[:] for r in M]; r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)):
            if M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
        if r==len(M): break
    return r
def same(A,B): return rank(A)==rank(B)==rank(A+B)
def nz(d):
    while True:
        v=[rnd() for _ in range(d)]
        if dot(v,v)!=0: return v
def J(v): s=dot(v,v); return [a/s for a in v]
def vv(x): return x+[dot(x,x),F(1)]
def D(x,h): return h+[2*dot(x,h),F(0)]
def lift(g):
    p,lam,O,q=g; d=len(p)
    def f(w):
        x,s,t=w[:d],w[d],w[d+1]
        x,s=[a-t*b for a,b in zip(x,q)], s-2*dot(x,q)+t*dot(q,q)     # translation by -q
        s,t=t,s                                                     # J
        x,s,t=mv(O,x), lam*s, t/lam                                 # similarity
        x,s=[a+t*b for a,b in zip(x,p)], s+2*dot(x,p)+t*dot(p,p)    # translation by p
        return x+[s,t]
    return f
def act(g,x):
    p,lam,O,q=g; return [a+lam*b for a,b in zip(p,mv(O,J([u-w for u,w in zip(x,q)])))]
def inv(g): p,lam,O,q=g; return (q,lam,T(O),p)
def comp(g,h):
    p1,l1,O1,q1=g; p2,l2,O2,q2=h; e=[a-b for a,b in zip(p2,q1)]
    return (act(g,p2), l1*l2/dot(e,e), mm(mm(O1,refl(e)),O2), act(inv(h),q1))
def orth(d,k):
    O=eye(d)
    for _ in range(k): O=mm(O,refl(nz(d)))
    return O
def rg(d): return (nz(d), F(random.randint(1,5),random.randint(20,60)), orth(d,random.choice([1,2])), nz(d))
cnt={}
def ck(n,b): cnt.setdefault(n,[0,0]); cnt[n][0]+=1; cnt[n][1]+= (not b)
for p,reps in ((2,12),(3,5)):
    d=2*p+1
    for _ in range(reps):
        word=[rg(d) for _ in range(5)]
        l=[word[0]]
        for e in word[1:]: l.append(comp(l[-1],e))
        for i in range(4):
            a,b,c=lift(l[i]),lift(word[i+1]),lift(l[i+1])
            for _ in range(d+3):
                w=[rnd() for _ in range(d+2)]
                ck(f'd={d} lift(l_i)lift(e)=+lift(l_(i+1))', a(b(w))==c(w))
        Nh=[nz(d) for _ in range(p)]
        while rank(Nh)<p: Nh=[nz(d) for _ in range(p)]
        x=nz(d); xs=[None]*5; xs[4]=x
        for i in range(3,-1,-1): xs[i]=act(word[i+1],xs[i+1])
        N=[[mv(T(g[2]),n) for n in Nh] for g in l]
        ys=[g[3] for g in l]
        L=[[vv(ys[i])]+[D(ys[i],n) for n in N[i]]+[vv(xs[i])] for i in range(5)]
        for i in range(4):
            e=lift(word[i+1]); ck(f'd={d} e~L_(i+1)=L_i along a word', same([e(w) for w in L[i+1]],L[i]))
        for i in range(5):
            # Dir(l_i~ L_i) = N^ exactly
            M=[lift(l[i])(w) for w in L[i]]
            o=[F(0)]*d+[F(1),F(0)]
            ck(f'd={d} o in l_i~L_i', rank(M+[o])==rank(M))
            tgt=[n+[F(0),F(0)] for n in Nh]
            # o is in M, so the second-last coordinate of a target vector does not matter
            ck(f'd={d} Dir(l_i~L_i)=N^', all(rank(M+[t])==rank(M) for t in tgt))
            # l_i~ L_i is the affine p-plane m(x)+N^ for every i
            z=act(l[4],x)
            ck(f'd={d} l_i~L_i = plane m(x)+N^', same(M,[vv(z),o]+[D(z,n) for n in Nh]))
bad=0
for k,v in cnt.items(): print(f'{k:45s} tests {v[0]:5d} failures {v[1]}'); bad+=v[1]
print('TOTAL failures',bad)
