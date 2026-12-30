"""Global norms ||1_X B_chi(h) 1_Y|| for simple configurations of spheres (own code).
D1  d=2, X=Y= W h-neighbourhood of one circle            (rotation invariant: FFT in the angle)
D2  d=3, X=Y= W h-neighbourhood of a 2-sphere            (Funk-Hecke: Legendre transform)
D3  d=2, X near S1, Y near S2, S1 orthogonal to S2       (dense matrix, one layer, scaled by the thickness h)
D4  d=3, X near S1, Y near S2, orthogonal 2-spheres      (axial symmetry: Fourier modes)
(D5, linked circles in d=3: separate file test_d5_linked.py)
"""
import numpy as np
from numpy.linalg import norm
rng=np.random.default_rng(5)
def bump(t):          # smooth step: 0 for t<=0, 1 for t>=1
    t=np.clip(t,1e-12,1-1e-12); f=np.exp(-1/t); g=np.exp(-1/(1-t)); return f/(f+g)
def chi(D): return bump((D-0.4)/0.4)
def pnorm(M,it=80):
    v=rng.normal(size=M.shape[1])+1j*rng.normal(size=M.shape[1]); v/=norm(v); old=0
    for k in range(it):
        w=M.conj().T@(M@v); l=norm(w); v=w/l
        if k>10 and abs(l-old)<1e-5*l: break
        old=l
    return np.sqrt(l)
def slope(hs,ns): return np.polyfit(np.log(hs),np.log(ns),1)[0]
W=1.0; lay=np.arange(-W,W+0.01,0.5)
# D1
hs=[1/50,1/100,1/200,1/400,1/800,1/1600]; ns=[]
for h in hs:
    N=int(16/h); ph=2*np.pi*np.arange(N)/N; r=1+h*lay
    K=np.zeros((len(r),len(r),N),complex)
    for i,ri in enumerate(r):
        for j,rj in enumerate(r):
            D=np.sqrt(ri*ri+rj*rj-2*ri*rj*np.cos(ph)); D=np.maximum(D,1e-9)
            K[i,j]=np.fft.fft(np.exp(2j*np.log(D)/h)*chi(D))*(2*np.pi/N)*np.sqrt(ri*rj)*0.5*h/(2*np.pi*h)
    ns.append(max(np.linalg.svd(K[:,:,m],compute_uv=False)[0] for m in range(N)))
print('D1 one circle, d=2     ',['%.4f'%x for x in ns],'exponent %.3f'%slope(hs[2:],ns[2:]))
# D2
hs=[1/20,1/40,1/80,1/160,1/320]; ns=[]
for h in hs:
    Nq=int(12/h); t,w=np.polynomial.legendre.leggauss(Nq); r=1+h*lay; lmax=int(3/h)
    k=np.zeros((len(r),len(r),Nq),complex)
    for i,ri in enumerate(r):
        for j,rj in enumerate(r):
            D=np.sqrt(np.maximum(ri*ri+rj*rj-2*ri*rj*t,1e-18)); k[i,j]=np.exp(2j*np.log(D)/h)*chi(D)*ri*rj*0.5*h*(2*np.pi*h)**-1.5*2*np.pi
    best=0; P0=np.ones(Nq); P1=t.copy()
    for l in range(lmax):
        P=P0 if l==0 else P1
        best=max(best,np.linalg.svd((k*(w*P)).sum(-1),compute_uv=False)[0])
        if l>=1: P0,P1=P1,((2*l+1)*t*P1-l*P0)/(l+1)
    ns.append(best)
print('D2 one 2-sphere, d=3   ',['%.4f'%x for x in ns],'exponent %.3f'%slope(hs[1:],ns[1:]))
# D3
for ang,name in ((np.pi/2,'orthogonal'),(np.pi/3,'angle 60 deg')):
    hs=[1/50,1/100,1/200,1/400,1/800]; ns=[]
    r2=0.8; c=np.sqrt(1+r2*r2-2*r2*np.cos(np.pi-ang)) if name!='orthogonal' else np.sqrt(1+r2*r2)
    for h in hs:
        N=int(12/h); s=2*np.pi*np.arange(N)/N; X=np.stack([np.cos(s),np.sin(s)],1); Y=np.stack([c+r2*np.cos(s),r2*np.sin(s)],1)
        D=np.sqrt(((X[:,None]-Y[None])**2).sum(-1)); D=np.maximum(D,1e-9)
        M=np.exp(2j*np.log(D)/h)*chi(D)*(2*np.pi/N)*np.sqrt(r2)/(2*np.pi)    # (2 pi h)^-1 * h^{1/2} h^{1/2}
        ns.append(pnorm(M))
    print('D3 two circles d=2, %-12s'%name,['%.4f'%x for x in ns],'exponent %.3f'%slope(hs[1:],ns[1:]))
# D4
hs=[1/20,1/40,1/80,1/160]; ns=[]
r2=0.8; c=np.sqrt(1+r2*r2)
for h in hs:
    N=int(7/h); s=(np.arange(N)+.5)*np.pi/N; Np=int(10/h); ph=2*np.pi*np.arange(Np)/Np
    zx,rx=np.cos(s),np.sin(s); zy,ry=c+r2*np.cos(s),r2*np.sin(s)
    K=np.zeros((N,N,Np//2+1),complex)
    for i in range(N):
        D=np.sqrt(np.maximum((zx[i]-zy[:,None])**2+rx[i]**2+ry[:,None]**2-2*rx[i]*ry[:,None]*np.cos(ph)[None],1e-18))
        k=np.fft.fft(np.exp(2j*np.log(D)/h)*chi(D),axis=1)*(2*np.pi/Np)
        K[i]=k[:,:Np//2+1]*np.sqrt(rx[i]*ry*r2)[:,None]*(np.pi/N)*h*(2*np.pi*h)**-1.5
    mm=range(0,int(2.2/h),max(1,int(0.02/h)))
    ns.append(max(pnorm(K[:,:,m]) for m in mm if m<=Np//2))
print('D4 orthogonal 2-spheres',['%.4f'%x for x in ns],'exponent %.3f'%slope(hs[1:],ns[1:]))
# D5: see test_d5_linked.py
