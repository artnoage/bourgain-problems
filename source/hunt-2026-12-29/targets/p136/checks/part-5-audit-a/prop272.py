# Proposition 27.2 and (27.4): coefficient of monomials of degree 6 in (1/2){H_4,chi_2}: brackets of polynomials (own code) against formula (27.4); with and without truncation of the inner index.
from poly import *
import random, sys
random.seed(5)
from math import sqrt
def chi2(A,lam,G):
    R={}
    for k,c in H4(A,lam).items():
        O=Om(G,k)
        if set(k[0])==set(k[1]) and sorted(k[0])==sorted(k[1]): 
            assert O==0; continue
        assert O!=0,('non-trivial resonant quadruple',k)
        R[k]=cmul(c,(Fr(0),1/Fr(O)))
    return R
def coeff_274(k,G,lam,inside):
    # half the sum (27.4) over the different ordered sextuples which give the monomial k; inside(l) = is l allowed
    n0,m0=k; d=len(n0[0]); tot=Fr(0)
    for n in set(itertools.permutations(n0)):
        for m in set(itertools.permutations(m0)):
            l=tuple(n[0][i]+n[1][i]-m[0][i] for i in range(d))
            if not inside(l): continue
            V1=((n[0],n[1]),(m[0],l)); V2=((l,n[2]),(m[1],m[2]))
            for V,s in ((V1,1),(V2,-1)):
                if sorted(V[0])!=sorted(V[1]): tot+=Fr(s)/Om(G,V)
    return Fr(lam)**2*tot/2
def cmp(A,lam,G):
    P=scale(bracket(H4(A,lam),chi2(A,lam,G)),Fr(1,2)); S=set(A); n=0
    for k in allmono(A,3):
        c=coeff_274(k,G,lam,lambda l:l in S); p=P.get(k,(0,0)); assert p[1]==0 and p[0]==c,(k,p,c); n+=1
    return n
def rG(d):
    while True:
        g=[[Fr(random.randint(-10**4,10**4),random.randint(1,10**4)) for _ in range(d)] for _ in range(d)]
        for i in range(d):
            g[i][i]=abs(g[i][i])+3
            for j in range(i): g[i][j]=g[j][i]=g[i][j]%1
        return g
# 1. brackets against (27.4) for random finite sets of modes
for d,sz,R in ((1,8,6),(2,9,2),(3,9,1)):
    for _ in range(3):
        pts=list(itertools.product(range(-R,R+1),repeat=d)); A=random.sample(pts,sz); lam=random.choice([1,-1,2,Fr(3,7)])
        print('d',d,'set of',sz,'modes: monomials of degree 6 compared:',cmp(A,lam,rG(d))); sys.stdout.flush()
# 2. all resonant sextuples without common index in a ball |n|<=N: full sum and truncated sum
for d,N in ((1,30),(2,6),(3,2)):
    G=rG(d); r=int(N)
    pts=[p for p in itertools.product(range(-r,r+1),repeat=d) if sum(x*x for x in p)<=N*N]
    buck=defaultdict(list)
    for t in itertools.combinations_with_replacement(pts,3):
        buck[(tuple(sum(q[i] for q in t) for i in range(d)),tuple(sum(q[i]*q[j] for q in t) for i in range(d) for j in range(i,d)))].append(t)
    tot=0; bad=0; mr=99; msec=99; nz_small=0; ex=None
    for l in buck.values():
        for n,m in itertools.combinations(l,2):
            if set(n)&set(m): continue
            tot+=1; k=(n,m)
            if d==2 and tot%7: continue
            assert coeff_274(k,G,1,lambda l:True)==0
            c=coeff_274(k,G,1,lambda l:sum(x*x for x in l)<=N*N)
            if c!=0:
                bad+=1; mods=sorted((sum(x*x for x in q) for q in n+m),reverse=True)
                x=sqrt(mods[0])/N; y=sqrt(mods[1])/N
                if x<mr: mr=x; ex=k
                msec=min(msec,y)
                assert x>1/3 and y>1/15
    print('d',d,'N',N,'resonant sextuples without common index:',tot,'(tested: all, or every 7th); full coefficient always 0; truncated coefficient non-zero:',bad,'min |p1|/N among these:',round(mr,3),'min |p2|/N:',round(msec,3),ex); sys.stdout.flush()
