# which eigenvalues of A on the imaginary axis have negative energy B(f,f)<0 ? (illustration for Prop. B.2, step 4-5; evidence only)
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src=open('vortex_spec.py').read().split("for m,lm in")[0]; exec(src)
for L,N in [(22.,140),(30.,180)]:
    r,ops=setup(L,N); 
    def weights_(L):
        s=r**2; L2=L**2; n=len(s); T=np.cos(np.outer(np.arange(n),np.arccos(np.clip(2*s/L2-1,-1,1)))); k=np.arange(n)
        mom=np.where(k%2==0,2/(1-k.astype(float)**2+(k==1)),0.)*L2/4; return np.linalg.lstsq(T,mom,rcond=None)[0]
    _w=weights_(L); w=_w; W2=np.concatenate([w,w]); I=np.eye(len(r))
    for m,l in [(1,4),(2,7)]:
        R=vortex(m); Hp=Dk(m+l)+I-2*np.diag(R**2); Hm=Dk(m-l)+I-2*np.diag(R**2); V=np.diag(R**2)
        Lb=np.block([[Hp,-V],[-V,Hm]]); Ab=np.block([[-1j*Hp,1j*V],[-1j*V,1j*Hm]])
        mu,ev=np.linalg.eig(Ab)
        for i in range(len(mu)):
            if abs(mu[i])<8:
                v=ev[:,i]; en=np.sum(W2*np.conj(v)*(Lb@v)).real/np.sum(W2*abs(v)**2)
                loc=np.sum(W2*abs(v)**2*(np.concatenate([r,r])<8))/np.sum(W2*abs(v)**2)
                if en<-1e-3 or abs(mu[i].real)>1e-3: print("L=%g m=%d l=%d mu=%.6f%+.6fi energy %.4f, part of L2 norm in r<8: %.4f"%(L,m,l,mu[i].real,mu[i].imag,en,loc),flush=True)
