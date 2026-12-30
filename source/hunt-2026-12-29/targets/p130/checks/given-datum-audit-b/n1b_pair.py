import numpy as np
rng=np.random.default_rng(7)
n=4_000_000
V=rng.normal(size=(n,3)); 
# add special vectors: near degenerate ones
k=n//4
V[:k,1]*=0.2*rng.random(k); V[k:2*k,0]=0.5*np.sign(V[k:2*k,0])*np.sqrt(V[k:2*k,2]**2+V[k:2*k,1]**2)/np.sqrt(0.75)*(1+0.01*rng.normal(size=k))
V/=np.linalg.norm(V,axis=1)[:,None]
X,Y,S=V.T
def supS(X,Y,S,t):
    # amplitude form: axis n=(1,0,t)/sqrt(1+t^2)
    q=1/np.sqrt(1+t*t); dot=(X+t*S)*q
    c=dot*t*q                       # e3 component of the fixed part
    p2=np.maximum(0,1-dot*dot); rho=np.sqrt(p2)*q
    return np.maximum(np.abs(c+rho-S),np.abs(c-rho-S))
def alpha(X,Y,S,t): return np.sqrt(0.5*Y*Y+0.25*(t*X-S)**2)
t=rng.uniform(-1,1,n)
m=supS(X,Y,S,t)-alpha(X,Y,S,t)
print("min of sup|S(t)-S(0)| - alpha over",n,"samples:",m.min())
# measure of T = {t in [-1,1]: alpha>=1/8}, exact
def measT(X,Y,S):
    d=(1/64-0.5*Y*Y)*4     # (tX-S)^2 >= d  <=> t in T
    out=np.full_like(X,2.0); pos=d>0; rd=np.sqrt(np.where(pos,d,0)); aX=np.abs(X); 
    with np.errstate(divide='ignore',invalid='ignore'):
        cen=np.where(aX>0,S/X,np.inf); half=np.where(aX>0,rd/aX,0)
        lo=np.clip(cen-half,-1,1); hi=np.clip(cen+half,-1,1)
    bad=np.where(aX>0,hi-lo,0); out=np.where(pos,2-bad,2.0); return out
mt=measT(X,Y,S); i=mt.argmin(); print("min |T| (random):",mt.min(),"at",V[i])
# grid on the sphere
ph=np.linspace(0,np.pi,2001); th=np.linspace(0,2*np.pi,4001); P,Th=np.meshgrid(ph,th,indexing='ij')
Xg=(np.sin(P)*np.cos(Th)).ravel();Yg=(np.sin(P)*np.sin(Th)).ravel();Sg=np.cos(P).ravel(); mg=measT(Xg,Yg,Sg); i=mg.argmin(); print("min |T| (grid):",mg.min(),(Xg[i],Yg[i],Sg[i]))
# stability: t in T, t'=t*q, q in [7/8,1)
q=rng.uniform(7/8,1,n); ok=alpha(X,Y,S,t)>=1/8
a2=alpha(X,Y,S,t*q)[ok]; print("min alpha(t') given t in T:",a2.min()," (claimed >= 1/16)")
print("min sup|S(t)-S(0)|/2 at t' given t in T:",(supS(X,Y,S,t*q)[ok]/2).min()," (claimed >= 1/32)")
# one component zero
for S0 in (1.,-1.):
    tt=np.linspace(-1,1,2001); print("S=",S0,"min alpha",alpha(0.,0.,S0,tt).min(), "min sup/2", (supS(np.zeros_like(tt),np.zeros_like(tt),np.full_like(tt,S0),tt)/2).min())
