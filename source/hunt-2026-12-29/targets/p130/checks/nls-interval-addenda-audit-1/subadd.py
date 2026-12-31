# second derivation: G(l)=L(log l)-m log l ; sup of G(l1+l2)-G(l1)-G(l2) for l1>=l2>=1 (small M0 so that the effect is visible)
import numpy as np
def L_pow(M0,al,c=1.0): return lambda t: c*M0*((1+t)**(1+al)-1)/(1+al)
def L_jump(M0,al,t0): # slope M0 up to t0, then M0(1+t)^al (convex, slope jumps)
    f=lambda t: M0*((1+t)**(1+al)-1)/(1+al)
    return lambda t: np.where(t<t0,M0*t,M0*t0+f(t)-f(np.asarray(t0,float)))
grid=np.unique(np.concatenate([np.arange(1,200),np.round(np.logspace(np.log10(200),30,1500))])).astype(float)
for name,L,M0 in (('M0=6, al=.5',L_pow(6,.5),6),('M0=6, al=.9',L_pow(6,.9),6),('M0=6, al=.9, jump at t0=5',L_jump(6,.9,5.),6),('M0=6, al=.9, jump at t0=30',L_jump(6,.9,30.),6)):
    for m in (0,2,4):
        G=L(np.log(grid))-m*np.log(grid)
        l1,l2=np.meshgrid(grid,grid,indexing='ij'); mask=l1>=l2
        v=np.where(mask,L(np.log(l1+l2))-m*np.log(l1+l2)-G[:,None]-G[None,:],-np.inf)
        k=np.unravel_index(np.argmax(v),v.shape)
        print('%-28s m=%d: sup of G(l1+l2)-G(l1)-G(l2) = %8.3f at (%.3g,%.3g); increasing: %s'%(name,m,v[k],grid[k[0]],grid[k[1]],bool(np.all(np.diff(G)>0))))
