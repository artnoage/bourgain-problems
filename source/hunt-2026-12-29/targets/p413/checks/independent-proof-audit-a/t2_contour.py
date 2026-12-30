# Lemma 4.1: check the contour formula (4.2), the bounds (4.1) and the location of the spectra
import numpy as np
rng=np.random.default_rng(3)
def lap(n): return np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
v=lambda x:np.cos(2*np.pi*x)
om=(np.sqrt(5)-1)/2
def test(m,lam,x1,x2,E,b1=0.91,C1=8.,verbose=False):
    n=np.arange(-m,m+1); w=(abs(n)>=0.9*m).astype(float); D=len(n); I=np.eye(D)
    T1=lap(D)+np.diag(lam*v(x1+n*om)-1j*lam*w); T2=lap(D)+np.diag(lam*v(x2+n*om)-1j*lam*w)
    thr=0.5*np.exp(m**b1); M=2*m*np.exp(m**b1)
    nrm=lambda A: 1/np.linalg.svd(A,compute_uv=False)[-1]
    hs=lambda z: np.linalg.norm(np.linalg.inv(T1-z*I))
    ev1=np.linalg.eigvals(T1); ev2=E-np.linalg.eigvals(T2)
    # Z: roots of HS=M near the real parts of eigenvalues
    zs=[]
    from scipy.optimize import brentq
    near=[e for e in ev1 if abs(e.imag)<2.0]
    # find Z by local analysis around each near eigenvalue
    ivs=[]
    for e in near:
        f=lambda t: np.log(hs(t))-np.log(M)
        c=e.real
        if f(c)>0:
            a=c-1e-3; b=c+1e-3
            while f(a)>0: a-=1e-2
            while f(b)>0: b+=1e-2
            ivs.append((brentq(f,a,c,xtol=1e-15,rtol=1e-15),brentq(f,c,b,xtol=1e-15,rtol=1e-15)))
    ivs.sort()
    # non-resonance on Z
    nonres=all(nrm(T2-(E-t)*I)<thr for (a,b) in ivs for t in np.linspace(a,b,5))
    # position: upper curve height at real part
    inside1=all(e.imag < ((1/(2*M)) if any(a<=e.real<=b for a,b in ivs) else -1/(2*M)) for e in ev1)
    outside2=all(e.imag > ((1/(2*M)) if any(a<=e.real<=b for a,b in ivs) else -1/(2*M)) for e in ev2)
    A=np.kron(T1,I)+np.kron(I,T2)-E*np.eye(D*D)
    Ainv=np.linalg.inv(A)
    # residue form of (4.2): sum over eigenvalues of T1 (inside)
    w1,V1=np.linalg.eig(T1); W1=np.linalg.inv(V1)
    S=sum(np.kron(np.outer(V1[:,i],W1[i,:]),np.linalg.inv(T2-(E-w1[i])*I)) for i in range(D))
    return nonres,inside1,outside2,np.linalg.norm(S-Ainv)/np.linalg.norm(Ainv),np.linalg.norm(Ainv,2),(len(ivs)),np.exp(3*m**0.95)
bad=0;cnt=0;mx=0
for trial in range(60):
    m=8; lam=6.; x1,x2=rng.uniform(0,1,2); E=rng.uniform(-2*lam,2*lam)
    r=test(m,lam,x1,x2,E); cnt+=1
    if r[0]: 
        mx=max(mx,r[3]); 
        if not (r[1] and r[2]): bad+=1; print('spectrum location fails',r)
        if r[4]>r[6]: print('norm too large',r)
print('trials',cnt,'violations of inside/outside',bad,'max rel. error of residue form',mx)
# a resonant example near the anti-diagonal for the even/odd symmetry, E=0:  x2=1/2-x1 -> E_a(x1)+E_a'(x2)=0 exactly
r=test(8,6.,0.123,0.5-0.123,0.0); print('type I crossing point: nonresonant?',r[0],' ||A^{-1}||=',r[4])
