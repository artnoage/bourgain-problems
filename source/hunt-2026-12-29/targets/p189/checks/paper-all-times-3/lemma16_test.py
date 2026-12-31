"""Lemma 16 on small one-dimensional Anderson boxes: V=V0+h, |h_x|<=a_x^{1+kappa}, slowly varying profile (as in (R1)), the same V0 and the same signs of h for all A.
Prints max_j,x |psi^_j(x)-phi_j(x)| e^{gamma|x-j|/8}/a_j^{1+k} and max_j |E^_j-lambda_j-(Sh)_j|/a_j^{2+2k}, divided by 1/gap (first-order perturbation theory predicts bounded numbers)."""
import numpy as np
from scipy.optimize import linear_sum_assignment
k=1/32
def eig(V):
    n=len(V); H=np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); return np.linalg.eigh(H)
def labels(U):
    r,c=linear_sum_assignment(-U**2); p=np.empty(U.shape[0],int); p[r]=c; return p
W=10.; n=41; x=np.arange(n)-n//2; dist=np.abs(x[:,None]-x[None,:])
rng=np.random.default_rng(5); S=[(rng.uniform(0,W,n),rng.uniform(-1,1,n)) for _ in range(300)]
for A in (1e-2,1e-3,1e-4,1e-5,1e-6):
    R1=[];R2=[];sh=[];bad=0
    for V0,z in S:
        a=A*np.exp(-0.02*abs(x)); h=z*a**(1+k); E0,U0=eig(V0); E1,U1=eig(V0+h)
        p0=labels(U0); p1=labels(U1); phi=U0[:,p0]; lam=E0[p0]; psi=U1[:,p1]; EE=E1[p1]
        gap=np.min(np.abs(lam[:,None]-lam[None,:])+10*(dist==0)+0*dist)
        if gap<4*A: bad+=1; continue
        O=psi.T@phi; pi=np.argmax(O**2,axis=0)
        assert len(set(pi))==n and np.all(O[pi,np.arange(n)]**2>.5)
        sg=np.sign(O[pi,np.arange(n)]); hpsi=psi[:,pi]*sg; hE=EE[pi]
        R1.append(gap*np.max(np.abs(hpsi-phi)*np.exp(.5*dist/8)/a[None,:]**(1+k))); R2.append(gap*np.max(np.abs(hE-lam-(phi**2).T@h)/a**(2+2*k))); sh.append(np.max(np.abs(pi-np.arange(n))))
    print(f'A={A:.0e}: samples {len(R1)} (left out: {bad}), gap*max ratio: eigenfunctions {max(R1):.3g} (median {np.median(R1):.2g}), energies {max(R2):.3g} (median {np.median(R2):.2g}); largest |pi(j)-j| {max(sh)}')
