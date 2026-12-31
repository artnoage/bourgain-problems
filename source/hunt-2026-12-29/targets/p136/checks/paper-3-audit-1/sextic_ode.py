# Numerical test (no proof) of Lemma 3.4, Lemma 3.5 and Remark 8.3 in the equation itself.
# Data: only the indices of a resonant sextic, all of modulus eps (so kappa.J=0), Y = z_{n1}z_{n2}z_{n3}conj(z_{m1}z_{m2}z_{m3}), Y(0)=i eps^6.
# Prediction of the normal form: d/dt|u_{m1}|^2 = 2*C6*Im Y + (higher order), C6 = (number of orders)*(-lambda^2/18)*sum 1/D over the allowed channels.
# Output: slope of the window averages of |u_{m1}|^2 against the integral of Im Y (least squares).
import numpy as np
from math import factorial
def D(G,a,b,c):
    u=(a[0]-c[0],a[1]-c[1]); v=(b[0]-c[0],b[1]-c[1])
    return G[0][0]*u[0]*v[0]+G[0][1]*(u[0]*v[1]+u[1]*v[0])+G[1][1]*u[1]*v[1]
def C6(G,lam,n,m,allowed=None):
    s=0.
    for j in range(3):
        a,b=[n[i] for i in range(3) if i!=j]
        for l in range(3):
            p=(a[0]+b[0]-m[l][0],a[1]+b[1]-m[l][1])
            if allowed is None or p in allowed: s+=1/D(G,a,b,m[l])
    mult=lambda t: factorial(3)//int(np.prod([factorial(t.count(x)) for x in set(t)]))
    return mult(n)*mult(m)*(-lam**2/18)*s
def slope(G,lam,eps,n,m,c,M=16,dt=0.01,modes=None,parts=16):
    k=np.fft.fftfreq(M,1.0/M); K1,K2=np.meshgrid(k,k,indexing='ij'); om=G[0][0]*K1**2+2*G[0][1]*K1*K2+G[1][1]*K2**2
    u=np.zeros((M,M),complex)
    for v in set(n)|set(m): u[v[0]%M,v[1]%M]=eps
    u[n[0][0]%M,n[0][1]%M]*=1j
    mask=np.ones((M,M))
    if modes is not None:
        mask[:]=0
        for v in modes: mask[v[0]%M,v[1]%M]=1
    T=c/eps**4; N=int(round(T/dt)); dt=T/N; E=np.exp(-1j*dt*om/2); W=N//parts
    f=lambda y:-1j*lam*mask*np.fft.fft2((lambda w:np.abs(w)**2*w)(np.fft.ifft2(y)*M*M))/(M*M)
    acc=0.; accI=0.; I=0.; xs=[]; ys=[]
    for s in range(1,N+1):
        u=E*u
        if modes is None: w=np.fft.ifft2(u)*M*M; w*=np.exp(-1j*lam*dt*np.abs(w)**2); u=np.fft.fft2(w)/(M*M)
        else: k1=f(u);k2=f(u+dt/2*k1);k3=f(u+dt/2*k2);k4=f(u+dt*k3); u=u+dt/6*(k1+2*k2+2*k3+k4)
        u=E*u
        Y=1.
        for a in n: Y*=u[a[0]%M,a[1]%M]
        for a in m: Y*=np.conj(u[a[0]%M,a[1]%M])
        I+=Y.imag*dt; acc+=abs(u[m[0][0]%M,m[0][1]%M])**2; accI+=I
        if s%W==0: xs.append(accI/W); ys.append(acc/W); acc=0.; accI=0.
    return np.polyfit(xs,ys,1)[0]
s2=2**.5; th=2**(1/3.)
G3=((1.,s2),(s2,3.)); Gdc=((1.,th/2),(th/2,th*th))
n83=((-2,0),(1,0),(1,0)); m83=((0,0),(0,-1),(0,1))
hexn=((1,0),(0,1),(-1,-1)); hexm=((-1,0),(0,-1),(1,1)); B=set(hexn)|set(hexm)|{(0,0)}
for lam in (1.,-1.):
  for eps in (0.1,0.07,0.05):
    print("lambda",lam,"eps",eps)
    print("  torus (1.3), sextic of Remark 8.3    : measured %8.4f  predicted %8.4f"%(slope(G3,lam,eps,n83,m83,0.01),2*C6(G3,lam,n83,m83)))
    print("  torus with (DC), hexagon, full       : measured %8.4f  predicted %8.4f"%(slope(Gdc,lam,eps,hexn,hexm,0.01),2*C6(Gdc,lam,hexn,hexm)))
    print("  the same, truncated to the 7 modes   : measured %8.4f  predicted %8.4f"%(slope(Gdc,lam,eps,hexn,hexm,0.01,modes=B),2*C6(Gdc,lam,hexn,hexm,B)))
