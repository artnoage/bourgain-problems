"""Test of the statement of Theorem A on random coins: r = number of critical levels on the circle (16 - 2*pairs of non-real points), R(C) from the first return amplitudes, smallest gap of the eigenvalues of R.
Critical levels: zeros of Disc(w)/w^4 (degree 16), from the discriminant of q = XY p_C (100 digits).  R: m_n = P U^n P exactly for n < L (k-grid L x L), renewal equation, R_N = sum a_n^* a_n,
extrapolation 2R_N-R_{N/2}; error estimate |R_N-R_{N/2}|."""
import numpy as np, sys, os
os.environ.setdefault("OMP_NUM_THREADS","1")
from multiprocessing import Pool
from flint import acb, acb_poly, ctx
def haar(rng):
    Z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); Q,R=np.linalg.qr(Z); d=np.diag(R); return Q*(d/abs(d))
def levels(C):
    ctx.prec=300
    c=[[acb(complex(C[i,j]).real,complex(C[i,j]).imag) for j in range(4)] for i in range(4)]
    # re-unitarise in high precision is not needed: only a count
    P0=acb_poly([0]); 
    # q as polynomial in Y (coeffs in X): dictionary (i,j)->poly in w, from principal minors
    import itertools
    def minor(S):
        if not S: return acb(1)
        from flint import acb_mat
        return acb_mat([[c[i][j] for j in S] for i in S]).det()
    q={}
    for n in range(5):
        for S in itertools.combinations(range(4),n):
            ex=1+(-1 if 1 in S else 0)+(1 if 0 in S else 0); ey=1+(-1 if 3 in S else 0)+(1 if 2 in S else 0); ew=(1 if 0 in S else 0)+(1 if 2 in S else 0)
            v=minor(S)*(-1)**n; q[ex,ey]=q.get((ex,ey),acb_poly([0]))+acb_poly([0]*ew+[v])
    z=acb_poly([0]); g=lambda i,j: q.get((i,j),z)
    r=[z]*5
    for i in range(3):
        for j in range(3): r[i+j]=r[i+j]+g(i,1)*g(j,1)-g(i,2)*g(j,0)*4
    e,d,cc,b,a=r; I=a*e*12-b*d*3+cc*cc; J=a*cc*e*72+b*cc*d*9-a*d*d*27-e*b*b*27-cc*cc*cc*2
    D=I*I*I*4-J*J; co=[D[k] for k in range(4,21)]
    return np.array([complex(x) for x in acb_poly(co).roots(tol=1e-20)]) if hasattr(acb_poly,'roots') else np.array([complex(x) for x in acb_poly(co).complex_roots()])
def Rof(C,L=384):
    k=2*np.pi*np.arange(L)/L; k1,k2=np.meshgrid(k,k[:L//2],indexing='ij'); k1=k1.ravel(); k2=k2.ravel()
    d=np.stack([np.exp(1j*k1),np.exp(-1j*k1),np.exp(1j*k2),np.exp(-1j*k2)],1); U=d[:,:,None]*C[None]; W=U@U; Z=np.broadcast_to(np.eye(4,dtype=complex),W.shape); m=[np.eye(4,dtype=complex)]
    for n in range(1,L//2): Z=W@Z; m.append(Z.mean(0))
    N=len(m)-1; a=[None]*(N+1); m=np.array(m); A=np.zeros_like(m); R=np.zeros((4,4),complex); H=None
    for n in range(1,N+1):
        A[n]=m[n]-np.einsum('nij,njk->ik',m[n-1:0:-1],A[1:n]) if n>1 else m[1]
        R=R+A[n].conj().T@A[n]
        if n==N//2: H=R.copy()
    return R,H
def job(seed):
    rng=np.random.default_rng(seed); C=haar(rng); w=levels(C); on=int(np.sum(abs(abs(w)-1)<1e-7)); off=[abs(abs(x)-1) for x in w if abs(abs(x)-1)>=1e-7]
    R,H=Rof(C); E=2*R-H; ev=np.linalg.eigvalsh(E); err=np.linalg.norm(R-H,2); return seed,on,(min(off) if off else 9.),np.diff(ev).min(),err,ev
if __name__=="__main__":
    n=int(sys.argv[1]); 
    with Pool(8) as P: out=P.map(job,range(1000,1000+n),chunksize=1)
    from collections import defaultdict
    T=defaultdict(list)
    for o in out: T[o[1]].append(o)
    for r in sorted(T): 
        g=[o[3] for o in T[r]]; print("r =",r," coins:",len(g)," smallest gap %.3g, median %.3g"%(min(g),np.median(g))," largest |R_N-R_{N/2}| %.2g"%max(o[4] for o in T[r])," closest non-real level to the circle %.2g"%min(o[2] for o in T[r]))
    s=sorted(out,key=lambda o:o[3])[:5]
    for o in s: print("  small gap: seed",o[0],"r =",o[1],"gap %.3g"%o[3],"error estimate %.2g"%o[4],"eigenvalues",np.round(o[5],5))
