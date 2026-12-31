# The factor of (3.5) which vanishes does not depend on G: exact test (integers), d=2 and d=3.
# For triples n,m with equal sums and equal second moments, D_jl(G) = U(e) * V(j,l), where e in Z/3 is a class of the pairs (j,l)
# (each class contains each j and each l once) and V does not depend on G. So D_jl(G)/D_jl(xi x xi) depends only on the class e, and
# the sum over a class of 1/D_jl(xi x xi) is 0 by the identity for d=1.  Reduction of Lemma 3.4 to d=1.
import itertools, random
from fractions import Fraction as Fr
random.seed(3)
def run(d,box,trials):
    pts=list(itertools.product(range(-box,box+1),repeat=d))
    table={}
    for t in itertools.combinations_with_replacement(pts,3):
        s=tuple(sum(p[i] for p in t) for i in range(d))
        q=tuple(sum(p[i]*p[j] for p in t) for i in range(d) for j in range(i,d))
        table.setdefault((s,q),[]).append(t)
    pairs=[(a,b) for v in table.values() for a,b in itertools.combinations(v,2) if not set(a)&set(b)]
    ok=bad=skipped=0
    random.shuffle(pairs)
    for n,m in pairs[:trials]:
        while True:
            A=[[random.randint(-9,9) for _ in range(d)] for _ in range(d)]
            G=[[A[i][j]+A[j][i] for j in range(d)] for i in range(d)]           # any symmetric matrix, also indefinite
            xi=[random.randint(-9,9) for _ in range(d)]
            f=lambda p:sum(x*y for x,y in zip(xi,p))
            b=lambda u,v:sum(G[i][j]*u[i]*v[j] for i in range(d) for j in range(d))
            sub=lambda u,v:[x-y for x,y in zip(u,v)]
            D=[[b(sub(n[(j+1)%3],m[l]),sub(n[(j+2)%3],m[l])) for l in range(3)] for j in range(3)]
            E=[[(f(n[(j+1)%3])-f(m[l]))*(f(n[(j+2)%3])-f(m[l])) for l in range(3)] for j in range(3)]
            if all(all(r) for r in D) and all(all(r) for r in E): break
        if sum(Fr(1,x) for r in D for x in r)!=0: bad+=1; continue
        good=False
        for perm in itertools.permutations(range(3)):                           # numbering of the m_l
            for sgn in (1,-1):
                cl=[[(j+sgn*perm[l])%3 for l in range(3)] for j in range(3)]
                if all(len({Fr(D[j][l],E[j][l]) for j in range(3) for l in range(3) if cl[j][l]==e})==1 for e in range(3)) \
                   and all(sum(Fr(1,E[j][l]) for j in range(3) for l in range(3) if cl[j][l]==e)==0 for e in range(3)): good=True
        ok+=good; bad+=(not good)
    print(f"d={d}, box={box}: {len(pairs)} pairs of disjoint triples; tested {min(trials,len(pairs))}: reduction to d=1 confirmed {ok}, failed {bad}")
run(2,2,3000); run(2,3,3000); run(3,1,3000)
