# Patterson-Sullivan data for Gamma = <+-1, (2 3;1 2), (6 35;1 6)>, by Chebyshev collocation.
import numpy as np
A=[np.array([[2,3],[1,2]]),np.array([[6,35],[1,6]])]
inv=lambda g: np.array([[g[1,1],-g[0,1]],[-g[1,0],g[0,0]]])
G=[A[0],A[1],inv(A[0]),inv(A[1])]          # letters 0,1,2,3 ; bar(i)=(i+2)%4
I=[(1.,3.),(5.,7.),(-3.,-1.),(-7.,-5.)]    # I_i = image half plane of g_i
bar=lambda i:(i+2)%4
n=24
k=np.arange(n); th=(2*k+1)*np.pi/(2*n)
nodes=[ (a+b)/2+(b-a)/2*np.cos(th) for a,b in I]
def bary(j,x):
    # row of interpolation matrix from nodes[j] to point x
    a,b=I[j]; u=(x-(a+b)/2)/((b-a)/2)
    w=(-1.)**k*np.sin(th); d=u-np.cos(th)
    if np.any(np.abs(d)<1e-15): return (np.abs(d)<1e-15).astype(float)
    r=w/d; return r/r.sum()
def Lmat(s):
    M=np.zeros((4*n,4*n),dtype=complex if np.iscomplexobj(np.array(s)) else float)
    for j in range(4):
        for p,x in enumerate(nodes[j]):
            for i in range(4):
                if i==bar(j): continue
                g=G[i]; den=g[1,0]*x+g[1,1]
                y=(g[0,0]*x+g[0,1])/den
                M[j*n+p,i*n:(i+1)*n]+=np.abs(den)**(-2*s)*bary(i,y)
    return M
def lead(s):
    return np.max(np.linalg.eigvals(Lmat(s)).real)
lo,hi=0.2,0.95
for _ in range(60):
    m=(lo+hi)/2
    if lead(m)>1: lo=m
    else: hi=m
delta=(lo+hi)/2
M=Lmat(delta)
w,V=np.linalg.eig(M); i0=np.argmin(abs(w-1)); h=V[:,i0].real; h/=h[np.argmax(abs(h))]
w2,W=np.linalg.eig(M.T); i1=np.argmin(abs(w2-1)); mu=W[:,i1].real; mu/=mu.sum()   # mu(Lambda)=1
allx=np.concatenate(nodes); lab=np.repeat(np.arange(4),n)
# h0(x)=int_{Lambda\I_j}|x-xi|^{-2delta} dmu
h0=np.array([sum(mu[q]*abs(allx[p]-allx[q])**(-2*delta) for q in range(4*n) if lab[q]!=lab[p]) for p in range(4*n)])
if __name__=="__main__":
    print("delta",delta)
    print("eigenfunction proportional to h0: ratio spread",np.ptp(h0/h)/np.mean(h0/h), " residual",np.max(abs(M@h0-h0)))

def Lder(s):
    M=np.zeros((4*n,4*n))
    for j in range(4):
        for p,x in enumerate(nodes[j]):
            for i in range(4):
                if i==bar(j): continue
                g=G[i]; den=g[1,0]*x+g[1,1]; y=(g[0,0]*x+g[0,1])/den
                M[j*n+p,i*n:(i+1)*n]+=-2*np.log(abs(den))*np.abs(den)**(-2*s)*bary(i,y)
    return M
kappa=-mu@(Lder(delta)@h0)      # = int tau_0 h_0 dmu
if __name__=="__main__":
    print("kappa_* ",kappa, " mu(h0)",np.sum(mu*h0), "lambda'(delta)", (lead(delta+1e-5)-lead(delta-1e-5))/2e-5, -kappa/np.sum(mu*h0))
