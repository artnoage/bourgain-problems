# d=4 PDE with fast tensor preconditioner: A = A1 (x) I + I (x) A2 (separable potential), Newton + GMRES on (I - A^{-1} 2 wt g)
import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, gmres
from ground import ground, consts
from math import pi, sqrt
from scipy.interpolate import BarycentricInterpolator
q=consts(4); c=q['c']; cp=q['cp']; b=q['b']; Sig=q['cp']/(8*pi**2)
r,u,ur,wq=ground(2,2.0,2.0)
bi=BarycentricInterpolator(r,u)
def U2(R):
    R=np.asarray(R); out=np.zeros_like(R); s=R<r[0]-1e-9; out[s]=bi(R[s]); return out
def sincD2(N,h):
    i=np.arange(N); K=i[:,None]-i[None,:]
    D=-2*(-1.)**K/(h*h*np.where(K==0,1,K)**2)
    D[i,i]=-pi**2/(3*h*h); return D
def solve(m1,m2,N=80,Lh=14.0,verbose=False,tol=1e-11):
    x=np.linspace(-Lh,Lh,N); h=x[1]-x[0]
    t1=sqrt(2)*m1+x; t2=sqrt(2)*m2+x
    if t1[0]<=0 or t2[0]<=0: raise ValueError
    D=sincD2(N,h)
    A1=-D+np.diag(.5+(m1**2-.25)/t1**2); A2=-D+np.diag(.5+(m2**2-.25)/t2**2)
    e1,Q1=np.linalg.eigh(A1); e2,Q2=np.linalg.eigh(A2); E=e1[:,None]+e2[None,:]
    Ainv=lambda f: Q1@((Q1.T@f@Q2)/E)@Q2.T
    # scale: G = g/sqrt(2 m1 m2), weight becomes sqrt(2 m1 m2)/sqrt(t1 t2) = O(1)
    sc=sqrt(2*m1*m2); wt=sc/np.sqrt(np.outer(t1,t2))
    X1,X2=np.meshgrid(x,x,indexing='ij')
    G=U2(np.sqrt(X1**2+X2**2))/wt
    hist=[]
    for it in range(25):
        F=G-Ainv(wt*G*G)
        op=LinearOperator((N*N,N*N),matvec=lambda v: (v.reshape(N,N)-Ainv(2*wt*G*v.reshape(N,N))).ravel())
        dg,info=gmres(op,F.ravel(),rtol=1e-10,atol=0,restart=80,maxiter=10)
        dg=dg.reshape(N,N); G=G-dg
        nr=np.max(np.abs(dg))/np.max(np.abs(G)); hist.append(nr)
        if verbose: print(it,nr,info)
        if nr<tol: break
    M=4*pi**2*np.sum(G*G)*h*h*sc**2
    P=4*pi**2*np.sum(wt*G**3)*h*h*sc**2
    com1=np.sum(G*G*X1)/np.sum(G*G); com2=np.sum(G*G*X2)/np.sum(G*G)
    return M,P/3/M-1,G.min()/G.max(),G.max(),com1,com2,nr
if __name__=="__main__":
    print("c=%.8f c'=%.8f"%(c,cp),flush=True)
    for (m1,m2) in [(11,11),(16,16),(24,24),(32,32),(48,48),(64,64),(96,96),(12,24),(16,32),(24,48),(32,64),(12,36),(16,48),(24,72)]:
        M,chk,gm,gM,c1,c2,nr=solve(m1,m2)
        t=m1/m2
        print("m=(%d,%d) M=%.8f  M-c m1 m2=%.6f  predicted c'(t+1/t)=%.6f  diff=%.6f diff*m1*m2=%.3f | M=P/3 check %.1e min g/max g %.1e  step %.1e com %.4f %.4f"%(m1,m2,M,M-c*m1*m2,cp*(t+1/t),M-c*m1*m2-cp*(t+1/t),(M-c*m1*m2-cp*(t+1/t))*m1*m2,chk,gm,nr,c1,c2),flush=True)
