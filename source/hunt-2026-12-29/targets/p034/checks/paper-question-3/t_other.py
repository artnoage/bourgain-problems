"""Cheap checks outside of Sections 5-7: Lemma 4.1, Lemma 4.3 (sum over good orderings <= n!), partition in Cor. 11.2."""
import itertools, math, random
from fractions import Fraction as Q
rng=random.Random(2)
# Lemma 4.3 over F_2 and F_3
def span(vs,p,n):
    S={(0,)*n}
    for v in vs: S={tuple((a+k*b)%p for a,b in zip(s,v)) for s in S for k in range(p)}
    return S
worst=0
for p,n in ((2,2),(2,3),(2,4),(3,2),(3,3)):
    for rep in range(12):
        N=rng.randint(3,6); allv=[v for v in itertools.product(range(p),repeat=n) if any(v)]
        E=[rng.choice(allv) for _ in range(N)]     # repetitions allowed, as in the paper
        a=0; tot=0
        cache={}
        for pi in itertools.permutations(range(N)):
            R=frozenset(pi[:pi.index(a)])
            if R not in cache:
                s=span([E[i] for i in R],p,n)
                if E[a] in s: cache[R]=0
                else:
                    big=span([E[i] for i in R]+[E[a]],p,n); cache[R]=sum(1 for b in range(N) if E[b] in big and E[b] not in s)
            tot+=cache[R]
        assert tot<=math.factorial(N),(p,n,E); worst=max(worst,tot/math.factorial(N))
print('Lemma 4.3: max of sum/n! =',worst)
# Lemma 4.1 in F_2^n, Z_4, Z_6 by exact enumeration
def sub_gen(els,mods):
    S={(0,)*len(mods)}; fr=[(0,)*len(mods)]
    while fr:
        x=fr.pop()
        for e in els:
            y=tuple((a+b)%m for a,b,m in zip(x,e,mods))
            if y not in S: S.add(y); fr.append(y)
    return S
def w(S,mods):
    # int prod (1+Re b) dx = sum over n in {-1,0,1}^S, sum n_b b = 0, of 2^{-|n|}
    c={(0,)*len(mods):Q(1)}
    for b in S:
        d={}
        for x,v in c.items():
            for s,wt in ((0,Q(1)),(1,Q(1,2)),(-1,Q(1,2))):
                y=tuple((a+s*e)%m for a,e,m in zip(x,b,mods)); d[y]=d.get(y,0)+v*wt
        c=d
    return c.get((0,)*len(mods),Q(0))
mn=9
for mods in ((2,2,2),(4,2),(6,),(3,3),(2,2,2,2),(12,)):
    G=[v for v in itertools.product(*[range(m) for m in mods]) if any(v)]
    for rep in range(8):
        A=rng.sample(G,min(len(G),5)); a=A[0]; rest=A[1:]
        t=[Q(rng.randint(0,8),16) for _ in A]
        R0=Q(0);D=Q(0);P=Q(0)
        for mask in itertools.product((0,1),repeat=len(rest)):
            S=[b for b,x in zip(rest,mask) if x]
            pr=Q(1); pr2=Q(1)
            for x,tb in zip(mask,t[1:]): pr*=tb if x else 1-tb; pr2*=2*tb if x else 1-2*tb
            wS=w(S,mods); wSa=w(S+[a],mods); R0+=pr*wS; D+=pr*(wSa-wS)
            if a in sub_gen(S,mods): P+=pr2
        lhs=D/(R0+t[0]*D)
        assert lhs<=P,(mods,A,t); mn=min(mn,float(P-lhs))
print('Lemma 4.1: min of right side - left side =',mn)
# Corollary 11.2: every element of D_r(q) gets a u, sums over blocks are unique
for q,r,top in ((2,1,9),(3,1,8),(2,2,20),(3,2,19)):
    L=2*r*r+1
    def reps(js):
        out={0}
        for s in range(1,r+1):
            for c in itertools.combinations_with_replacement(js,s):
                for e in itertools.product((1,-1),repeat=s): out.add(sum(x*q**j for x,j in zip(e,c)))
        return out
    for u in range(L):
        blocks=[]
        for m in range(-2,top//L+1):
            inner=[j for j in range(u+L*m+r,u+L*(m+1)-r) if j>=0]
            blocks.append(sorted(reps(inner)))
        seen={}
        cnt=0
        for xs in itertools.product(*blocks):
            cnt+=1
            if cnt>400000: break
            s=sum(xs); assert s not in seen,(q,r,u); seen[s]=1
    # coverage by some u
    for J in itertools.combinations(range(top),r):
        assert any(all(any(u+L*m+r<=j<u+L*(m+1)-r for m in range(-2,top)) for j in J) for u in range(L))
print('Corollary 11.2: partition and uniqueness ok')
