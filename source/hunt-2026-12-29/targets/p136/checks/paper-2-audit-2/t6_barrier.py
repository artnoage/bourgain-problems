# Lemma 7.1, second claim: search for a violating curve.
# Relaxation: drop <SQ,Q>, drop |gamma'|=1, allow all of H.  Since k^A_j, k^B_j (all j) have disjoint supports and norm^2 10,
#   q_i(gamma') = |w|^2/2 with w=gamma'-hat v,  |w|^2 >= sum_j ((k^A_j.w)^2+(k^B_j.w)^2)/10,
# so J_i(gamma) >= mu^(1/2) sum_j G_j,  G = inf over X,Y of int_0^1 [X'^2/20+(Y'-w)^2/20+(1-cos X)(1-cos Y)] dtau (slow level),
# with X(0)=alpha_circ, Y(0)=alpha_bullet, w = l*(k_bullet.hat v) ANY real number.
# Claim in the proof: G >= 1e-3 b^4 with b=min(|alpha_circ|,|alpha_bullet|) (b<=1/20, |alpha|<=1/4).
import numpy as np
from scipy.optimize import minimize
n=160; h=1.0/n
def cost(z,ac,ab,w):
    X=np.concatenate([[ac],z[:n]]); Y=np.concatenate([[ab],z[n:]])
    dX=np.diff(X)/h; dY=np.diff(Y)/h-w
    wt=np.full(n+1,h); wt[0]=wt[-1]=h/2
    f=(dX@dX+dY@dY)*h/20+(wt*(1-np.cos(X))*(1-np.cos(Y))).sum()
    gX=np.zeros(n+1); gY=np.zeros(n+1)
    gX[1:]+=dX/10; gX[:-1]-=dX/10; gY[1:]+=dY/10; gY[:-1]-=dY/10
    gX+=wt*np.sin(X)*(1-np.cos(Y)); gY+=wt*(1-np.cos(X))*np.sin(Y)
    return f,np.concatenate([gX[1:],gY[1:]])
def G(ac,ab,w,starts):
    best=np.inf
    for (x1,y1) in starts:
        tau=np.linspace(0,1,n+1)[1:]
        z0=np.concatenate([ac+(x1-ac)*tau, ab+w*tau+y1*tau])
        r=minimize(cost,z0,args=(ac,ab,w),jac=True,method='L-BFGS-B',options=dict(maxiter=5000,ftol=1e-18,gtol=1e-13))
        best=min(best,r.fun)
    return best
rng=np.random.default_rng(1)
print("   b      alpha_c  alpha_b   inf_w G      G/b^4     w at inf   G/(ac^2 ab^2)")
glob=np.inf
for ac,ab in [(0.05,0.05),(0.05,-0.05),(0.05,0.25),(0.25,0.05),(0.02,0.02),(0.02,0.2),(0.2,0.02),(0.01,0.01),(0.01,0.25),(0.25,0.01),(0.04,0.1),(0.004,0.004)]:
    b=min(abs(ac),abs(ab)); best=(np.inf,None)
    ws=np.concatenate([-ab*np.array([0,0.5,1,1.25,1.4,1.5,1.6,1.75,2,3,5,10]),[0.3,-0.3,1,-1,2,-2,2*np.pi,-2*np.pi,-2*np.pi-ab,2*np.pi-1.5*ab,20,-20,100,-100]])
    for w in ws:
        g=G(ac,ab,w,[(ac,0.0),(0.0,0.0)])
        if g<best[0]: best=(g,w)
    glob=min(glob,best[0]/b**4)
    print("%7.4f %8.4f %8.4f  %.4e  %.4e  %8.3f   %.4f"%(b,ac,ab,best[0],best[0]/b**4,best[1],best[0]/(ac*ab)**2))
print("smallest G/b^4 found: %.4e  (claimed lower bound in the proof: 1e-3)"%glob)
# random search
worst=np.inf
for tr in range(250):
    ac=rng.choice([-1,1])*10**rng.uniform(-2.5,np.log10(0.25)); ab=rng.choice([-1,1])*10**rng.uniform(-2.5,np.log10(0.25))
    w=rng.choice([-1.5*ab*rng.uniform(0.5,1.5), rng.normal()*3, rng.normal()*0.3, 2*np.pi*rng.integers(-2,3)-ab])
    g=G(ac,ab,w,[(ac,0.0),(rng.normal()*0.2,rng.normal()*0.2)]); b=min(abs(ac),abs(ab)); worst=min(worst,g/b**4)
print("random search over (alpha_c, alpha_b, w): smallest G/b^4 = %.4e"%worst)
# exact second derivation: inf over real w of the average of 1-cos(alpha+w tau)
al=np.linspace(0.001,0.25,60); W=np.linspace(-60,60,240001); W=W[np.abs(W)>1e-9]
mn=min(((1-(np.sin(a+W)-np.sin(a))/W).min())/a**2 for a in al)
print("inf_w int_0^1 (1-cos(alpha+w tau)) dtau / alpha^2 over |alpha|<=1/4: %.5f (1/8=0.125)"%mn)
