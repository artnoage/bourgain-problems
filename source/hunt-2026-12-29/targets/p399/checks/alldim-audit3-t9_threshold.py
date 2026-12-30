# Prop 3.1 in d=2 on a MODEL SET WITH A STRAIGHT LINE: Lambda'=m_{x0}(Lambda), x0=(1,0) in C_0, so C_0 becomes the line xi_1=-1/2.
# Window of side 1 around (-1/2,yc). s0=1/N. Y_good(alpha)= points of Lambda'(s0) with >=alpha n' kappa-non-spherical scales; Y_bad = the rest.
# X_1: strip orthogonal to the line (the classical enemy), strip parallel, random strips, a picture of Lambda. Norm of 1_X F 1_Y (unitary DFT, N^2 points) by power iteration.
import numpy as np, math
import scipy.fft as sf
from group import orbit
CC=orbit(1.5e-4); x0=np.array([1.0,0.0]); kap=.25; print("circles",len(CC))
q=(CC[:,0]-x0[0])**2+(CC[:,1]-x0[1])**2-CC[:,2]**2; reg=np.abs(q)>1e-9
IM=np.stack([(CC[reg,0]-x0[0])/q[reg],(CC[reg,1]-x0[1])/q[reg],CC[reg,2]/np.abs(q[reg])],1)
rng=np.random.default_rng(1)
def sets(N,yc):
    s0=1.0/N; n=int(math.log2(N)); g=(np.arange(N)+.5)/N; X=-1+g; Yv=yc-.5+g   # xi_1 in (-1,0), xi_2 around yc
    near=np.zeros((N,N),bool); mins=np.full((n+1,N,N),9.,np.float32)
    dl=np.abs(X+.5)[:,None]*np.ones((1,N)); near|=dl<=s0; 
    for j in range(n+1): mins[j]=dl
    for a,b,r in IM[IM[:,2]>=s0/8]:
        e=min(1.0,4*r)+2*s0
        i0=max(0,int((a-r-e+1)*N)); i1=min(N,int((a+r+e+1)*N)+1); j0=max(0,int((b-r-e-yc+.5)*N)); j1=min(N,int((b+r+e-yc+.5)*N)+1)
        if i0>=i1 or j0>=j1: continue
        D=np.abs(np.hypot(X[i0:i1,None]-a,Yv[None,j0:j1]-b)-r).astype(np.float32); near[i0:i1,j0:j1]|=D<=s0
        J=min(n,int(math.floor(math.log2(r/s0)+1e-9)))
        for j in range(J+1): mins[j,i0:i1,j0:j1]=np.minimum(mins[j,i0:i1,j0:j1],D)
    ns=sum((mins[j]>=kap*s0*2.0**j).astype(int) for j in range(n+1)); return near,ns,n
def norm(Xs,Y,its=80):
    N=len(Y); v=(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))*Y; s=0
    if not Y.any(): return 0.
    for it in range(its):
        v/=np.linalg.norm(v); w=sf.ifft2(v,norm='ortho',workers=-1)*Xs; v=sf.fft2(w,norm='ortho',workers=-1)*Y; s2=np.linalg.norm(w)
        if it>10 and abs(s2-s)<1e-5: break
        s=s2
    return s2
def strip(N,th,w=1.0):
    k=np.arange(N)-N//2; return np.abs(math.cos(th)*k[:,None]+math.sin(th)*k[None,:])<=w
def lamX(N):
    from t4_fup2d_help import dist_set
    xs=np.linspace(-1.03,1.03,N); return dist_set(CC[CC[:,2]>=.2/N],xs,1.5*2.06/N)

for yc in (0.0,0.35):
    for N in (128,256,512,1024,2048):
        near,ns,n=sets(N,yc); Xs=strip(N,math.pi/2); out=[]
        for extra in (0,1,2,3,4,5):
            Y=near&(ns>=3+extra); 
            # density on segments parallel to the line (Proposition M), all lengths >=1/8 of the window
            dens=max(Y[:,k*(N//8):(k+1)*(N//8)].mean(1).max() for k in range(8))
            out.append("ns>=%d: %.3f (max dens %.3f)"%(3+extra,norm(Xs,Y),dens))
        print("yc=%.2f N=%d n'=%d orth strip: "%(yc,N,n)+" | ".join(out),flush=True)
