# Numerical (floating point) check of (6.5), (G3), (G4) and (6.21) on the Lax operator of Benjamin-Ono.
import numpy as np
rng=np.random.default_rng(3)
def potential(q,M):
    # Pi u = -z Q'/Q, Q=prod(1-q_j z): coefficients hat u_n = sum_j q_j^n (n>=1)
    n=np.arange(1,M+1)
    return np.array([np.sum(q**k) for k in n])
def lax(uh,M):
    # (L f)_n = n f_n - sum_m hat u_{n-m} f_m on n>=0
    c=np.zeros(2*M+1,complex)
    c[M+1:]=uh[:M]; c[:M]=np.conj(uh[:M])[::-1]
    i=np.arange(M+1)
    T=c[(i[:,None]-i[None,:])+M]
    return np.diag(i.astype(float))-T
for N in (1,2,3,4):
    r=rng.uniform(0.2,0.75,N); q=r*np.exp(1j*rng.uniform(0,2*np.pi,N))
    M=700; uh=potential(q,M); L=lax(uh,M)
    lam=np.linalg.eigvalsh(L)
    ng=12
    gam=lam[1:ng+1]-lam[:ng]-1
    gam=np.where(np.abs(gam)<1e-9,0,gam)
    # tail sums
    S=np.array([gam[k:].sum() for k in range(ng)])  # S[k]=S_{k+1}
    lam_f=np.array([n-(gam[n:].sum()) for n in range(ng)])
    e0=np.zeros(M+1,complex); e0[0]=1
    v=[e0]
    for k in range(2): v.append(L@v[-1])
    E2=np.vdot(v[1],v[1]).real; E3=np.vdot(v[1],L@v[1]).real; E4=np.vdot(v[2],v[2]).real
    n=np.arange(1,ng+1)
    F2=np.sum(n*gam); F3=np.sum(n**2*gam)-np.sum(S**2)
    F4=0.5*F2**2+np.sum(n**3*gam)-3*np.sum((n-0.5)*S**2)+np.sum(S**3)
    # direct integrals
    u2=2*np.sum(np.abs(uh)**2)
    x=2*np.pi*np.arange(4096)/4096
    kk=np.arange(1,400); u=2*np.real(np.exp(1j*np.outer(x,kk))@uh[:399])
    H=np.sum(kk*np.abs(uh[:399])**2)-np.mean(u**3)/3
    print("N=%d gaps %s | lambda ok %.1e | E2: %.8f %.8f %.8f | E3: %.8f %.8f H=%.8f | E4: %.8f %.8f"%(N,np.round(gam[:N+1],5),np.max(np.abs(lam_f-lam[:ng])),E2,F2,u2/2,E3,F3,H,E4,F4))
# u = 2 a cos x (infinitely many gaps)
for a in (0.3,1.0):
    M=700; uh=np.zeros(M,complex); uh[0]=a; L=lax(uh,M); lam=np.linalg.eigvalsh(L); ng=60
    gam=lam[1:ng+1]-lam[:ng]-1; S=np.array([gam[k:].sum() for k in range(ng)])
    n=np.arange(1,ng+1); e0=np.zeros(M+1,complex); e0[0]=1; w=L@(L@e0)
    F2=np.sum(n*gam); F4=0.5*F2**2+np.sum(n**3*gam)-3*np.sum((n-0.5)*S**2)+np.sum(S**3)
    print("u=2a cos x, a=%.1f: E4 direct %.10f, by (6.21) %.10f"%(a,np.vdot(w,w).real,F4))
