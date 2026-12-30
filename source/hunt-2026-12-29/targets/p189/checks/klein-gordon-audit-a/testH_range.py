# Test H: can lambda_j+e_j(v) leave [c_0,B_1] for v in D_J, v<2D+c_0 (finding 2)?  D=1, eps=1.
# Finite volume: lambda_min(H') >= 2+c0-2cos(pi/(n'+1)), n' = largest number of points of a component of Lambda', so there is a margin
# 2-2cos(pi/(n'+1)); |e_j| <= sigma_1 gamma^2/30.  Compare both numbers (i) for the parameters of 2.1, gamma=N^{-a_1}, a_1>=5, and
# (ii) search for an abstract example that satisfies only the hypotheses of Lemma 2.
import mpmath as mp, random
mp.mp.dps=60
for R in (5,20,100,1000):
    N=2*R+1; print("R=%d margin >= %s ; largest |e_j| for gamma=N^-5, sigma_1=1/2: %s"%(R,mp.nstr(2-2*mp.cos(mp.pi/(N)),4),mp.nstr(mp.mpf(N)**-10/60,4)))
def example(c0,vals,a,m=2,sigma1=mp.mpf(1)/2):
    # Lambda' = left part with potentials vals (z is its right neighbour), right part: one site with potential a
    n=len(vals); A=mp.matrix(n+1,n+1)
    for i in range(n):
        A[i,i]=vals[i]
        if i+1<n: A[i,i+1]=1; A[i+1,i]=1
    A[n,n]=a
    lam,Q=mp.eigsy(A); c=[(Q[n-1,l]+Q[n,l])**2 for l in range(n+1)]
    gam=min(1,min(lam[i+1]-lam[i] for i in range(n))); j=0
    vj=lam[j]-mp.fsum(c[l]/(lam[j]-lam[l]) for l in range(n+1) if l!=j)
    return lam,c,gam,vj
# want: lam_0 - c0 tiny, c_0(j=0) <= sigma1^2 gamma^2/40, v_j+sigma1 < 2+c0, e_j(v) = c/(v_j-v) < -(lam_0-c0)
c0=mp.mpf('0.5'); best=None
random.seed(5)
for t in range(4000):
    n=random.randint(1,9); w=random.choice([0.0,0.0,1.0,5.0,20.0]); B=2+c0+random.choice([5,20,100,1000])
    k=random.randint(1,n); vals=[2+c0]*k+[2+c0+mp.mpf(random.random())*(B-2-c0) for _ in range(n-k)]
    a=2+c0+mp.mpf(random.random())*(B-2-c0)
    lam,c,gam,vj=example(c0,vals,a)
    s1=mp.mpf(1)/2*mp.mpf(random.random())
    if c[0]<=s1**2*gam**2/40 and s1*gam**2<=c0 and vj+s1<2+c0:
        e=c[0]/(vj-(vj+s1)); r=(-e)/(lam[0]-c0)
        if best is None or r>best[0]: best=(r,n,k,B,gam,c[0],lam[0]-c0,vj,s1)
print("abstract Lemma 2, largest |e_j|/(lambda_0-c_0) found in 4000 random examples (leaves [c_0,B_1] iff >1):",[mp.nstr(x,5) if isinstance(x,mp.mpf) else x for x in best] if best else None)
