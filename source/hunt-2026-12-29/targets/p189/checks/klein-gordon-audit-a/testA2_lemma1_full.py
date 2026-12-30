# Test A2: Lemma 1 with B = empty and negative G, data with |q|<=s_1: minimise sum W e / sum W (q^2+p^2); compare with c_2/2.
import numpy as np, math
from scipy.optimize import minimize
rng=np.random.default_rng(5)
n=61
def run(c0,g,Gkind,W):
    s1=min(1,c0/(4*3*(1+g))); c2=min(1,c0)/4
    V=2+c0
    def ratio(th,grad=False):
        q=s1*np.tanh(th)
        S=np.zeros(n); S[1:]+=q[:-1]; S[:-1]+=q[1:]
        ql=np.concatenate([[0],q[:-1]]); qr=np.concatenate([q[1:],[0]])
        # G_x also at the two sites outside the support
        if Gkind=='onsite3': G=-g*q**3
        elif Gkind=='mixed': G=-g*q*q*(ql+qr)/2
        elif Gkind=='nbr':   G=-g*(ql**3+qr**3)/2
        e=0.5*V*q*q+0.5*q*S+G
        extra=0
        if Gkind=='nbr': extra=-g*(W[0]*q[0]**3+W[-1]*q[-1]**3)/2*1.0
        return ((W*e).sum()+extra)/((W*q*q).sum()+1e-300)
    best=9
    for t in range(12):
        th0=rng.normal(size=n)*rng.choice([0.05,0.5,2]); 
        if t%2: th0=np.abs(th0)*(-1)**np.arange(n)
        if t%3==0: th0=np.abs(th0)
        r=minimize(ratio,th0,method='L-BFGS-B',options={'maxiter':300})
        best=min(best,r.fun)
    return best,c2/2
allok=True
for c0 in (0.05,1.0,10.0):
    eta0=c0/(8+2*c0)
    for g in (0.1,5.0):
        for kind in ('onsite3','mixed','nbr'):
            for wk in ('one','zigzag','exp','tent'):
                r=1+eta0; x=np.arange(n)
                W={'one':np.ones(n),'zigzag':r**(x%2),'exp':r**x.astype(float),'tent':r**(-np.abs(x-n//2).astype(float))}[wk]
                b,cl=run(c0,g,kind,W); allok&= b>=cl
                if wk in('zigzag',): print("c0=%-5g g=%-4g %-8s W=%-7s min ratio=%.5f  c_2/2=%.5f ok=%s"%(c0,g,kind,wk,b,cl,b>=cl))
print("all ok:",allok)
