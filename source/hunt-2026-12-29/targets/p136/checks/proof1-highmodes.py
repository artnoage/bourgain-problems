# brute force check of the combinatorial claim in 9.2: (n,m) resonant sextuple, k_l != 0 for some |l| > N  ==>  mu_3 >= sqrt(N)/2
import itertools, math, collections
L=26
groups=collections.defaultdict(list)
for n in itertools.combinations_with_replacement(range(-L,L+1),3):
    groups[(sum(n),sum(a*a for a in n))].append(n)
worst=10; cnt=0
for g in groups.values():
    for n in g:
        for m in g:
            c=collections.Counter(n); c.subtract(collections.Counter(m))
            ls=[abs(l) for l,x in c.items() if x!=0]
            if not ls: continue
            lmax=max(ls); N=lmax-1
            if N<1: continue
            cnt+=1
            mu=sorted([abs(a) for a in n+m],reverse=True)
            ratio=mu[2]/math.sqrt(N)
            if ratio<worst: worst=ratio; arg=(n,m,N)
print("nontrivial resonant pairs:",cnt,"min mu_3/sqrt(N) =",worst,"at",arg,"(claim: >= 0.5)")
