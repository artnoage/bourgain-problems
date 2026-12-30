import numpy as np, time
from cross import *
np.set_printoptions(precision=4, linewidth=160, suppress=False)
for (lam, phi, p, w) in [(10, 0.2137, 0, {0:0.9}), (10, 0.2137, 1, {0:0.9,1:-0.5,-1:0.4}), (10, 0.0, 0, {0:0.9}), (20, 0.377, 0, {0:1.5,1:0.7,-1:0.7,2:-0.3,-2:-0.3})]:
    t0=time.time()
    c = Crossing(lam, phi, p, 12, w, 5)
    print('---- lam',lam,'phi',phi,'p',p,'w',w,'dim',c.N1**2,'reflect err %.1e'%c.err_reflect)
    # (9.8)
    s=0.013
    V=c.V(s); u=np.sin(np.pi*s)/np.pi
    D=V[np.ix_(c.flat,c.flat)]
    print('(9.8) max|P_flat V P_flat - u diag g| = %.2e'%np.abs(D-np.diag(u*c.g)).max(), ' g range %.3f..%.3f'%(np.abs(c.g).min(),np.abs(c.g).max()))
    nf=~c.flat
    gapmin=np.abs(c.Eab[nf]).min(); print('(9.4) min |e_ac| nonflat = %.3e'%gapmin, ' min spacing within |a-p/2|<=6: %.3e'%min(abs(c.e1[i]-c.e1[j]) for i in range(c.N1) for j in range(i) if abs(c.center[i]-p/2)<=6 and abs(c.center[j]-p/2)<=6))
    print('(9.6) q=||W P_f|| = %.2e with K0=5, #far modes %d'%(c.q,len(c.idx_f)))
    ord_=np.argsort(np.abs(c.center-p/2))
    WPhi=[(round(float(c.center[a]-p/2),2), float('%.2e'%norm(c.Wd*c.B[:,a*c.N1+a]))) for a in ord_[:14]]
    print('   ||W Phi_a|| by centre:', WPhi)
    for eta0 in [1e-2,1e-3,1e-5]:
        r=c.split(eta0); print('   eta0 %.0e  r = %d'%(eta0,r), ' smallest |ev core| %.2e'%np.abs(c.ev_core).min())
    print('time %.1f'%(time.time()-t0))
