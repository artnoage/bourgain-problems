# Monte Carlo illustration (not proof) of Prop. 5.4: ||Z_L(x,y)||_2 = O(L^{-3d/2}) at strong contrast.
# d=2, torus Z_N^2, edge conductances a in {lam,1} with probability 1/2 each (diagonal matrices), b=1-a.
# D_L = b (1-T_L b)^{-1}, T_L = K(1-S_L^2), S_L = exp(L^2 Delta), Z_L = S_{L/2}(D_L-E D_L)S_{L/2}.
import numpy as np, sys, time
N=int(sys.argv[1]); lam=float(sys.argv[2]); ns=int(sys.argv[3]); seed=int(sys.argv[4])
Ls=[1.0,2**.5,2.0,2**1.5,4.0,2**2.5]
if N<48: Ls=Ls[:5]
rng=np.random.default_rng(seed)
p=2*np.pi*np.fft.fftfreq(N)
P1,P2=np.meshgrid(p,p,indexing='ij')
xi=np.stack([np.exp(1j*P1)-1,np.exp(1j*P2)-1])           # 2,N,N
n2=(np.abs(xi)**2).sum(0)
Ksym=np.zeros((2,2,N,N),complex)
m=n2>0
for i in range(2):
    for j in range(2):
        Ksym[i,j][m]=xi[i][m]*np.conj(xi[j][m])/n2[m]
def kern(sym):   # kernel k(x)= mean_p sym(p) e^{ip x}
    return np.fft.ifft2(sym,axes=(-2,-1))
idx=np.arange(N)
X1,X2=np.meshgrid(idx,idx,indexing='ij'); X1=X1.ravel(); X2=X2.ravel()
d1=(X1[:,None]-X1[None,:])%N; d2=(X2[:,None]-X2[None,:])%N
def mat(k):  # scalar kernel -> N^2 x N^2 matrix
    return k[d1,d2]
res={}
Tm={};S={}
for L in Ls:
    s2=np.exp(-2*L*L*n2)
    k=kern(Ksym*(1-s2)).real
    T=np.zeros((2*N*N,2*N*N))
    for i in range(2):
        for j in range(2):
            T[i*N*N:(i+1)*N*N,j*N*N:(j+1)*N*N]=mat(k[i,j])
    Tm[L]=T
    S[L]=np.exp(-(L*L/4)*n2)
def smooth_both(D,s):   # S D S for scalar multiplier s acting on both indices, D block (N^2 x N^2)
    A=D.reshape(N,N,N,N)
    A=np.fft.ifft2(np.fft.fft2(A,axes=(0,1))*s[:,:,None,None],axes=(0,1))
    A=np.fft.ifft2(np.fft.fft2(A,axes=(2,3))*s[None,None,:,:],axes=(2,3))
    return A.real
acc={L:[] for L in Ls}
t0=time.time()
for it in range(ns):
    a=np.where(rng.random((2,N,N))<.5,lam,1.0); b=(1-a).reshape(-1)
    for L in Ls:
        M=np.eye(2*N*N)-Tm[L]*b[None,:]
        # D = b (1-Tb)^{-1};  D^T=D ; solve (1-T b) R = 1
        R=np.linalg.inv(M)
        D=b[:,None]*R
        A=smooth_both(D[:N*N,:N*N],S[L])   # the (1,1) entry
        r=int(round(L))
        diag=A[X1,X2,X1,X2]
        off=A[X1,X2,(X1+r)%N,X2]
        acc[L].append((diag,off))
    print('sample',it,'time %.1f'%(time.time()-t0),flush=True)
print('N=%d lam=%g samples=%d'%(N,lam,ns))
prev=None
for L in Ls:
    dg=np.concatenate([u[0] for u in acc[L]]); of=np.concatenate([u[1] for u in acc[L]])
    s1,s2_=dg.std(),of.std()
    line='L=%.3f  std Z(x,x)=%.4e  *L^3=%.4f   std Z(x,x+Le1)=%.4e *L^3=%.4f'%(L,s1,s1*L**3,s2_,s2_*L**3)
    if prev: line+='   local exponents %.2f %.2f'%(np.log(prev[1]/s1)/np.log(L/prev[0]),np.log(prev[2]/s2_)/np.log(L/prev[0]))
    prev=(L,s1,s2_); print(line)
