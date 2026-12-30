import numpy as np
rng=np.random.default_rng(2); om=(np.sqrt(5)-1)/2
# --- Lemma 1.1 on random 1D examples: bad sites covered by absorption
viol=0; best=0
for tr in range(400):
    lam=rng.uniform(3,40); L=rng.integers(10,40); x=rng.uniform(); z=rng.uniform(-lam,lam); n=np.arange(-L,L+1)
    d=lam*np.cos(2*np.pi*(x+n*om))-z; G=np.diag(d)+np.diag(np.ones(2*L),1)+np.diag(np.ones(2*L),-1)
    thr=4.0   # site good if |d|>=thr: A_p=(d(p)), D_p=B_p? use B_p={p-1,p,p+1}, D_p={p}
    S=(abs(d)<thr).astype(float)*rng.uniform(1,3,2*L+1)
    # local inverse at good p: |A_p^{-1}|<=1/thr<=1 and (1.1): 2/|d|<=1/2
    B=np.linalg.inv(G-1j*lam*np.diag(S)); nb=np.linalg.norm(B,2); bound=50*lam*(2*L+1)
    best=max(best,nb/bound); viol+=nb>bound
print('Lemma 1.1: violations',viol,' max ratio norm/bound %.2e'%best)
# --- Lemma 1.3: F = polynomial of degree d with small sup on G
viol=0; best=0
for tr in range(300):
    dg=rng.integers(1,30); ell=10.**rng.uniform(-3,0.2); c=rng.uniform(-1+ell/2,1-ell/2) if ell<2 else 0
    zer=c+ell/2*np.cos(np.pi*(np.arange(dg)+.5)/dg)      # Chebyshev zeros on G=[c-ell/2,c+ell/2], rho=1, x0=0
    lF=lambda z: np.sum(np.log(np.abs(z[:,None]-zer[None,:])+1e-300),axis=1)
    U=lF(8*np.exp(2j*np.pi*np.arange(2000)/2000)).max(); g=lF(np.linspace(c-ell/2,c+ell/2,4001)).max(); q=U-g
    zz=(2*np.sqrt(rng.uniform(size=3000))*np.exp(2j*np.pi*rng.uniform(size=3000))); lhs=lF(zz).max(); rhs=U-q/(2*np.log(80/ell))
    viol+=lhs>rhs+1e-9; best=max(best,(U-rhs)/(U-lhs))
print('Lemma 1.3: violations',viol,' max ratio (guaranteed gain)/(actual gain) %.3f'%best)
# --- Section 2: measure of {x: ||T_L^{-1}||>=e^s} at energies in the spectrum, band edge and gaps
lam=20.
for L in (10,20,40):
    n=np.arange(-L,L+1); w=(abs(n)>=0.9*L).astype(float); M=2*L+1
    xs=(np.arange(20000)+.5)/20000
    H=np.zeros((len(xs),M,M),complex); i=np.arange(M); H[:,i,i]=lam*np.cos(2*np.pi*(xs[:,None]+n[None,:]*om))-1j*lam*w; H[:,i[:-1],i[1:]]=1; H[:,i[1:],i[:-1]]=1
    ev=np.linalg.eigvals(H[::20]); re=np.sort(ev.real[abs(ev.imag)<1e-6])
    gaps=np.diff(re); k=np.argmax(gaps); zs={'E=0':0.0,'top edge':re[-1],'largest gap':(re[k]+re[k+1])/2,'typical':re[len(re)//3]}
    for nm,z in zs.items():
        A=H.copy(); A[:,i,i]-=z; sm=np.linalg.svd(A,compute_uv=False)[:,-1]; l=-np.log(sm)
        print('L=%d %-12s z=%.3f'%(L,nm,z),' P(log||T^-1||>=s), s=2,4,6,8:',[float('%.1e'%np.mean(l>=s)) for s in (2,4,6,8)])
# --- decay: Prop 2.2(c) with rate 2 gamma=0.5 log lam for |n-n'|>=L/4 when norm <= 8L e^{L^b}
L=60; n=np.arange(-L,L+1); w=(abs(n)>=0.9*L).astype(float); worst=9
for tr in range(300):
    x=rng.uniform(); z=rng.uniform(-lam,lam); T=np.diag(lam*np.cos(2*np.pi*(x+n*om))-z-1j*lam*w)+np.diag(np.ones(2*L),1)+np.diag(np.ones(2*L),-1)
    B=np.abs(np.linalg.inv(T)); D=np.abs(n[:,None]-n[None,:]); m=D>=L/4
    worst=min(worst,(-np.log(B[m]+1e-300)/D[m]).min()/np.log(lam))
print('Prop 2.2(c): min over samples of rate/log(lam) for |n-n\'|>=L/4:',worst,'(claimed >=0.5 for lam large)')
