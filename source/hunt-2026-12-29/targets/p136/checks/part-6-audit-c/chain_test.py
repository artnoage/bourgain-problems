# Independent numerical test of the mechanism of Section 34 (not a proof).
# Geodesics of the Jacobi metric (1+2V)|dX|^2 for H=h-V=1/2, h=|P|^2/2, constant U_j=u, W_j=w.
# Start: broken line through the lattice points g_i of the network. Minimise the energy of the curve with fixed end points g_0,g_{N+1}.
import numpy as np, sys, time
from scipy.optimize import minimize
def setup(m):
    N=2**(m-1); n=2*m+3
    def th(x):
        t=[x]
        for j in range(m+1): t.append(min(t[-1],2.0**(-j)-t[-1]))
        return t
    v=np.array([[2.0**-j for j in range(m+1)]+th(i*2.0**-m) for i in range(N+1)])
    g=np.zeros((N+2,n))
    for i in range(N+1): g[i+1]=g[i]+2*np.pi*2**m*v[i]
    return N,n,v,g
def forms(m):
    n=2*m+3; d=lambda j:j; y=lambda j:m+1+j
    E=np.zeros((m+1,n));A=np.zeros((m+1,n));B=np.zeros((m+1,n))
    for j in range(m): E[j,d(j)]=1;E[j,d(j+1)]=-2
    E[m,y(m+1)]=1
    for j in range(m+1):
        A[j,y(j+1)]=1;A[j,y(j)]-=1
        B[j,y(j+1)]=1;B[j,y(j)]=1;B[j,d(j)]=-1
    return E,A,B
def run(m,u,w,step=0.5,maxit=4000):
    N,n,v,g=setup(m); E,A,B=forms(m)
    assert np.allclose(np.round(g/(2*np.pi)),g/(2*np.pi))
    # check that V=0 on the lines
    pts=[];corner=[0]
    for i in range(N+1):
        L=np.linalg.norm(g[i+1]-g[i]); k=int(np.ceil(L/step))
        s=np.arange(k)/k
        pts.append(g[i]+s[:,None]*(g[i+1]-g[i])); corner.append(corner[-1]+k)
    X0=np.vstack(pts+[g[-1:]]); M=len(X0)-1
    def V(X,grad=True):
        e=X@E.T;a=X@A.T;b=X@B.T
        ca=1-np.cos(a);cb=1-np.cos(b)
        val=u*(1-np.cos(e)).sum(1)+w*(ca*cb).sum(1)
        if not grad: return val
        G=u*np.sin(e)@E+w*(np.sin(a)*cb)@A+w*(ca*np.sin(b))@B
        return val,G
    print("m",m,"N",N,"points",M,"max V on the initial broken line",V(X0,False).max())
    h=np.ones(M)*step
    def fun(q):
        X=X0.copy();X[1:-1]=q.reshape(M-1,n)
        D=X[1:]-X[:-1];Y=0.5*(X[1:]+X[:-1])
        val,G=V(Y); c=1+2*val          # H=|P|^2/2-V=1/2, so |P|^2=1+2V
        d2=(D*D).sum(1)
        f=0.5*(c*d2).sum()/step
        gr=np.zeros_like(X)
        t=(c[:,None]*D)/step
        gr[1:]+=t;gr[:-1]-=t
        t2=0.5*(d2[:,None]*G)/step
        gr[1:]+=t2;gr[:-1]+=t2
        return f,gr[1:-1].ravel()
    t0=time.time()
    r=minimize(fun,X0[1:-1].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=maxit,maxfun=2*maxit,maxcor=20,ftol=1e-15,gtol=1e-9))
    X=X0.copy();X[1:-1]=r.x.reshape(M-1,n)
    D=X[1:]-X[:-1];Y=0.5*(X[1:]+X[:-1])
    val=V(Y,False);c=1+2*val
    L=(np.sqrt(c)*np.linalg.norm(D,axis=1)).sum()
    L0=np.linalg.norm(X0[1:]-X0[:-1],axis=1).sum()
    print("iterations",r.nit,"grad",np.abs(r.jac).max(),"time %.1f"%(time.time()-t0))
    print("Jacobi length: broken line %.6f, minimiser %.6f, difference per corner %.6f"%(L0,L,(L0-L)/N))
    # crossing points with the sections z=z(g_i)
    out=[]
    for i in range(1,N+1):
        z=X[:,0];k=np.searchsorted(z,g[i,0]); 
        t=(g[i,0]-z[k-1])/(z[k]-z[k-1]); xi=X[k-1]+t*(X[k]-X[k-1])-g[i]
        out.append((np.abs(xi@E.T).max(),np.abs(xi[m+1:2*m+2]).max()))
    out=np.array(out)
    print("sections: max|e|_inf %.4f, max|y|_inf %.4f, monotone z: %s"%(out[:,0].max(),out[:,1].max(),bool((np.diff(X[:,0])>0).all())))
    P=np.sqrt(c)[:,None]*D/np.linalg.norm(D,axis=1)[:,None]
    dev=0
    for i in range(N+1):
        Pi=v[i]/np.linalg.norm(v[i]); z=0.5*(X[1:,0]+X[:-1,0])
        sel=(z>g[i,0])&(z<g[i+1,0]); dev=max(dev,np.linalg.norm(P[sel]-Pi,axis=1).max())
    print("max |P-P_i| on the i-th piece %.4f;   P_y0 at start %.4f, at the end %.4f"%(dev,P[0,m+1],P[-1,m+1]))
    print("gain linear per corner ~ |v_i-v_{i-1}|=%.4f; sqrt(w)=%.4f, sqrt(u)=%.4f, max possible V=%.3f"%(np.linalg.norm(v[1]-v[0]),w**.5,u**.5,2*(m+1)*u+4*(m+1)*w))
    return X
if __name__=="__main__":
    m=int(sys.argv[1]);u=float(sys.argv[2]);w=float(sys.argv[3]);it=int(sys.argv[4]) if len(sys.argv)>4 else 3000
    run(m,u,w,maxit=it)
