"""Numerical observations on the inequality |p~|_oo <= C |p|_oo of Step 4, and the examples for the dependence on k.
(1) For a class F' = all chi in the group with given (g,a,b), and a point z, the number  sup{|p~(z)| : |p|_oo <= 1}  is the smallest norm of a
    complex measure mu on H with int chi dmu = chi~(z) for chi in F'. It is computed by convex optimisation for some z (random start and
    local search). The maximum over z is the best constant for F'. Proof constant for comparison: (24k+42)^k (second derivation).
(2) p = prod_{j<=k} n0^{-1} sum_m e(m/n0) eps_{j,m} on {1,-1}^{k n0}: |p~|=1 (y_{j,m}=e(-m/n0)), |p| = exact maximum over the signs.
(3) statement (a) for random measures nu: |coefficients of int kappa_z dnu| <= max |nu^| over the nontrivial characters that occur.
(4) Sidon constants of the set Y_t of [T], Remark 2, for t=2,3 (n=4,8): quasi-independence (exact), rank mod 2, and
    S(Y_t mod 2) from below, by linear programming over the 2^n points (real coefficients).
"""
import itertools, numpy as np, sys, warnings
warnings.filterwarnings("ignore")
import cvxpy as cp
from scipy.optimize import linprog
src=open('t2_formula33.py').read().split("def runA")[0]; exec(src)
rng=np.random.default_rng(3)
def setup(Ms,k):
    n=len(Ms); R=[np.exp(2j*np.pi*np.arange(M)/M) for M in Ms]; cl={}
    for lam in itertools.product(*[range(M) for M in Ms]):
        sup=[i for i in range(n) if lam[i]]
        if 0<len(sup)<=k:
            g,a,b,big=classify(k,[(Ms[i],lam[i]) for i in sup]); cl.setdefault((g,a,b),[]).append((lam,sup,big))
    return R,cl
def matrix(R,F):
    out=[]
    for lam,_,_ in F:
        c=1
        for i,r in enumerate(R): c=np.multiply.outer(c,r**lam[i])
        out.append(np.ravel(c))
    return np.array(out)
def til(Ms,F,z):
    v=[]
    for lam,sup,big in F:
        t=1
        for i,B in zip(sup,big): x0,x1,y=z[i]; t*= y*x1**star(lam[i]-Ms[i]//2,Ms[i]) if B else x0**star(lam[i],Ms[i])
        v.append(t)
    return np.array(v)
def best(Ms,k,starts=3,steps=6):
    R,cl=setup(Ms,k); res={}
    for key,F in sorted(cl.items()):
        A=matrix(R,F); mu=cp.Variable(A.shape[1],complex=True); rhs=cp.Parameter(len(F),complex=True)
        P=cp.Problem(cp.Minimize(cp.sum(cp.abs(mu))),[A@mu==rhs]); bst=0
        def val(th):
            rhs.value=til(Ms,F,np.exp(1j*th)); P.solve(solver=cp.CLARABEL); return P.value
        for _ in range(starts):
            th=2*np.pi*rng.random((len(Ms),3)); f=val(th); h=1.0
            for _ in range(steps):
                t2=th+h*rng.normal(size=th.shape); f2=val(t2)
                if f2>f: th,f=t2,f2
                else: h*=.7
            bst=max(bst,f)
        res[key]=(len(F),round(float(bst),3))
    return res
print("(1) best constant found for each class (g,a,b): (|F'|, constant)")
for k,Ms in [(1,(12,)),(1,(12,12)),(1,(2,2,2)),(1,(2,2,2,2,2)),(1,(5,5,5)),(1,(8,8)),(1,(3,3,3,3)),(2,(5,5)),(2,(2,2,2,2)),(2,(2,2,2,2,2)),(2,(3,3,3)),(2,(4,5,6)),(2,(8,9))]:
    print("   k=%d, M=%s: %s   [proof constant %d]"%(k,Ms,best(Ms,k),(24*k+42)**k)); sys.stdout.flush()
print("(2) growth example: ratio |p~|/|p| for k factors = (ratio for one factor)^k")
for n0 in range(2,17):
    c=np.exp(2j*np.pi*np.arange(n0)/n0); eps=np.array(list(itertools.product([1,-1],repeat=n0-1))); eps=np.hstack([np.ones((len(eps),1)),eps])
    r=n0/np.abs(eps@c).max(); print("   n0=%2d: %.4f"%(n0,r),end=";" if n0%5 else ";\n")
print("\n   limit pi/2 = %.4f"%(np.pi/2))
# (2b) the tensor product: k=2, n0=3, direct maximum on {1,-1}^6
c=np.exp(2j*np.pi*np.arange(3)/3); E=np.array(list(itertools.product([1,-1],repeat=6))); v=np.abs((E[:,:3]@c)*(E[:,3:]@c))/9
print("   direct, k=2, n0=3: ratio %.4f = 1.5^2"%(1/v.max()))
print("(3) statement (a) for random nu on T^(3n):")
worst=0
for Ms in [(5,),(3,4),(2,7),(2,3,5)]:
    n=len(Ms); R=[np.exp(2j*np.pi*np.arange(M)/M) for M in Ms]
    for _ in range(20):
        N=40; Z=np.exp(2j*np.pi*rng.random((N,n,3))*rng.choice([1,.3])); wt=rng.dirichlet(np.ones(N)); al=rng.random(); t0=2+rng.random()*2; t1=3+rng.random()
        def nu(es): q=np.ones(N,complex); 
        meas=np.zeros([M for M in Ms]); 
        for q,z in zip(wt,Z):
            m=1.
            for i,M in enumerate(Ms):
                x0,x1,y=z[i]; o=lambda th,u:sum(max(0.,1-th*abs(j)/M)*u**j for j in range(-M,M+1))
                d=(al*o(t0,np.conj(x0)*R[i])+(1-al)*(1+(y*R[i]**(-(M//2))).real)*o(t1,np.conj(x1)*R[i])).real/M; m=np.multiply.outer(m,d)
            meas=meas+q*m
        def chars(M,l):                                       # nontrivial characters that occur, as exponent triples (weight 0 ones omitted)
            if l%M==0: return [(0,0,0)]
            g=M//2; L=[(star(l,M),0,0)] if 1-t0*dist(l,M)/M>0 else []
            if 1-t1*dist(l,M)/M>0: L.append((0,star(l,M),0))
            if 1-t1*dist(l-g,M)/M>0: L.append((0,star(l-g,M),1))
            if 1-t1*dist(l+g,M)/M>0: L.append((0,star(l+g,M),-1))
            return L
        for lam in itertools.product(*[range(M) for M in Ms]):
            if not any(lam): continue
            ch=1
            for i in range(n): ch=np.multiply.outer(ch,R[i]**lam[i])
            lhs=abs((ch*meas).sum()); mx=0
            for es in itertools.product(*[chars(M,l) for M,l in zip(Ms,lam)]):
                v=np.ones(N,complex)
                for i,e in enumerate(es): v*=Z[:,i,0]**e[0]*Z[:,i,1]**e[1]*Z[:,i,2]**e[2]
                mx=max(mx,abs((wt*v).sum()))
            worst=max(worst,lhs-mx)
print("   max over all cases of |coefficient of int kappa_z dnu| - max|nu^| : %.2e (<= 0 up to rounding is claimed)"%worst)
print("(4) the sets Y_t of [T], Remark 2")
def Y(t):
    n=2**t; sub=list(range(n)); out=[]
    for x in range(1,n):
        ev=[e for e in sub if e&~x==0 and bin(e).count("1")%2==0]
        for s_ in range(1,bin(x).count("1")+1):
            E=set(ev[:2**(s_-1)]); out.append([1 if (y&x) in E else 0 for y in sub])
    return np.array(out)
for t in (1,2,3,4,5):
    A=Y(t); n=2**t; N=len(A)
    rk=0; B=A.copy()%2
    for c_ in range(n):
        p=[r for r in range(rk,N) if B[r,c_]]
        if p:
            B[[rk,p[0]]]=B[[p[0],rk]]
            for r in range(N):
                if r!=rk and B[r,c_]: B[r]^=B[rk]
            rk+=1
    s_="t=%d: n=%d, |Y|=%d, rank mod 2 = %d"%(t,n,N,rk)
    if N<=12:                                                     # quasi-independence by meet in the middle over {-1,0,1}^N
        h=N//2; L={}
        for e in itertools.product([-1,0,1],repeat=h): L.setdefault(tuple(np.array(e)@A[:h]) if h else (0,)*n,[]).append(e)
        cnt=sum(len(L.get(tuple(-(np.array(e)@A[h:])),[])) for e in itertools.product([-1,0,1],repeat=N-h)); s_+=", relations with coefficients -1,0,1: %d (only the trivial one)"%cnt; assert cnt==1
    if n<=8:
        pts=np.array(list(itertools.product([0,1],repeat=n))); X=1-2*((pts@A.T)%2); bst=1
        for tr in range(200 if N<=12 else 30):
            sg=rng.choice([1,-1],size=N)                              # maximise sum sg_i c_i, c_i sg_i>=0, |sum c_i chi_i|<=1
            r=linprog(-np.ones(N),A_ub=np.vstack([X*sg,-X*sg]),b_ub=np.ones(2*len(X)),bounds=[(0,None)]*N,method="highs"); bst=max(bst,-r.fun)
        s_+=", S(Y mod 2) >= %.4f"%bst
    print("   "+s_); sys.stdout.flush()
