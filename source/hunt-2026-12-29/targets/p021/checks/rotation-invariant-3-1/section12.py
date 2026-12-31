"""Section 12 (second reader): (12.1) for random idempotent matrices, (12.3) for random matrices."""
import numpy as np
rng=np.random.default_rng(1)
nrm=lambda A: np.abs(A).sum(1).max() if A.size else 0.0
cnt=0; worst=0
for trial in range(4000):
    n=rng.integers(2,8); n1=rng.integers(1,n); rk=rng.integers(1,n)
    S=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    if trial%2: # make the second block small
        S[n1:,:rk]*=0.1
    P=S[:,:rk]@np.linalg.inv(S)[:rk,:]
    A,B,Bp,D=P[:n1,:n1],P[:n1,n1:],P[n1:,:n1],P[n1:,n1:]
    if nrm(D)>=0.95: continue
    cnt+=1
    R=np.linalg.inv(np.eye(n-n1)-D); F=A+B@R@Bp
    sc=max(1,nrm(P))**3*max(1,nrm(R))
    e=max(np.abs(A@F-A).max(),np.abs(Bp@F-Bp).max(),np.abs(F@F-F).max(),np.abs(A@B-B@(np.eye(n-n1)-D)).max())/sc
    worst=max(worst,e); assert nrm(F)>=1-1e-6     # F=0 would give P=0; an idempotent F != 0 has norm >= 1
print("(12.1):",cnt,"random idempotents with ||D||<0.95, relative defect",worst)
# (12.3): matrices over an algebra of multipliers; model: 𝔄 = functions on a finite set I with the norm of l^1-convolution (Fourier algebra of Z_M)
def an(M,f):      # norm in the Fourier algebra A(Z_M): sum |inverse transform|
    return np.abs(np.fft.ifft(f,axis=-1)).sum(-1)
bad=0; mx=0; used=0
for trial in range(4000):
    M=int(rng.integers(2,12)); p=int(rng.integers(1,4))
    G=(rng.normal(size=(p,p,M))+1j*rng.normal(size=(p,p,M)))*rng.random()*0.1/p
    pt=np.abs(G).sum(1).max()
    if pt>1/8: continue
    r=G-np.einsum('ilm,ljm->ijm',G,G)
    nG=an(M,G).sum(1).max(); nr=an(M,r).sum(1).max()
    if 4*nr>=1: continue
    used+=1; mx=max(mx,nG/nr); assert nG<=2*nr+1e-12
print("(12.3):",used,"cases, max ||G||/||r|| =",mx)
