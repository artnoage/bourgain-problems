# Tests for Lemma 3.9 (E4) and for the second derivations of the report: 5.1 (interval of length |I|/s), 5.2 (Weyl solutions, constant 8), 5.3 (explicit gap)
import numpy as np
rng=np.random.default_rng(11)
# ---------- S1: {t: rho_t(I)>=s} lies in an interval of length |I|/s ; (E4) with Cantor measures tau
def spec(v,t):
    n=len(v); H=np.diag(v.copy())+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); H[0,0]+=t
    e,u=np.linalg.eigh(H); return e,u[0]**2
best=0; worstE4=0
for trial in range(60):
    n=int(rng.integers(1,40)); v=rng.choice([0,1.0,-1.0,2.5],n)*rng.choice([1,3])
    ts=np.tan(np.linspace(-1.5,1.5,6001)); S=[spec(v,t) for t in ts]
    for k in range(20):
        E=rng.uniform(-3,4); eps=10**rng.uniform(-3,0.3); s=rng.uniform(0.02,1)
        r=np.array([w[(e>=E-eps)&(e<=E+eps)].sum() for e,w in S])
        T=ts[r>=s]
        if len(T)>1: best=max(best,(T.max()-T.min())/(2*eps/s))
        # Cantor-type measure tau: middle set with ratio q, beta=log2/log(1/q), tau([s-r,s+r])<=C r^beta, normalised below
        q=rng.uniform(0.05,0.45); beta=np.log(2)/np.log(1/q); L=8
        pts=np.array([0.0])
        for l in range(L): pts=np.concatenate([pts,pts+(1-q)*q**l])
        pts=pts*4-2+rng.uniform(-1,1)
        # normalise: C=max over r of tau(ball)/r^beta (balls centred anywhere: use twice the radius from points)
        C=0
        for l in range(L+1):
            rad=4*q**l; C=max(C,2*2.0**(-l)/((1-2*q)*rad/2)**beta if l<L else 0)
        # crude but safe normalisation by direct search
        srt=np.sort(pts); m=len(srt); C=0
        for j in range(1,m):
            d=(srt[j:]-srt[:-j])/2; C=max(C,((j+1)/m/np.maximum(d,1e-12)**beta).max())
        val=np.mean([w[(e>=E-eps)&(e<=E+eps)].sum() for e,w in (spec(v,t) for t in pts[::4])])
        worstE4=max(worstE4,val/C/(10*eps**beta))
print('5.1: max of diam{t: rho_t(I)>=s}/(|I|/s) = %.4f (must be <=1; =1 for a 1x1 matrix)'%best)
print("(E4): max of int rho_t(I)dtau / (10 eps^beta) = %.4f (must be <=1)"%worstE4)
# ---------- 5.2: log||M_n(z)|| <= -log a_n + log(8 r^-3), a_n=|Psi_+(n)|/|Psi_+(0)|
worst=-1e9; low=1e9
for trial in range(400):
    r=10**rng.uniform(-3,0); E=rng.uniform(-4,5); z=E+1j*r
    n=int(rng.integers(1,60)); K=int(60/r)+200 if r>1e-2 else int(30/r)+200
    v=rng.choice([0,1.0,-1.0,3.0],n+K)*rng.choice([0.3,1])
    # m(j)=u(j+1)/u(j) for the solution decaying to the right: backward recursion u(j-1)=(z-v(j))u(j)-u(j+1) -> 1/m(j-1)=z-v(j)-m(j)
    m=0j; ms=[0]*(n+1)
    for j in range(n+K,0,-1):          # site j has potential v[j-1]
        m=1/(z-v[j-1]-m)               # m(j-1)
        if j-1<=n: ms[j-1]=m
    # Psi_+(k)=(u(k+1),u(k)), u(0)=1
    lu=0; 
    for k in range(n): lu+=np.log(abs(ms[k]))
    la=lu+0.5*np.log(1+abs(ms[n])**2)-0.5*np.log(1+abs(ms[0])**2)
    M=np.eye(2,dtype=complex)
    for k in range(n): M=np.array([[z-v[k],-1],[1,0]])@M
    lM=np.log(np.linalg.norm(M,2))
    worst=max(worst,lM+la-np.log(8*r**-3)); low=min(low,lM+la)
print("5.2: max of log||M_n||+log a_n-log(8 r^-3) = %.3f (must be <=0), min of log||M_n||+log a_n = %.2e (must be >=0)"%(worst,low))
# ---------- 5.3: explicit lower bound delta = lambda^2/(8(2+|lambda|)^2) of max(||pi(N)f-f||,||pi(N')f-f||), ||f||=1, so the norm is <= sqrt(9-delta^2) <= 3(1-delta^2/18)
for lam in (0.25,0.5,1,2,3,10):
    d=lam**2/(8*(2+lam)**2)
    print("5.3: lambda=%5.2f  delta=%.5f  sqrt(9-delta^2)=%.8f"%(lam,d,np.sqrt(9-d**2)))
