# Direct test of (1.2) for N = x1^3/(x1^2+x2^2) with polynomials g (g(0)=0) and near-optimal polynomials h, |h|<=1.
import numpy as np, time
from dist import *
from finite_form import *
rng=np.random.default_rng(2026)
L=2**16
z=np.exp(2j*np.pi*np.arange(L)/L)
rows=[]
def cantorpos(n,ratio):
    pos=np.zeros(1)
    for l in range(n): pos=np.concatenate([pos,pos+ratio**l*(1-ratio)])
    return pos
t0=time.time()
for trial in range(260):
    kind=trial%4
    if kind==0:      # random polynomials
        deg=rng.integers(1,40); c=np.zeros((2,L),complex); dec=rng.uniform(0,0.3)
        c[:,1:deg+1]=(rng.normal(size=(2,deg))+1j*rng.normal(size=(2,deg)))*np.exp(-dec*np.arange(deg))
        g=np.fft.ifft(c,axis=1)*L
    elif kind==1:    # stars, polynomial part of the Herglotz series
        m=rng.integers(2,9); idx=rng.choice(L,m,replace=False); a=rng.normal(size=(2,m)); a-=a.mean(1,keepdims=True)
        rho=1-10**rng.uniform(-3.3,-0.5)
        g=np.array([herglotz(idx,a[j],rho,L)[0] for j in range(2)])
    elif kind==2:    # Cantor trees with random vector masses
        n=rng.integers(2,6); ratio=rng.choice([0.25,0.15,0.1]); pos=cantorpos(n,ratio); 
        a=np.zeros((2,1))
        for l in range(n):
            t=rng.uniform(0.2,0.8,size=a.shape[1]); nr=np.sqrt((a**2).sum(0)); xi=rng.normal(size=a.shape)*0.3*(nr if l>0 else 1)
            a=np.concatenate([t*a+xi,(1-t)*a-xi],axis=1)
        idx=np.round(pos*0.7*L).astype(int)%L
        g=np.array([herglotz(idx,a[j],1-max(ratio**n*0.3,4e-4),L)[0] for j in range(2)])
    else:            # near-real perturbed by a small random polynomial
        m=rng.integers(2,6); idx=rng.choice(L,m,replace=False); a=rng.normal(size=(2,m)); a-=a.mean(1,keepdims=True)
        rho=1-10**rng.uniform(-3.3,-1)
        g=np.array([herglotz(idx,a[j],rho,L)[0] for j in range(2)])
        c=np.zeros((2,L),complex); c[:,1:20]=0.05*(rng.normal(size=(2,19))+1j*rng.normal(size=(2,19))); g=g+np.fft.ifft(c,axis=1)*L
    n1=np.sqrt((abs(g)**2).sum(0)).mean(); im=np.sqrt((g.imag**2).sum(0)).mean()
    up,low,_=dist(N3(g.real)+0j,60)
    rows.append((kind,im/n1,low/n1,up/n1))
R=np.array(rows)
print("time",time.time()-t0)
for kd,nm in enumerate(("random polys","stars","Cantor trees","star+poly")):
    S=R[R[:,0]==kd]
    print("%-14s |Im g|/|g| in [%.3f,%.3f]; max sup_h|int hN(Re g)|/|Im g|: lower bd %.3f, upper bd %.3f; max /(|g|^{3/4}|Im g|^{1/4}): %.3f"%(nm,S[:,1].min(),S[:,1].max(),(S[:,2]/S[:,1]).max(),(S[:,3]/S[:,1]).max(),(S[:,3]/S[:,1]**0.25).max()))
b=np.linspace(0.12,0.75,8)
print("bins of |Im g|/|g| : max over samples of dist(N(Re g),H^1_0)/|g|_1  (upper bound, lower bound)")
for lo,hi in zip(b[:-1],b[1:]):
    S=R[(R[:,1]>=lo)&(R[:,1]<hi)]
    if len(S): print("[%.2f,%.2f) n=%3d  %.3f  %.3f"%(lo,hi,len(S),S[:,3].max(),S[:,2].max()))
