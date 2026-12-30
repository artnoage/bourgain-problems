# brute force check of Lemma 10.1 for j=3,4,5: k_l != 0 for some |l|>N, Omega=0, momentum 0  ==>  mu_3 >= sqrt(N)/j and mu_2 >= N/(2j)
import itertools, math, collections
for j,L in [(3,20),(4,11),(5,7)]:
    groups=collections.defaultdict(list)
    for n in itertools.combinations_with_replacement(range(-L,L+1),j):
        groups[(sum(n),sum(a*a for a in n))].append(n)
    w3=w2=99; cnt=0
    for g in groups.values():
        for n in g:
            for m in g:
                if n>=m: continue
                c=collections.Counter(n); c.subtract(collections.Counter(m))
                lmax=max(abs(l) for l,x in c.items() if x!=0); N=lmax-1
                if N<1: continue
                cnt+=1
                mu=sorted([abs(a) for a in n+m],reverse=True)
                w3=min(w3,mu[2]/math.sqrt(N)); w2=min(w2,mu[1]/N)
    print("j",j,"pairs",cnt,"min mu3/sqrt(N)",round(w3,3),">= 1/j =",round(1/j,3),"; min mu2/N",round(w2,3),">= 1/(2j) =",round(1/(2*j),3))
