"""F10: the conclusion of Theorem 2 without property (S).
1. integers: every B in [1,n] with C(|B|,l) > l n has a relation with coefficients 0,+-1 of length <= 2l (two l-subsets with the same sum).
2. moment identity: int |prod_{i in J} sum_{a in B_i} a|^2 = q^|J| if B has no relation (0,+-1) of length <= 2|J|.
3. second moment: E I^2/(E I)^2 = int prod I_0(b|1+a(u)|)du / I_0(b)^{2M} <= exp(b^4 M/16 + F_B(b^2/2)).
4. d(B) against j log(|B|/j), 2j+1 <= shortest relation, for sets of different kinds (is the ratio bounded below?)."""
import numpy as np, math, itertools
from collections import Counter
from scipy.special import i0
rng=np.random.default_rng(12)
def shortest01(B,Lmax):
    """shortest relation with coefficients 0,+-1 (meet in the middle over pairs of disjoint subsets), 0 if none up to Lmax"""
    B=list(map(int,B))
    for L in range(2,Lmax+1):
        # relation of length L: signs; compare subsets S (+) and T (-), |S|+|T|=L, disjoint
        for s in range((L+1)//2,L+1):
            t=L-s
            if t==0: 
                continue   # positive integers
            D={}
            for T in itertools.combinations(range(len(B)),t): D.setdefault(sum(B[i] for i in T),[]).append(T)
            for S in itertools.combinations(range(len(B)),s):
                for T in D.get(sum(B[i] for i in S),()):
                    if not set(S)&set(T): return L
    return 0
print('1. pigeonhole bound against the shortest relation with coefficients 0,+-1 (sets of integers of different kinds; nothing is assumed on them)')
tests=[]
for n in (200,1000,5000):
    M=int(3*math.log(n))
    tests+= [(f'random, n={n}',n,sorted(rng.choice(np.arange(1,n+1),M,replace=False))) for _ in range(3)]
    tests.append((f'squares, n={n}',n,[i*i for i in range(1,M+1) if i*i<=n]))
    tests.append((f'2^i and 3^i.., n={n}',n,sorted({b**i for b in (2,3,5,7) for i in range(1,20) if b**i<=n})))
    # greedy: no relation of length <=4 resp. <=5
    g=[];
    for x in rng.permutation(np.arange(1,n+1)):
        if len(g)>=M: break
        if shortest01(g+[x],4)==0: g.append(int(x))
    tests.append((f'greedy without relations <=4, n={n}',n,sorted(g)))
bad=0
for name,n,B in tests:
    l=1
    while math.comb(len(B),l)<=l*n and l<len(B): l+=1
    ok=math.comb(len(B),l)>l*n
    Lm=min(2*l,6); r=shortest01(B,Lm)
    v = ok and not (0<r<=2*l); bad+=v
    print(f'   {name:38s} |B|={len(B):3d}  l0={l if ok else None}  bound 2l0={2*l if ok else None}  shortest={r if r else ">"+str(Lm)}')
print('   violations:',bad)
print('   constants: (K/eta)^l > 2ln+1 for K=e^{1/eta}, d=40log(n+1), l=floor(eta d/2)>=1:',all((1/e-math.log(e))*int(e*40*math.log(n+1)/2)>math.log(2*int(e*40*math.log(n+1)/2)*n+1) for n in list(range(1,2000))+[10**k for k in range(4,30)] for e in np.linspace(0.02,1,99) if e*40*math.log(n+1)>=2))
print('2. moment identity')
for n,M,j in ((10**5,12,2),(10**7,12,3),(10**9,16,4)):
    while True:
        B=sorted(rng.choice(np.arange(1,n),M,replace=False).tolist())
        if shortest01(B,2*j if 2*j<=6 else 6)==0: break
    q=M//j; bl=[B[i::j][:q] for i in range(j)]
    c=Counter(sum(t) for t in itertools.product(*bl)); val=sum(v*v for v in c.values())
    print(f'   n={n} |B|={M} j={j}: int |prod|^2 = {val}, q^j = {q**j}')
print('3. second moment, exact quadrature')
def FB(B,t,N): x=2*np.pi*np.arange(N)/N; return math.log(np.exp(t*sum(np.cos(b*x) for b in B)).mean())
viol=0;cnt=0
for B in (range(1,13),range(1,61),[2**i for i in range(12)],[i*i for i in range(1,25)],sorted(rng.choice(np.arange(1,4000),40,replace=False).tolist())):
    B=[int(b) for b in B]; M=len(B); N=1<<int(math.ceil(math.log2(16*max(B)+64))); u=2*np.pi*np.arange(N)/N; rr=[]
    for b in (0.05,0.1,1/math.sqrt(72),0.25,0.5,1.0):
        lhs=np.exp(sum(np.log(i0(b*np.abs(1+np.exp(1j*a*u)))) for a in B)-2*M*math.log(i0(b))).mean(); rhs=math.exp(b**4*M/16+FB(B,b*b/2,N)); cnt+=1; viol+= lhs>rhs*(1+1e-12); rr.append(f'{lhs:.4g}<={rhs:.4g}')
    print(f'   |B|={M} max={max(B)}: '+'  '.join(rr))
# Monte Carlo for E I^2
B=[1,2,3,5,8,13]; b=0.8; N=256; x=2*np.pi*np.arange(N)/N; om=rng.random((40000,len(B)))*2*np.pi
I=np.array([np.exp(b*sum(np.cos(a*x+o[i]) for i,a in enumerate(B))).mean() for o in om]); ex=np.exp(sum(np.log(i0(b*np.abs(1+np.exp(1j*a*x)))) for a in B)).mean()
print(f'   violations {viol}/{cnt};  Monte Carlo E I^2 = {(I**2).mean():.4f} +- {(I**2).std()/200:.4f}, formula {ex:.4f};  E I = {I.mean():.4f}, I_0^M = {i0(b)**len(B):.4f}')
