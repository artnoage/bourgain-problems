"""Lemma 1.2 in R^6 (and R^4, R^8): is the constant bounded as eps -> 0?  Greedy (hill climbing) maximisation of
min over the six spheres of dist(v(x), sphere) / (eps^(1/2)/vs) at fixed eps. Evidence only."""
import sys, numpy as np
sys.argv = [sys.argv[0]] + sys.argv[1:]
d = int(sys.argv[1]); p = (d-2)//2
rng = np.random.default_rng(5+d)
def vv(x): return np.concatenate([x,[x@x,1.0]])
def Dy(y,h): return np.concatenate([h,[2*y@h,0.0]])
def inv(z): return z/(z@z)
def refl(z): return np.eye(d)-2*np.outer(z,z)/(z@z)
def orth(A):
    Q,s,_=np.linalg.svd(A,full_matrices=False); return Q[:,s>1e-13*s[0]]
def proj(A): Q=orth(A); return Q@Q.T
def compl(A):
    Q=orth(A); n=Q.shape[0]; return np.linalg.svd(np.eye(n)-Q@Q.T)[0][:,:n-Q.shape[1]]
def dist_to(v,A): Q=orth(A); return np.linalg.norm(v-Q@(Q.T@v))
def F(y,U): return np.column_stack([vv(y)]+[Dy(y,U[:,i]) for i in range(U.shape[1])])
def value(par, l, eps):
    y=par[:d]; dy=par[d:2*d]; x=par[2*d:3*d]; A=par[3*d:3*d+d*l].reshape(d,l); K=par[3*d+d*l:].reshape(d,d)
    if np.abs(np.concatenate([y,x])).max()>1: return -1
    vs=np.linalg.norm(dy)
    if vs>1 or vs<1e-3: return -1
    yp=y+dy
    if min(np.linalg.norm(x-y),np.linalg.norm(x-yp))<.3: return -1
    z,z2=inv(x-y),inv(yp-y); e=(z-z2)/np.linalg.norm(z-z2)
    N=orth(A)
    if N.shape[1]<l: return -1
    S=K-K.T; S*=eps/np.linalg.norm(S,2)
    B=refl(e)@N; N2=orth(B+S@B)
    e_=np.linalg.norm(proj(B)-proj(N2),2)
    unit=np.sqrt(e_)/vs
    if unit>.05: return -1
    PN,P2=proj(N),proj(N2); I=np.eye(d)
    ua,sa,va=np.linalg.svd((I-PN)@P2); ub,sb,vb=np.linalg.svd((I-P2)@PN)
    v2,u2,v1,u1=va[0],ua[:,0],vb[0],ub[:,0]
    c=[]
    for w in (v1+v2,v1-v2,u1+u2,u1-u2):
        n=np.linalg.norm(w)
        W=(w/n)[:,None] if n>1e-13 else np.zeros((d,1))
        c.append(dist_to(vv(x),np.column_stack([F(y,W),vv(yp)])))
    c.append(dist_to(vv(x),np.column_stack([F(y,N),vv(yp)])))
    c.append(dist_to(vv(x),np.column_stack([F(y,compl(N)),vv(yp)])))
    return min(c)/unit
res={}
for l in (p,p+1):
    for eps in (1e-5,1e-7,1e-9,1e-11):
        best=0
        for start in range(12):
            # start near the critical region g ~ eps^(1/2)
            while True:
                y=rng.uniform(-1,1,d); x=rng.uniform(-1,1,d); u=rng.normal(size=d); u*=10**rng.uniform(-1.5,0)/np.linalg.norm(u)
                if min(np.linalg.norm(x-y),np.linalg.norm(x-y-u))>.35: break
            z,z2=inv(x-y),inv(u); e=(z-z2)/np.linalg.norm(z-z2)
            f=compl(e[:,None])@orth(rng.normal(size=(d-1,l)))
            al=np.sqrt(eps)*10**rng.uniform(-.5,.5)
            if rng.random()<.5: al=np.pi/2-al
            n1=np.cos(al)*e+np.sin(al)*f[:,0]
            A=np.column_stack([n1]+[f[:,i] for i in range(1,l)])
            par=np.concatenate([y,u,x,A.ravel(),rng.normal(size=d*d)])
            v=value(par,l,eps); step=np.ones_like(par)
            sc=1e-1
            for it in range(1500):
                q=par+sc*rng.normal(size=par.size)*np.concatenate([np.ones(3*d)*min(1,np.sqrt(eps)*rng.choice([1,30,1000])),np.ones(d*l)*np.sqrt(eps)*rng.choice([.1,1]),np.ones(d*d)])
                w=value(q,l,eps)
                if w>v: par,v=q,w; sc*=1.3
                else: sc*=.985
                if sc<1e-6: sc=1e-1
            best=max(best,v)
        res[(l,eps)]=round(float(best),2)
print("d =",d,res)
