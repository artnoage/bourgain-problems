"""C: synthetic mirror potential.  v real analytic, V_k(t)=v(x+t+k om) for k>=1, V_0=ehat(t), V_{-k}=2 ehat-V_k + eps_k(t) for 1<=k<=q, V_{-k} arbitrary for k>q.
m_L+m_R = ehat-V_0+O(e^{-2qL}).  Check |Delta(n_L+n_R)| <= p1L+p1R (+ few), count by Sturm sequences, zeros by winding numbers."""
import mpmath as mp, random, sys
mp.mp.dps=60
gold=(mp.sqrt(5)-1)/2
def PP(vals,e):
    pm,p=mp.mpf(0),mp.mpf(1)
    for v in vals: pm,p=p,(e-v)*p-pm
    return p
def wind(f,c,r,n=2400):
    tot=mp.mpf(0); prev=None
    for k in range(n+1):
        z=f(c+r*mp.expjpi(2*mp.mpf(k)/n))
        if prev is not None: tot+=mp.arg(z/prev)
        prev=z
    return int(mp.nint(tot/(2*mp.pi)))
def neg(vals,e):   # number of eigenvalues < e of the Dirichlet matrix (Sturm / LDL)
    c=0; d=None
    for v in vals:
        d=(v-e)-(1/d if d is not None else 0)
        if d==0: d=mp.mpf(10)**(-50)
        if d<0: c+=1
    return c
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 3)
N=int(sys.argv[2]) if len(sys.argv)>2 else 8
mp.mp.dps=40
viol=0
for trial in range(N):
    l1,l2,ph=random.uniform(1.0,2.0),random.uniform(0,1.5),random.uniform(0,6.28)
    x,x2=mp.mpf(random.random()),mp.mpf(random.random())
    v=lambda z: 2*l1*mp.cos(2*mp.pi*z)+2*l2*mp.cos(4*mp.pi*z+ph)
    a0,a1=mp.mpf(random.uniform(-2,2)),mp.mpf(random.uniform(-6,6))
    eh=lambda t: a0+a1*t
    K=random.randint(24,34); q=K-random.randint(6,10); r=mp.mpf(random.uniform(0.02,0.05))
    s1=mp.mpf(10)**(-14)
    R=lambda t,a,b: [v(x+t+k*gold) for k in range(a,b+1)]
    def Lft(t,a,b): # sites -b..-a listed from -a outwards to -b (determinant is invariant under reversal)
        return [ (2*eh(t)-v(x+t+k*gold)+s1*mp.cos(k+t)) if k<=q else v(x2+t-k*gold) for k in range(a,b+1)]
    pL=wind(lambda t:PP(Lft(t,1,K),eh(t)),0,r); pR=wind(lambda t:PP(R(t,1,K),eh(t)),0,r)
    p1L=wind(lambda t:PP(Lft(t,q+2,K),eh(t)),0,r); p1R=wind(lambda t:PP(R(t,q+2,K),eh(t)),0,r)
    n=lambda t:(neg(Lft(t,1,K),eh(t)),neg(R(t,1,K),eh(t)))
    A,B=n(r),n(-r); dL,dR=A[0]-B[0],A[1]-B[1]
    ok=abs(dL+dR)<=p1L+p1R; viol+=(not ok)
    print('K=%d q=%d pL=%d pR=%d p1L=%d p1R=%d dnL=%d dnR=%d sum=%d %s'%(K,q,pL,pR,p1L,p1R,dL,dR,dL+dR,'ok' if ok else 'LARGER')); sys.stdout.flush()
print('cases with |sum|>p1L+p1R:',viol)
