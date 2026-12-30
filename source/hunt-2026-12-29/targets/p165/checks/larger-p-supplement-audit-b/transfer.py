# Transfer operator check of the measures mu^theta (radial sector, z in C=R^2): H_q=-1/2 Lap+1/2|z|^2+q|z|^{p+1}/(p+1)
# Law of |phi(0)| under the measure with coefficient q(x): product of two half-line vectors.
import numpy as np, scipy.linalg as sl
def setup(p,rmax=6.0,n=1200):
    h=rmax/n; r=(np.arange(n)+0.5)*h         # cell centred grid, measure r dr
    # symmetric discretisation of -1/2 (1/r)(r f')' in L^2(r dr)
    rp=np.arange(1,n)*h
    d=np.zeros(n); e=-0.5*rp/h**2/np.sqrt(r[:-1]*r[1:])
    d[:-1]+=0.5*rp/h**2/r[:-1]; d[1:]+=0.5*rp/h**2/r[1:]; d[-1]+=0.5*(rmax)/h**2/r[-1]
    return r,h,d,e
def H(q,p,s):
    r,h,d,e=s
    return np.diag(d+0.5*r**2+q*r**(p+1)/(p+1))+np.diag(e,1)+np.diag(e,-1)
for p in (3,7):
    s=setup(p); r,h,_,_=s
    H1=H(1.0,p,s); H0=H(0.0,p,s)
    w1,V1=sl.eigh(H1,subset_by_index=[0,60]); w0,V0=sl.eigh(H0,subset_by_index=[0,5])
    g1=V1[:,0]; g0=V0[:,0]
    print("p=%d: H_1 radial eigenvalues"%p,np.round(w1[:3],4)," H_0:",np.round(w0[:3],4),"(exact 1,3,5)")
    m1=(g1**2*r**2).sum()
    print("   E|phi(0)|^2 under mu:",round(m1,6),"  under g:",round((g0**2*r**2).sum(),6))
    c=V1.T@g0
    for R in (0.5,1,2,3,4,6):
        # coefficient 1 on [-R,R], 0 outside: half-line vector exp(-R H1) g0
        v=V1@(np.exp(-R*(w1-w1[0]))*c); rho=v**2; rho/=rho.sum()
        print("   R=%4.1f  |E_R-E_inf| = %.3e   ratio to exp(-gap*R): %.3f"%(R,abs((rho*r**2).sum()-m1),abs((rho*r**2).sum()-m1)/np.exp(-(w1[1]-w1[0])*R)))
print("== tail of the one point law under coefficient theta (constant): -log P(|phi|>H) / (theta^{1/2} H^{(p+3)/2}) ==")
from numpy import sqrt
from scipy.integrate import quad
for p in (3,7):
    for th in (1.0,0.1,0.01):
        s=setup(p,rmax=7.0 if th>0.05 else 8.0,n=1600); r,h,_,_=s
        w,V=sl.eigh(H(th,p,s),subset_by_index=[0,0]); g=np.abs(V[:,0])
        out=[]
        for A in (1.5,2,2.5,3,3.5):
            tail=(g[r>A]**2).sum()
            if tail<1e-26: continue
            act=2*quad(lambda x: sqrt(x*x+2*th*x**(p+1)/(p+1)),0,A)[0]
            out.append("H=%.1f thH^{p-1}=%.2g: -logP=%.2f, WKB action=%.2f, c=%.2f"%(A,th*A**(p-1),-np.log(tail),act,-np.log(tail)/(sqrt(th)*A**((p+3)/2))))
        print(" p=%d theta=%g:"%(p,th)); [print("     ",o) for o in out]
    print("  limit c = 4*sqrt(2/(p+1))/(p+3) = %.3f"%(4*np.sqrt(2/(p+1))/(p+3)))
