"""As defect.py, for (M3): coins C_0 with a non-real node of X_C in the torus (corank 1), C = C_0 exp(i delta H).
Prediction: a vector alpha_- with alpha_-^2 = -1 and (x_-,alpha_-) of the order delta^(1/2)."""
from defect import *
def nodecoin(rng):
    while True:
        r1,r3=np.exp(rng.normal(0,.5,2)); w=np.exp(rng.normal(-.3,.4)); r=np.array([r1,w/r1,r3,w/r3]); A=np.array([1-r**-2.,np.zeros(4)])
        # find t>0 : sum t(1-r^-2)=0, sum (1-r^2)/t=0
        a=1-r**-2.; b=1-r**2.
        t=np.exp(rng.normal(0,.7,4))
        for _ in range(60):
            f=np.array([a@t,b@(1/t)]); J=np.array([a*t,-b/t]); 
            if np.linalg.norm(f)<1e-14: break
            h=np.linalg.lstsq(J,-f,rcond=None)[0]; t=t*np.exp(np.clip(h,-.5,.5))
        if abs(a@t)+abs(b@(1/t))>1e-12 or max(t)/min(t)>40: continue
        t/=t.sum(); al=rng.uniform(0,2*np.pi,4); a3=rng.uniform(0,2*np.pi,2); th=rng.uniform(0,2*np.pi)
        d=r*np.exp(1j*np.array([a3[0],th-a3[0],a3[1],th-a3[1]])); u=np.sqrt(t)*np.exp(1j*al); v=np.array([1,1,-1,-1])/u; p=np.conj(v)
        # C u = u/d, C p = conj(d) p ; same Gram matrices -> unitary extension
        X=np.array([u,p]).T; Y=np.array([u/d,np.conj(d)*p]).T
        if np.abs(X.conj().T@X-Y.conj().T@Y).max()>1e-9: continue
        def full(Z):
            Q,R=np.linalg.qr(np.hstack([Z,rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))])); return Q,R
        L=np.linalg.cholesky(X.conj().T@X).conj().T; X1=X@np.linalg.inv(L); Y1=Y@np.linalg.inv(L); Qx,_=full(X1); Qy,_=full(Y1); W=haar(rng,2)
        C=Y1@X1.conj().T+Qy[:,2:]@W@Qx[:,2:].conj().T
        D=np.diag(d)@C
        if np.abs(C@C.conj().T-np.eye(4)).max()>1e-9 or abs(np.linalg.det(np.eye(4)-D))>1e-9: continue
        return C,d
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); want=int(sys.argv[2]); num=int(sys.argv[3]); k=0
    while k<num:
        C0,d=nodecoin(rng); H=randherm(rng); res=[]; ok=True
        for dl in (1e-3,3e-4,1e-4,3e-5,1e-5):
            C=C0@expi(H,dl); s=struct(C)
            if s is None or s['n']!=want or slots(s) is None: ok=False; break
            val=periods(s); sl=slots(s); cl,b=integers(s,val,sl)
            if not b or b[0][0]>1e-3: ok=False; break
            _,mu,m,nu=b[0]; Gq,Bq=geom(mu,m,nu); Gi=Gq.inv(); G=np.array(Gq.tolist(),float); x=xvec(val,sl); V=Qf(x); x=x/np.sqrt(V); c=np.linalg.lstsq(np.array(Bq.T.tolist(),float),x,rcond=None)[0]
            S=sp.Matrix([list((Gi*Bq[:,i]).T) for i in range(8)]); L=lattice_basis(S); out=[]
            for Lz in (L,L/2):
                sh=short(Lz,G,c,1.25); out.append(min([abs(t[0]) for t in sh if abs(t[1]+1)<1e-6],default=9.))
            res.append((dl,V,*out))
        if not ok: continue
        k+=1; print("node r=%d |d|=%s mu=%s"%(want,np.round(np.abs(d),2),mu),["%.0e: %.4f %.4f"%(a,b,c_) for a,_,b,c_ in res],"ratio to delta^(1/2):",[round(b/a**.5,3) for a,_,_,b in res],"V %.0f"%res[-1][1],flush=True)
