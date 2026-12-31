# tests (no proof) of Lemma 7.1, Lemma 7.2 and of the key inequality of Lemma 10.1, own code
import numpy as np, itertools, math
rng=np.random.default_rng(7)
# ---- Lemma 7.1: random polynomials Z in d variables, modes nu with <nu>=jap; normalise so that (7.1) holds with eps=1
def sup_domain(coef,mons,Xh,jap,nu,rad):
    # sup over sum (X/Xh)^{1/2}<=rad of hat Z^nu: maximise by random search + vertices (lower bound of sup => conservative test uses rescaling by upper bound)
    d=len(Xh); best=0
    w=np.array([jap[nu] if m[nu]==1 else 1.0 for m in mons])*np.abs(coef)
    M=np.array(mons)
    S=rng.dirichlet(np.ones(d)*0.4,size=4000)*rad
    S=np.vstack([S,np.eye(d)*rad])
    X=(S**2)*Xh
    val=(w*np.prod(X[:,None,:]**M[None,:,:],axis=2)).sum(1)
    return val.max()
worst=[0,0,0]
for trial in range(400):
    d=rng.integers(2,5); jap=np.array(sorted(rng.choice(np.arange(1,60),size=d,replace=False))).astype(float)
    Xh=np.exp(rng.normal(size=d)*1.5)
    mons=[m for m in itertools.product(range(4),repeat=int(d)) if 1<=sum(m)<=4]
    mons=[mons[j] for j in rng.choice(len(mons),size=min(len(mons),rng.integers(1,9)),replace=False)]
    coef=rng.normal(size=len(mons))*np.array([1/np.prod(Xh**np.array(m)) for m in mons])
    eps=max(sup_domain(coef,mons,Xh,jap,nu,0.75) for nu in range(d))   # sup over nu
    M=np.array(mons)
    # admissible X*: <n>|X*_n|<=w_n Xh_n, w_n<=1/64, sum w^{1/2}<=1/8
    s=rng.dirichlet(np.ones(d))*0.125; w=s**2
    Xs=w*Xh/jap*rng.choice([-1,1],size=d)
    def D(al):  # derivative of Z of multiindex al at Xs
        tot=0
        for c,m in zip(coef,mons):
            t=c
            for j in range(d):
                for r in range(al[j]): t*= (m[j]-r)
                e=m[j]-al[j]
                if e<0: t=0;break
                t*=Xs[j]**e
            tot+=t
        return tot
    for l in range(d):
        al=[0]*d; al[l]=1
        worst[0]=max(worst[0],abs(D(al))*jap[l]*Xh[l]/(8*eps))
        al[l]=2; worst[1]=max(worst[1],abs(D(al))*Xh[l]**2/(2**9*eps))
        for n in range(l):
            al=[0]*d; al[l]=1; al[n]=1
            worst[2]=max(worst[2],abs(D(al))*Xh[l]*Xh[n]*max(jap[l],jap[n])/(2**9*eps))
print('Lemma 7.1: worst ratio lhs/rhs  grad %.4f  diag %.4f  offdiag %.4f (must be <=1)'%tuple(worst))
# ---- key inequality (10.3): varpi_{n'} <= 2 p varpi_n prod_rest e^{0.01 lambda_l}, scales of the paper (theta=1/100 and others <=1/100)
sg=1e-5
def eta(i,lam,l0):
    li=1.01**i*l0; x=lam/li
    return li*min(.4*x,11/30+x/30,.55)+sg*(2-1/(i+1))*min(lam,5.5*li)
bad=0; cnt=0; mx=-1e9
for trial in range(60000):
    th=rng.choice([0.01,0.005,0.002]); l0=rng.choice([300.,2000.,20000.]); i=int(rng.integers(0,60)); li=1.01**i*l0
    # choose modes by log|n| so that |n|^theta is of order l0..; work with log-sizes
    r=int(rng.integers(3,10)); 
    top=(rng.uniform(0,6)*li)              # |n'|^theta
    Ls=[top*rng.uniform(0,1)**rng.choice([0.01,1,3]) for _ in range(r-1)]    # rest |l|^theta
    # n: |n|<=|n'|+sum|l|, take the extreme value
    lg=[math.log(max(x,1e-300))/th for x in [top]+Ls]; m=max(lg)
    s=m+math.log(sum(math.exp(x-m) for x in lg)); nth=math.exp(th*s)*rng.choice([1,rng.uniform(0,1)])
    def lw(x):          # log varpi for |l|^theta=x
        lam=l0+x; inner=lam<=4.6*li
        logj=math.log1p(math.exp(min(700,math.log(max(x,1e-300))/th))) if x>0 else 0.
        c=.5*math.log(40*lam)+.5*(max(logj,math.log(max(x,1e-300))/th) if inner else 0) if inner else .5*math.log(11*lam)
        return c-(lam-2*eta(i,lam,l0))
    logp=math.log(1+2)+ (1/th)*math.log(4.6*li)      # log of (an upper bound of) #_i <= p_i
    lhs=lw(top); rhs=math.log(2)+logp+lw(nth)+0.01*sum(l0+x for x in Ls)
    cnt+=1; mx=max(mx,(lhs-rhs)); bad+= lhs>rhs+1e-9
print('Lemma 10.1, (10.3): %d cases, violations %d, max of log(lhs/rhs) = %.2f'%(cnt,bad,mx))
