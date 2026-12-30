# Checks of the elementary inequalities in derivation (A).  Evidence only.
import numpy as np
rng=np.random.default_rng(1)
# (i) Green function of the disc |z|<R (R=1): G>=1.58 for z in D_1, t in [-1/16,1/16]; h<=P+log(17/16)
def G(z,t,R=1.0): return np.log(np.abs((R*R-z*np.conj(t))/(R*(z-t))))
r=np.sqrt(rng.uniform(0,1,200000))/64; ph=rng.uniform(0,2*np.pi,200000)
z=1j/8+r*np.exp(1j*ph); t=rng.uniform(-1/16,1/16,200000)
print("min G on D_1 x X_0:",G(z,t).min()," bound log((1-9/1024)*64/13) =",np.log((1-9/1024)*64/13))
z2=np.sqrt(rng.uniform(0,1,200000))*np.exp(1j*rng.uniform(0,2*np.pi,200000))
print("max of G-log(1/|z-t|):",(G(z2,t)-np.log(1/np.abs(z2-t))).max()," bound log(17/16) =",np.log(17/16))
print("log(256/7)*2 =",2*np.log(256/7))
# (ii) Green function of the half disc |z|<4, Im z>0 with pole iR/8
def g(z,R):
    q=1j*R/8; qb=np.conj(q)
    return np.log(np.abs((z-qb)/(z-q)))-np.log(np.abs((16-z*q)/(16-z*qb)))
for R in (1.0,0.3,0.05,0.001):
    th=np.linspace(0,2*np.pi,2001)
    on1=g(1j*R/8+R/64*np.exp(1j*th),R).max()
    Y=np.linspace(1,2,201)
    ax=g(1j*Y,R); form=2*np.arctanh(R/(8*Y))-2*np.arctanh(Y*R/128)
    zz=[g(1j*y+0.125*np.exp(1j*th),R).min() for y in Y]
    bd=max(abs(g(4*np.exp(1j*np.linspace(0.01,np.pi-0.01,500)),R)).max(),abs(g(np.linspace(-3.99,3.99,500)+0j,R)).max())
    print("R=%g  max g on dD_1 = %.4f (log17=%.4f)  formula error %.1e  min g/R over D(iY,1/8) = %.4f  |g| on the boundary %.1e"%(R,on1,np.log(17),abs(ax-form).max(),min(zz)/R,bd))
