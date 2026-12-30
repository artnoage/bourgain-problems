# g in N_S with |g(xi0)|=g_S(xi0): distance of xi0 to the zero sphere Z of g is >= dist(xi0,S)/3 (used only as a remark in AUDIT.md). Sanity check.
import numpy as np
rng=np.random.default_rng(3); worst=9; worst2=0
for t in range(200000):
    d=rng.integers(2,6); p=rng.integers(1,d); rho=10**rng.uniform(-2,2)
    # centre 0, S in span(e_1..e_{p+1}); xi=(xP,xN)
    xP=rng.normal(size=p+1); xN=rng.normal(size=d-p-1) if d>p+1 else np.zeros(0)
    xP*=10**rng.uniform(-3,3)/np.linalg.norm(xP); 
    if len(xN): xN*=10**rng.uniform(-3,3)/np.linalg.norm(xN)
    a=np.linalg.norm(xP); b=np.linalg.norm(xN) if len(xN) else 0.
    D=np.hypot(a-rho,b); g1=(a*a+b*b-rho*rho)/rho; gS=np.hypot(g1,2*b)
    c,s=(g1/gS,2*b/gS)   # g=c*g1(.)+2 s <.,nu>, nu=xN/|xN|, g(xi)=gS
    # zero set: c(|x|^2-rho^2)/rho+2 s<x,nu>=0: sphere centre -(s rho/c) nu, radius R=rho/|c|, or plane
    if abs(c)<1e-12: dist=b
    else:
        cen=-s*rho/c; R=rho/abs(c); dist=abs(np.hypot(a,b-cen)-R)
        if R>1e6*max(1,a,b): dist=gS/(1+np.sqrt(max(0,1+c/rho*gS)))  # stable formula: dist = g/(1+sqrt(1+e2 g))
    dist2=gS/(1+np.sqrt(1+c/rho*gS)) 
    worst=min(worst,dist2/D); worst2=max(worst2,abs(dist2-dist)/max(dist2,1e-300) if R<1e4*max(1e-3,min(a+b,rho)) else 0) if abs(c)>1e-12 else worst2
print("min dist(xi0,Z)/dist(xi0,S) = %.4f (claim >= 1/3); max rel. diff of the two formulas %.1e"%(worst,worst2))
