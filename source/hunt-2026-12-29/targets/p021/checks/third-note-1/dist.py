# dist_{L^1}(F,H^1_0) by iteratively reweighted least squares with outer functions; upper bound = |F-f|_1 with f in H^1_0,
# lower bound = Re int h F, h analytic polynomial, |h|<=1 on the grid.
import numpy as np, scipy.fft as sf, time
from finite_form import N3,N5,Nmin,Neven,herglotz
def Pplus(u,start):
    L=u.size; c=sf.fft(u,workers=8); c[L//2:]=0; c[:start]=0
    return sf.ifft(c,workers=8)
def outer(logabs):
    L=logabs.size; c=sf.fft(logabs,workers=8); c[1:L//2]*=2; c[L//2:]=0
    return np.exp(sf.ifft(c,workers=8))
def dist(F,it=150,f0=None,verbose=False):
    f=np.zeros_like(F,dtype=complex) if f0 is None else f0
    best=abs(F-f).mean(); fb=f; low=0
    s=abs(F).mean()
    for k in range(it):
        r=abs(F-f); th=10**(-1-3.5*k/it)
        w=np.sqrt(r**2+(th*(abs(F)+abs(f)+1e-3*s))**2)
        lw=-0.5*np.log(w)
        ph=outer(lw)
        f=Pplus(ph*F,1)/ph
        f=Pplus(f,1)
        v=abs(F-f).mean()
        if v<best: best=v; fb=f
        if k%10==9 or k==it-1:
            R=F-fb; sg=np.conj(R)/np.where(abs(R)>0,abs(R),1)
            h=Pplus(sg,0)
            # smooth a little inside the disc: Fejer-type factor to reduce overshoot
            for rr in (1.0,1-3e-5,1-3e-4,1-3e-3):
                c=sf.fft(h,workers=8); n=np.arange(h.size); c=c*np.where(n<h.size//2,np.exp(n*np.log(rr)) if rr<1 else 1,0)
                hh=sf.ifft(c,workers=8); m=abs(hh).max(); low=max(low,(hh*F).mean().real/m)
            if verbose: print("   it",k+1,"upper",best,"lower",low)
    return best,low,fb
if __name__=="__main__":
    rng=np.random.default_rng(5)
    L=2**14
    # sanity test 1: F = conj z -> distance 1 ; F=|1+z|^2/.. real positive -> distance = mean
    z=np.exp(2j*np.pi*np.arange(L)/L)
    print(dist(np.conj(z),30)[:2], dist((2+z.real)+0j,60)[:2], dist(z**3+0j,20)[:2], dist(z.real+0j,100)[:2],"(cos t: known value 2/pi*... )")
    m=5; L=2**19; idx=np.sort(rng.choice(L,m,replace=False)); a=rng.normal(size=(2,m)); a-=a.mean(1,keepdims=True)
    for k in (1,2,3,4):
        rho=1-10.0**(-k)
        g=np.array([herglotz(idx,a[j],rho,L)[0] for j in range(2)])
        n1=np.sqrt((abs(g)**2).sum(0)).mean(); im=np.sqrt((g.imag**2).sum(0)).mean()
        s="star 1-rho=1e-%d |Im g|/|g|=%.4f "%(k,im/n1)
        for nm,NN in (('N3',N3),('N5',N5),('Nmin',Nmin),('EVEN',Neven)):
            f0,c=herglotz(idx,NN(a),rho,L)
            t=time.time(); b,l,_=dist(NN(g.real)+0j,60); 
            s+=" | %s: dist/|g| in [%.4f,%.4f], dist/|Im g|<=%.3f"%(nm,l/n1,b/n1,b/im)
        print(s,"%.1fs"%(time.time()-t),flush=True)
