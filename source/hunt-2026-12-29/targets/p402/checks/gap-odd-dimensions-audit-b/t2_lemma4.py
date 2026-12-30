from mob import *
from scipy.optimize import minimize
from scipy.linalg import expm
def proj(A): return A@A.T
def lines4(N,N2):
    d=N.shape[0]; Np=np.eye(d)-proj(N); N2p=np.eye(d)-proj(N2)
    A=Np@proj(N2); U,s,Vt=np.linalg.svd(A); g=s[0]; v2=Vt[0]; u2=U[:,0]
    B=N2p@proj(N); U,s,Vt=np.linalg.svd(B); v1=Vt[0]; u1=U[:,0]
    G=[v1+v2,v1-v2,u1+u2,u1-u2]
    # two-line version (second derivation (A)): top/bottom eigenvectors of P_N-P_N2
    w,V=np.linalg.eigh(proj(N)-proj(N2)); a=V[:,-1]; b=V[:,0]
    H=[a+b,a-b]
    return g,G,H
def dl(e,v):
    n=np.linalg.norm(v)
    if n<1e-14: return 1.0
    v=v/n; return np.linalg.norm(e-v*np.dot(e,v))
def config(d,l,theta,S):
    # N = span(first l), e = a e1 + b e2 with angle theta, N2 = exp(S) R_e N
    N=np.eye(d)[:,:l]; e=np.zeros(d); e[0]=np.cos(theta); e[l]=np.sin(theta)
    N2=expm(S)@Rv(e)@N; N2,_=np.linalg.qr(N2)
    return N,e,N2
def ratio(d,l,theta,S):
    N,e,N2=config(d,l,theta,S)
    eps=np.linalg.norm(proj(Rv(e)@N)-proj(N2),2); g,G,H=lines4(N,N2)
    if eps<1e-13 or g<1e-13: return 0,0,0,0
    r4=min(dl(e,v) for v in G)*g/(2*eps); r2=min(dl(e,v) for v in H)*g/eps
    a=np.cos(theta); b=np.sin(theta)
    r_ii=min(abs(a),abs(b))/(g+eps)
    return r4,r2,r_ii,eps/g
best={}
for d,l in ((3,1),(5,2),(5,3),(7,3),(7,4),(9,4)):
    m4=m2=mii=0
    for it in range(6000):
        th=rng.uniform(0,np.pi/2) if it%2 else 10**rng.uniform(-6,-0.1)
        if it%4>=2: th=np.pi/2-th
        X=rng.normal(size=(d,d)); 
        if it%3==0: # rank-2 adversarial generators
            i,j=rng.choice(d,2,replace=False); X=np.zeros((d,d)); X[i,j]=1
        S=(X-X.T); S*=10**rng.uniform(-8,-0.3)*max(np.sin(2*th),1e-6)/np.linalg.norm(S,2)
        r4,r2,ri,q=ratio(d,l,th,S)
        if q<=0.5: m4=max(m4,r4); m2=max(m2,r2)
        mii=max(mii,ri)
    # local maximisation of r4 with fixed eps/g <= 1/2
    idx=np.triu_indices(d,1)
    def obj(par,which):
        th=par[0]; X=np.zeros((d,d)); X[idx]=par[1:]; S=X-X.T
        r4,r2,ri,q=ratio(d,l,th,S)
        pen=max(0,q-0.5)*50
        return -(r4 if which==0 else r2)+pen
    o4=o2=0
    for st in range(8):
        p0=np.concatenate([[rng.uniform(0.02,1.5)],rng.normal(size=len(idx[0]))*10**rng.uniform(-3,-1)])
        for w in (0,1):
            r=minimize(obj,p0,args=(w,),method='Powell',options=dict(maxiter=40,maxfev=6000))
            th=r.x[0]; X=np.zeros((d,d)); X[idx]=r.x[1:]; q=ratio(d,l,th,X-X.T)
            if q[3]<=0.5: o4=max(o4,q[0]); o2=max(o2,q[1])
    print(f"d={d} l={l}: max dist(e,G) g/(2 eps) random {m4:.4f} optimised {o4:.4f} (claim <=1);  two-line version dist*g/eps random {m2:.4f} optimised {o2:.4f};  (ii) min(a,b)/(g+eps) max {mii:.4f} (claim <= 0.7071)")
