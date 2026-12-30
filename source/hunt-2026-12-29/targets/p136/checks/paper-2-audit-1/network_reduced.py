# Numerical experiment (NOT a proof): the network of lines of Theorem 2 in the reduced model on V_1.
# H = |p|^2/2 - U(x) with U = mu * sum_j (1-cos a_j)(1-cos b_j) on V_1 (Q = 0), energy 1/8, so |p|^2 = 1/4 + 2U.
# We look for a locally minimizing geodesic of the Jacobi metric which follows the polygon c_0, ..., c_{N+1}
# through all N corners, by Newton's method for the discretized length, with z as independent variable.
import numpy as np, sys, time
from numba import njit

@njit(cache=True)
def local(y,q,z,mu,m,Fy,Fq,Fyy,Fyq,Fqq,want):
    n=m+1; pi10=10.0
    U=0.0; G=0.0
    Uy=np.zeros(n); Uyy=np.zeros((n,n)); Gq=np.zeros(n); Gqq=np.zeros((n,n))
    for j in range(m+1):
        y1=y[j+1] if j<m else 0.0; q1=q[j+1] if j<m else 0.0
        t=0.5**j
        a=y1-y[j]; b=y1+y[j]-t*z
        ca=np.cos(a); sa=np.sin(a); cb=np.cos(b); sb=np.sin(b)
        U+=mu*(1-ca)*(1-cb)
        ua=mu*sa*(1-cb); ub=mu*(1-ca)*sb; uaa=mu*ca*(1-cb); uab=mu*sa*sb; ubb=mu*(1-ca)*cb
        Uy[j]+=-ua+ub
        Uyy[j,j]+=uaa-2*uab+ubb
        if j<m:
            Uy[j+1]+=ua+ub
            Uyy[j+1,j+1]+=uaa+2*uab+ubb
            Uyy[j,j+1]+=-uaa+ubb; Uyy[j+1,j]+=-uaa+ubb
        da=q1-q[j]; db=q1+q[j]-t
        G+=pi10*(da*da+db*db+q1*q1+t*t)
        Gq[j]+=2*pi10*(-da+db); Gqq[j,j]+=2*pi10*2
        if j<m:
            Gq[j+1]+=2*pi10*(da+db+q1); Gqq[j+1,j+1]+=2*pi10*3
            # cross terms -da... : d2/dq_j dq_{j+1} = -1+1 = 0
    A=np.sqrt(0.25+2*U); B=np.sqrt(G)
    if want:
        for i in range(n):
            Fy[i]=B*Uy[i]/A; Fq[i]=A*Gq[i]/(2*B)
        for i in range(n):
            for k in range(n):
                Fyy[i,k]=B*(Uyy[i,k]/A-Uy[i]*Uy[k]/A**3)
                Fyq[i,k]=Uy[i]/A*Gq[k]/(2*B)
                Fqq[i,k]=A*(Gqq[i,k]/(2*B)-Gq[i]*Gq[k]/(4*B**3))
    return A*B

@njit(cache=True)
def total(Y,h,mu,m):
    K=Y.shape[0]-1; n=m+1; s=0.0
    d1=np.zeros(n); d2=np.zeros((n,n))
    for k in range(K):
        s+=h*local(0.5*(Y[k]+Y[k+1]),(Y[k+1]-Y[k])/h,(k+0.5)*h,mu,m,d1,d1,d2,d2,d2,False)
    return s

@njit(cache=True)
def newton(Y,h,mu,m,shift):
    K=Y.shape[0]-1; n=m+1
    g=np.zeros((K+1,n)); D=np.zeros((K+1,n,n)); O=np.zeros((K,n,n))
    Fy=np.zeros(n); Fq=np.zeros(n); Fyy=np.zeros((n,n)); Fyq=np.zeros((n,n)); Fqq=np.zeros((n,n))
    for k in range(K):
        local(0.5*(Y[k]+Y[k+1]),(Y[k+1]-Y[k])/h,(k+0.5)*h,mu,m,Fy,Fq,Fyy,Fyq,Fqq,True)
        S=(Fyq+Fyq.T)/(2*h)
        g[k]+=h*(0.5*Fy)-Fq; g[k+1]+=h*(0.5*Fy)+Fq
        D[k]+=h*(0.25*Fyy-S+Fqq/h**2); D[k+1]+=h*(0.25*Fyy+S+Fqq/h**2)
        O[k]+=h*(0.25*Fyy-Fyq/(2*h)+Fyq.T/(2*h)-Fqq/h**2)       # block (k+1,k)
    # unknowns 1..K-1; block Cholesky
    L=np.zeros((K+1,n,n)); r=np.zeros((K+1,n)); M=np.zeros((K+1,n,n))
    I=np.eye(n); ok=True; mineig=1e300
    for k in range(1,K):
        T=D[k]+shift*I
        rhs=-g[k].copy()
        if k>1:
            # M_k = O[k-1] * inv(L_{k-1})^T
            X=np.linalg.solve(L[k-1],O[k-1].T.copy()).T
            M[k]=X; T=T-X@X.T; rhs=rhs-X@r[k-1]
        ev=np.linalg.eigvalsh(0.5*(T+T.T))[0]
        if ev<mineig: mineig=ev
        if ev<=0: return Y,-1.0,mineig,np.max(np.abs(g[1:K]))
        L[k]=np.linalg.cholesky(0.5*(T+T.T))
        r[k]=np.linalg.solve(L[k],rhs)
    d=np.zeros((K+1,n))
    for k in range(K-1,0,-1):
        rhs=r[k].copy()
        if k<K-1: rhs=rhs-M[k+1].T@d[k+1]
        d[k]=np.linalg.solve(L[k].T.copy(),rhs)
    gn=0.0
    for k in range(1,K):
        v=np.max(np.abs(g[k]))
        if v>gn: gn=v
    return d,1.0,mineig,gn

def tent(m,i):
    t=[i*2.0**-m]
    for j in range(m+1): t.append(min(t[j],2.0**-j-t[j]))
    return t
def run(m,mu,nh=24,verbose=True):
    N=2**(m-1); per=nh*2**m; h=2*np.pi/nh; K=(N+1)*per
    T=np.array([tent(m,i)[:m+1] for i in range(N+1)])
    Y=np.zeros((K+1,m+1)); c=np.zeros(m+1); corners=[c.copy()]
    for i in range(N+1):
        s=np.arange(1,per+1)[:,None]*h
        Y[i*per+1:(i+1)*per+1]=c+s*T[i]; c=c+2*np.pi*2**m*T[i]; corners.append(c.copy())
    corners=np.array(corners); P=Y.copy()
    val=total(Y,h,mu,m); shift=0.0; t0=time.time(); status='?'
    for it in range(200):
        d,ok,me,gn=newton(Y,h,mu,m,shift)
        if ok<0:
            shift=max(4*shift,1e-3*h); 
            if shift>1e3: status='failed'; break
            continue
        st=1.0
        while st>1e-6:
            Z=Y+st*d; v=total(Z,h,mu,m)
            if v<=val+1e-12*abs(val): break
            st/=2
        step=np.max(np.abs(st*d)); Y=Z; val=v
        if shift==0 and step<1e-9: status='converged, Hessian positive definite'; break
        shift=0.0 if shift<1e-6 else shift/8
        if np.max(np.abs(Y-P))>50: status='left the polygon'; break
    xi=np.array([np.max(np.abs(Y[i*per]-corners[i])) for i in range(1,N+1)])
    # momentum component at the mode 38: p_38 = |p| * 2 y_1' / |v(1,y')|, away from the corners
    def p38(k):
        q=(Y[k+1]-Y[k])/h; q=np.append(q,0.0); yy=np.append(0.5*(Y[k]+Y[k+1]),0.0); z=(k+0.5)*h; G=0;U=0
        for j in range(m+1):
            t=2.0**-j; da=q[j+1]-q[j]; db=q[j+1]+q[j]-t; G+=10*(da*da+db*db+q[j+1]**2+t*t)
            U+=mu*(1-np.cos(yy[j+1]-yy[j]))*(1-np.cos(yy[j+1]+yy[j]-t*z))
        return np.sqrt(0.25+2*U)*2*q[1]/np.sqrt(G)
    vN=np.sqrt(10*sum((abs(2.0**-j-2*tent(m,N)[j]))**2+tent(m,N)[j+1]**2+4.0**-j for j in range(m+1)))
    print('m=%d N=%d mu=%g  2^-m/mu^(1/2)=%.3f  nodes %d  %s (%d steps, %.0fs)  gradient %.1e'%(m,N,mu,2.0**-m/mu**.5,K+1,status,it+1,time.time()-t0,gn))
    print('   corners: max |y(xi_i)| = %.4f, median %.4f;  max distance from the polygon %.3f'%(xi.max(),np.median(xi),np.max(np.abs(Y-P))))
    print('   p_38 on the first edge %.5f, on the last edge %.5f  (rho_N = %.5f)'%(p38(per//2),p38(N*per+per//2),0.5/vN),flush=True)
    return Y,P,xi
if __name__=='__main__':
    for m,mu in ((4,1.0),(5,0.25),(6,0.25),(6,0.04),(7,0.04),(7,0.01),(8,0.01)): run(m,mu)
