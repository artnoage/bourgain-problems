# Lemma 4.2: along a segment x -> (x, s x + c) the set where m is resonant is small unless (s,c,e) is close to a symmetry.
# distance between the (almost real parts of the) spectra of T_1 = h(x)-i lam w and E - T_2.
import numpy as np
om=(np.sqrt(5)-1)/2; lam=15.; m=12; n=np.arange(-m,m+1); w=(abs(n)>=0.9*m).astype(float)
rng=np.random.default_rng(5)
def spec(v,xs):
    M=2*m+1; H=np.zeros((len(xs),M,M),complex); i=np.arange(M)
    H[:,i,i]=lam*v(xs[:,None]+n[None,:]*om)-1j*lam*w; H[:,i[:-1],i[1:]]=1; H[:,i[1:],i[:-1]]=1
    return np.linalg.eigvals(H)
def dist(v,s,c,E,xs):
    a=spec(v,xs); b=E-spec(v,s*xs+c)
    a=np.where(abs(a.imag)<1e-2,a,1e6+0j); b=np.where(abs(b.imag)<1e-2,b,-1e6+0j)
    return abs(a[:,:,None]-b[:,None,:]).min(axis=(1,2))
v=lambda x:np.cos(2*np.pi*x)
xs=(np.arange(20000)+.5)/20000
thr=[1e-1,1e-2,1e-3,1e-4,1e-5]
def show(name,s,c,E):
    d=dist(v,s,c,E,xs); print('%-38s'%name,[float('%.1e'%np.mean(d<t)) for t in thr])
print('columns: fraction of x with distance <',thr)
show('tube: s=1,c=1/2,E=0',1,.5,0.); show('tube shifted: s=1,c=1/2+3om,E=0',1,.5+3*om,0.); show('tube: s=-1,c=1/2,E=0',-1,.5,0.)
show('s=-1,c=1/2-5om,E=0',-1,.5-5*om,0.)
for eps in (1e-1,1e-2,1e-3,1e-4):
    show('eps=%.0e in c'%eps,1,.5+eps,0.); show('eps=%.0e in s'%eps,1+eps,.5,0.); show('eps=%.0e in E/lam'%eps,1,.5,lam*eps); show('eps=%.0e in c, s0=-1'%eps,-1,.5+eps,0.)
for tr in range(4):
    s,c,E=rng.uniform(-1,1),rng.uniform(),rng.uniform(-lam,lam); show('random s=%.2f c=%.2f E=%.2f'%(s,c,E),s,c,E)
show('s=0',0,.21,3.); show('s=1, c=1/2+20 om (outside the tube)',1,.5+20*om,0.)
