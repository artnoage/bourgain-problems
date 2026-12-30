# Mean of |mu_s(X)| over s for a set F with gaps on all scales near c_0 (Section 7; evidence only).
# mu_s(X) = (X+i)/(X-i) * (h(c_s+sigma X)-h(c_s+i sigma))/(2 pi i N_s),  h = pi*tanh(g_F/2).
import numpy as np
rng=np.random.default_rng(10)
def build(levels,depth,gap):
    """nested halving with a central gap of relative size gap(j); refined to `depth` more levels away from c_0"""
    pieces=[]; a,b=-1.0,1.0
    def refine(a,b,j,d):
        if d==0: pieces.append((a,b)); return
        m=(a+b)/2; h=(b-a)*gap(j)/2
        refine(a,m-h,j+1,d-1); refine(m+h,b,j+1,d-1)
    for j in range(levels):
        m=(a+b)/2; h=(b-a)*gap(j)/2
        L=(a,m-h); R=(m+h,b)
        if rng.random()<.5: refine(*R,j+1,depth); a,b=L
        else: refine(*L,j+1,depth); a,b=R
    pieces.append((a,b)); c0=(a+b)/2
    P=np.array(sorted(pieces)); return P,c0
def make_h(P,c0):
    lo=P[:,0]-c0; hi=P[:,1]-c0          # coordinates relative to c_0
    def h(z):
        z=np.atleast_1d(z)[:,None]
        g=0.5*np.sum(np.log(hi-z)-np.log(lo-z),axis=1)   # Im z>0: Im log in (-pi,0), difference in (0,pi)
        return np.pi*np.tanh(g/2)
    return h
Xs=[0.0+1e-3j,0.5+.5j,3+.1j,-3+.1j,10+1j,1.02j,30+.01j]
for name,gap in (('gap 0.5/(j+2)',lambda j:.5/(j+2)),('gap 0.5*0.8^j',lambda j:.5*.8**j),('constant gap 0.1 (c_0 is no density point)',lambda j:.1)):
    P,c0=build(34,6,gap); h=make_h(P,c0)
    print(name,' intervals',len(P),' measure %.3f'%np.sum(P[:,1]-P[:,0]))
    for sg in (1e-3,1e-4,1e-5,1e-6,1e-7):
        s0=sg**.75; s=rng.uniform(-s0,s0,1500); cs=s*1.7           # c_s-c_0=s(c_0-E)
        hi=h(cs+1j*sg); N=hi.imag/np.pi; ok=N>=.5*np.median(N)
        best=0
        for X in Xs:
            mu=np.abs((X+1j)/(X-1j)*(h(cs+sg*X)-hi)/(2*np.pi*N))[ok]
            best=max(best,mu.mean())
        print('  sigma=%.0e  max over X of the mean of |mu| = %.4f   (sup of |mu| on the sample %.2f, fraction of s used %.2f)'%(sg,best,mu.max(),ok.mean()))
