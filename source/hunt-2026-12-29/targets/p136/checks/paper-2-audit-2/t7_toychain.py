"""Toy model of the whole chain (Sections 5-8) restricted to V_1, Q=0:   H = |p|^2/2 - G(x) = 1/8,
   G = mu * sum_j (1-cos k^A_j.x)(1-cos k^B_j.x),  Euclidean norm (5.2), directions v_i from the tent maps (5.14),(5.15).
   Minimise the action sum |dx|^2/(2h) + h (G+1/8) with fixed end points c_0, c_{N+1} (all other points free!), start = polygon.
   A local minimum that stays near the polygon is the drifting orbit.  EVIDENCE ONLY, not a proof."""
import numpy as np, sys, time
from fractions import Fraction as Fr
from scipy.linalg import solveh_banded, cholesky, solve_triangular

def setup(m):
    d=m+2                                 # q=(z,y_0..y_m)
    Aq=np.zeros((m+1,d)); Bq=np.zeros((m+1,d)); Cq=np.zeros((m+1,d))
    for j in range(m+1):
        if j<m: Aq[j,1+j+1]+=1; Bq[j,1+j+1]+=1; Cq[j,1+j+1]+=1
        Aq[j,1+j]-=1; Bq[j,1+j]+=1; Bq[j,0]-=2.0**-j
    M=10*(Aq.T@Aq+Bq.T@Bq+Cq.T@Cq); M[0,0]+=10*sum(4.0**-j for j in range(m+1))
    R=cholesky(M)                         # M=R^T R, X=R q
    Rinv=np.linalg.inv(R)
    N=2**(m-1); V=[]
    for i in range(N+1):
        t=[Fr(i,2**m)]
        for j in range(m): t.append(min(t[-1],Fr(1,2**j)-t[-1]))
        V.append([1.0]+[float(x) for x in t])
    V=np.array(V)
    return d,N,R,Rinv,Aq@Rinv,Bq@Rinv,V

def action(X,h,mu,A,B,hess=True):
    D=np.diff(X,axis=0); mid=0.5*(X[1:]+X[:-1])
    a=mid@A.T; b=mid@B.T; ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b)
    G=mu*((1-ca)*(1-cb)).sum(1)
    S=(D**2).sum()/(2*h)+h*(G+0.125).sum()
    ga=mu*sa*(1-cb); gb=mu*(1-ca)*sb
    gm=ga@A+gb@B
    g=np.zeros_like(X)
    g[1:]+=D/h+0.5*h*gm; g[:-1]+=-D/h+0.5*h*gm
    if not hess: return S,g[1:-1]
    haa=mu*ca*(1-cb); hbb=mu*(1-ca)*cb; hab=mu*sa*sb
    H=np.einsum('nj,jk,jl->nkl',haa,A,A,optimize=True)+np.einsum('nj,jk,jl->nkl',hbb,B,B,optimize=True)
    T=np.einsum('nj,jk,jl->nkl',hab,A,B,optimize=True); H=H+T+T.transpose(0,2,1)
    return S,g[1:-1],H,G

def solve(X,h,mu,A,B,maxit=400,tol=1e-9,verbose=False):
    n,d=X.shape; nn=n-2; shift=1e-3
    S,g,H,G=action(X,h,mu,A,B)
    for it in range(maxit):
        gn=np.abs(g).max()
        if gn<tol: break
        diag=2/h*np.eye(d)+0.25*h*(H[:-1]+H[1:])           # interior points 1..n-2
        off=-1/h*np.eye(d)+0.25*h*H[1:-1]                   # between interior k,k+1
        bw=2*d
        ab0=np.zeros((bw,nn*d))
        for r in range(d):
            for c in range(r+1):                              # lower form ab[i-j,j]
                ab0[r-c,c::d]=diag[:,r,c]
            for c in range(d):
                ab0[d+r-c,c::d][:nn-1]=off[:,r,c]
        while True:
            ab=ab0.copy(); ab[0]+=shift
            try:
                s=solveh_banded(ab,-g.ravel(),lower=True).reshape(nn,d); ok=True
            except np.linalg.LinAlgError: ok=False
            if ok:
                sm=np.abs(s).max()
                if sm>0.5: s*=0.5/sm
                Y=X.copy(); Y[1:-1]+=s
                S1,g1,H1,G1=action(Y,h,mu,A,B)
                if S1<=S+1e-12*abs(S): break
            shift=max(4*shift,1e-10)
            if shift>1e6: return X,S,gn,it,False
        X,S,g,H,G=Y,S1,g1,H1,G1; shift=max(shift/6,1e-14)
        if verbose and it%10==0: print('   it',it,'S',S,'|g|',gn,'shift',shift,flush=True)
    return X,S,gn,it,gn<tol*1e3

def run(m,mu,h=1.0,i0=0,i1=None,verbose=False):
    d,N,R,Rinv,A,B,V=setup(m)
    if i1 is None: i1=N
    corners=[np.zeros(d)]
    for i in range(i0,i1+1): corners.append(corners[-1]+2*np.pi*2**m*(R@V[i]))
    pts=[corners[0][None,:]]
    for e in range(len(corners)-1):
        L=np.linalg.norm(corners[e+1]-corners[e]); k=max(4,int(round(L/(0.5*h))))
        t=np.arange(1,k+1)[:,None]/k
        pts.append(corners[e]+(corners[e+1]-corners[e])*t)
    X=np.concatenate(pts); 
    t0=time.time(); X,S,gn,it,ok=solve(X,h,mu,A,B,verbose=verbose)
    q=X@Rinv.T; z=q[:,0]
    worst=0; ys=[]
    for e in range(1,len(corners)-1):
        zc=(Rinv@corners[e])[0]; k=np.searchsorted(z,zc); k=min(max(k,1),len(z)-1)
        w=(zc-z[k-1])/(z[k]-z[k-1]) if z[k]!=z[k-1] else 0
        qq=q[k-1]+w*(q[k]-q[k-1])-Rinv@corners[e]
        ys.append(np.abs(qq[1:]).max())
    p=np.diff(X,axis=0)/h; en=0.5*(p**2).sum(1)-action(X,h,mu,A,B)[3]
    vh=[R@V[i]/np.linalg.norm(R@V[i]) for i in (i0,i1)]
    y1=lambda P:(Rinv@P)[2]*2                                 # component at the mode 38 is 2*y_1
    return dict(m=m,mu=mu,N=N,pts=len(X),it=it,ok=ok,g=gn,maxy=max(ys),mono=bool((np.diff(z)>0).all()),
                E=(en.min(),en.max()),dp0=np.linalg.norm(p[0]-0.5*vh[0]),dp1=np.linalg.norm(p[-1]-0.5*vh[1]),
                J38=(y1(p[0]),y1(p[-1])),t=time.time()-t0),X,q,ys

if __name__=='__main__':
    for m,mus in ((4,(0.3,0.1,0.03,0.01,0.003)),(5,(0.3,0.1,0.03,0.01,0.003,0.001))):
        for mu in mus:
            r,X,q,ys=run(m,mu)
            print('m=%d mu=%.4f sqrt(mu)*2^m=%.2f N=%d pts=%d it=%d conv=%s |g|=%.1e  max|y(xi_i)|=%.4f  z monotone %s  E in [%.4f,%.4f]  |p-p_0|=%.3f |p-p_N|=%.3f  J38: %.3f -> %.3f  (%.0fs)'%(
              m,mu,mu**.5*2**m,r['N'],r['pts'],r['it'],r['ok'],r['g'],r['maxy'],r['mono'],r['E'][0],r['E'][1],r['dp0'],r['dp1'],r['J38'][0],r['J38'][1],r['t']),flush=True)
