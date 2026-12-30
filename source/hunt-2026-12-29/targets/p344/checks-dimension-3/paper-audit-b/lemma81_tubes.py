# Lemma 8.1 with sw=0 for sums of tubes with VARIABLE tilt (so that no linear change of variables removes the tilt):
# v_i = sum_T w_T exp(-dist(x,line_T)^2/(2 s_T^2)), direction of T = e_i - mu c_T, |c_T|<=2.  Then d_i v_i = mu sum_l d_l(sum_T c_{T,l} v_T), i.e. (8.2) with |H_l|<=2 v_i.
# ratio P_t(prod v_i^a)(0)/prod (P_t v_i(0))^a on a grid; v_i near focusing configurations
import numpy as np
a=0.5-2.0**-12
rng=np.random.default_rng(1)
g=np.linspace(-4.5,4.5,41); X=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3)
wt=np.exp(-(X**2).sum(1)/2); wt/=wt.sum()       # standard normal; P_t is E f(x+sqrt(2t) Z)
def ratio(mu,t,ntub,width,focus):
    Y=X*np.sqrt(2*t)
    num=np.ones(len(Y)); den=1.0
    for i in range(3):
        v=np.zeros(len(Y))
        for T in range(ntub):
            c=rng.normal(size=3); c=2*c/np.linalg.norm(c)*rng.random()**(1/3)
            n=np.eye(3)[i]-mu*c; n/=np.linalg.norm(n)
            p0=rng.normal(size=3)*focus*np.sqrt(t)
            d=Y-p0; d2=(d**2).sum(1)-(d@n)**2
            s=width*(1+rng.random()); v+=rng.random()*np.exp(-d2/(2*s*s))
        num*=v**a; den*=(wt@v)**a
    return (wt@num)/den
for mu in [0,0.02,0.1,0.3]:
    best=0
    for trial in range(400):
        t=np.exp(rng.uniform(0,5)); 
        best=max(best,ratio(mu,t,int(rng.integers(1,12)),np.exp(rng.uniform(-0.5,2.5)),rng.choice([0,0.3,1.0])))
    print('mu',mu,'largest ratio over 400 random tube configurations',round(best,4))
