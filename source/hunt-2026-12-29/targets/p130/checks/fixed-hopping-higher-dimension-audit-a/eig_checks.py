import numpy as np, itertools
rng=np.random.default_rng(5)
# (1) Lemma 14, Step 2: largest minor <= (2k)^{k/2} * largest principal minor, complex symmetric Z
def minors(Z):
    k=len(Z); best=1.0; prin=1.0
    for s in range(1,k+1):
        for I in itertools.combinations(range(k),s):
            for J in itertools.combinations(range(k),s):
                v=abs(np.linalg.det(Z[np.ix_(I,J)]))
                best=max(best,v)
                if I==J: prin=max(prin,v)
    return best,prin
worst={}
for k in (1,2,3,4,5):
    w=0
    for trial in range(400 if k<5 else 120):
        S=10.0**rng.uniform(-3,3,(k,k)); Z=(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))*rng.integers(0,2))*S
        Z=np.triu(Z)+np.triu(Z,1).T
        if trial%3==0: np.fill_diagonal(Z,0)
        a,b=minors(Z); w=max(w,a/b/(2*k)**(k/2))
    worst[k]=w
print("Lemma 14 Step 2: max of [Z]/((2k)^{k/2} max principal minor) by k:",{k:round(v,3) for k,v in worst.items()})
# (2) Lemma 18: number of (I,t) with f_I(t)=b is at most m n^{m-1}
def count(n,m,c,b,A,y,ts):
    # eigenvalues along t; sign changes of f_I - b
    E=np.array([np.linalg.eigvalsh(A+np.diag([t if i==y else 0 for i in range(n)])) for t in ts])
    tot=0
    for I in itertools.permutations(range(n),m):
        f=(E[:,I]@c)-b
        tot+=int(((f[1:]>0)!=(f[:-1]>0)).sum())
    return tot
mx={}
for (n,m) in ((4,2),(5,2),(4,3),(5,3),(5,4)):
    r=0
    for trial in range(12):
        A=np.diag(rng.uniform(0,4,n))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); A[0,n-1]=A[n-1,0]=1
        c=np.array([[1,-1],[1,1,-2],[1,1,-1,-1]][m-2],float) if trial%2==0 else rng.normal(size=m)
        s=np.tan(np.linspace(-np.pi/2+1e-4,np.pi/2-1e-4,6001))*3
        r=max(r,count(n,m,c,rng.normal()*0.5+(0 if trial%4 else 0.01),A,rng.integers(n),s))
    mx[(n,m)]=(r,m*n**(m-1))
print("Lemma 18: (n,m): (largest number of crossings found, bound m n^{m-1}):",mx)
