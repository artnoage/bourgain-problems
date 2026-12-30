"""D5 (own code): S = unit circle in the plane x3=0, S' = circle in the plane x2=0 with centre (c,0,0), radius r, c^2=1+r^2 (linked).
Then |x-y|^2 = 2(c+r cos t)(c-cos s) on S x S': the phase does not oscillate at all after removal of unimodular factors.
theta_{S,S'}=1 since p+q=2<=d-1.  Norm of 1_X B_chi 1_Y for tubes of radius ~h around S and S' (3x3 nodes in the cross section)."""
import numpy as np
r=1.0; c=np.sqrt(1+r*r)
def tube(n,kind,h):
    s=2*np.pi*(np.arange(n)+.5)/n; g=h*np.array([-.75,0,.75]); w=(.75*h)**2
    A,B,C=np.meshgrid(s,g,g,indexing='ij'); A,B,C=A.ravel(),B.ravel(),C.ravel()
    if kind=='S': X=np.stack([(1+B)*np.cos(A),(1+B)*np.sin(A),C],1); ds=2*np.pi/n
    else: X=np.stack([c+(r+B)*np.cos(A),C,(r+B)*np.sin(A)],1); ds=2*np.pi*r/n
    return X,np.full(len(X),w*ds)
def bump(t):
    t=np.clip(t,1e-12,1-1e-12); f=np.exp(-1/t); g=np.exp(-1/(1-t)); return f/(f+g)
s=2*np.pi*np.arange(300)/300
X=np.stack([np.cos(s),np.sin(s),0*s],1); Y=np.stack([c+r*np.cos(s),0*s,r*np.sin(s)],1)
D2=((X[:,None]-Y[None])**2).sum(-1); sv=np.linalg.svd(D2,compute_uv=False); print('singular values of |x-y|^2 on S x S\':',sv[:3]/sv[0],' min distance',np.sqrt(D2.min()))
old=None
for h in (1/20,1/40,1/80,1/160):
    n=int(8/h); X,wx=tube(n,'S',h); Y,wy=tube(n,"S'",h)
    rng=np.random.default_rng(0); v=rng.normal(size=len(Y))+1j*rng.normal(size=len(Y)); v=v.astype(np.complex64)
    def rows(i,j):
        D=np.sqrt(((X[i:j,None]-Y[None])**2).sum(-1)); return (np.exp(2j*np.log(D)/h)*bump((D-.3)/.1)*np.sqrt(wx[i:j,None]*wy[None])*(2*np.pi*h)**-1.5).astype(np.complex64)
    K=[rows(i,min(len(X),i+1000)) for i in range(0,len(X),1000)]
    for it in range(25):
        v/=np.linalg.norm(v); u=[k@v for k in K]; z=sum(k.conj().T@a for k,a in zip(K,u)); l=np.sqrt(sum(np.linalg.norm(a)**2 for a in u)); v=z
    print('h=1/%d norm=%.4f norm/h^{1/2}=%.3f'%(round(1/h),l,l/np.sqrt(h)),'' if old is None else 'exponent %.3f'%np.log2(old/l),flush=True); old=l
