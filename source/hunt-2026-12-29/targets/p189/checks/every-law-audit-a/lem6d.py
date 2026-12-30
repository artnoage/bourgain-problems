# direct test of the statement of Lemma 6 (Bernoulli {a,b}, p=1/2): the linear map
# f -> ( f(A_lam(w)^T xi, A_lam'(w)^T xi') )_{w in {a,b}^h}, f in P (dim 9), smallest singular value / 2^{h/2}
import numpy as np, itertools
rng=np.random.default_rng(6)
def words(lam,xi,h,a,b):
    # all vectors A_lam(w)^T xi, w in {a,b}^h ; A(w)=A(w_h)...A(w_1); A(w)^T xi = A(w_1)^T ... A(w_h)^T xi
    Z=xi.reshape(1,2)
    for _ in range(h):
        out=[]
        for v in (a,b):
            At=np.array([[lam-v,1.0],[-1.0,0.0]])
            out.append(Z@At.T)
        Z=np.concatenate(out,0)
    return Z
def feat(Z,Zp):
    q=np.stack([Z[:,0]**2,Z[:,0]*Z[:,1],Z[:,1]**2],1); qp=np.stack([Zp[:,0]**2,Zp[:,0]*Zp[:,1],Zp[:,1]**2],1)
    return (q[:,:,None]*qp[:,None,:]).reshape(len(Z),9)
def prob_min(M,c):
    pass
for (a,b) in [(0.,1.),(0.,2.),(0.,0.3)]:
    for lam in [0.0,0.37,1.0,2.6]:
        row=[]
        for gam in [1,0.3,0.1,0.03,0.01,0.003]:
            best=np.inf
            for t in range(400):
                th=rng.uniform(0,np.pi); 
                if t%2==0: thp=th+gam*rng.normal()
                else: thp=rng.uniform(0,np.pi)
                xi=np.array([np.cos(th),np.sin(th)]); xp=np.array([np.cos(thp),np.sin(thp)])
                h=10
                M=feat(words(lam,xi,h,a,b),words(lam+gam,xp,h,a,b))
                s=np.linalg.svd(M,compute_uv=False)[-1]/2**(h/2)
                best=min(best,s)
            row.append(best)
        sl=np.diff(np.log(row))/np.diff(np.log([1,0.3,0.1,0.03,0.01,0.003]))
        print((a,b),"lam=%.2f"%lam," ".join("%.2e"%r for r in row)," slopes "," ".join("%.2f"%x for x in sl),flush=True)
