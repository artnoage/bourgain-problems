# (i) unbounded example of Section 0; (ii) pigeonhole statement 4.4 for small N,m (exact counts); (iii) elementary inequalities in exact integers
import numpy as np, math, itertools
from mpmath import mp, mpf, matrix, eigsy
from fractions import Fraction
mp.dps=80
rng=np.random.default_rng(5)
def Nc(N,m): return sum(math.comb(N,h)*math.comb(m-1,h-1)*2**h for h in range(1,min(N,m)+1))
def w(N,h): return math.comb(N+h-1,h)
# (i)
def worst(E,N):
    # min over 0<|k|_1<=N of |sum k_iE_i| by brute force
    best=None
    def rec(i,rest,val,nz):
        nonlocal best
        if i==N:
            if nz:
                a=abs(val); best=a if best is None or a<best else best
            return
        for a in range(-rest,rest+1): rec(i+1,rest-abs(a),val+a*E[i],nz or a!=0)
    rec(0,N,mpf(0),False)
    return best
for N in (2,3,4,5,6):
    r=[]
    for t in range(3):
        V=[mpf(4*N)**x+mpf(float(rng.random())) for x in range(1,N+1)]
        J=matrix(N,N)
        for i in range(N):
            J[i,i]=V[i]
            if i+1<N: J[i,i+1]=J[i+1,i]=1
        E=sorted(eigsy(J,eigvals_only=True))
        for i in range(N): assert mpf(4*N)**(i+1)-2<=E[i]<=mpf(4*N)**(i+1)+3
        r.append(worst(E,N))
    print('unbounded example N=%d: min |sum k_iE_i| over 0<|k|_1<=N : %s'%(N,[mp.nstr(z,6) for z in r]))
# (iii)
bad=0
for N in range(2,80):
    for m in range(1,200):
        c=Nc(N,m); mu=min(N,m)
        if not (N+m<=c<=(N+m)**(2*mu)): bad+=1
        if not ((N+m)**mu<=N**(2*m)): bad+=1
        if not (N**10+N*c**3<=2*c**10): bad+=1
        if m>=2 and not Nc(N,m)>=Nc(N,m-1): bad+=1
        if N>=7 and not w(N,m)>=N*m*m: bad+=1
        if m>=2:
            h=m//2
            if N>=7 and not c<=w(N,h)**6: bad+=1
    if N<=60:
        if not N**10+N*27**N<=100**N: bad+=1
print('violations of the counting inequalities (N<80, m<200):',bad)
# brute-force check of the counting formula
for N in range(1,5):
    for m in range(1,7):
        c=sum(1 for k in itertools.product(range(-m,m+1),repeat=N) if sum(map(abs,k))==m)
        assert c==Nc(N,m)
print('formula for N(N,m) checked by enumeration for N<=4, m<=6')
