"""F1: explicit Borel choice of dir(L,y), L in Gr(j+2,6), j=1,2 (double precision, a test and no proof).
L0 = R v(y) + (L cap (P_L v(y))^perp),  F(y,U) = L0 cap F(y,R^4).
Checks: (1) for L=S(y,x;U0) the formula returns U0; (2) for L within eps of it the error is <= C eps;
(3) it does not use x; (4) the difference quotient in y is bounded;
(5) two-level example of R1: exponents of h^3 and w0^{om1/9} at both scales (exact)."""
import numpy as np
from fractions import Fraction as Fr
rng=np.random.default_rng(5)
v=lambda x: np.r_[x,x@x,1.0]
D=lambda x,h: np.r_[h,2*(x@h),0.0]
orth=lambda M: np.linalg.qr(M)[0]
P=lambda M: orth(M)@orth(M).T
def B(a,b): return a[4]*b[5]+a[5]*b[4]-2*(a[:4]@b[:4])
def sph(y,x,U): return orth(np.c_[v(y),np.array([D(y,U[:,j]) for j in range(U.shape[1])]).T,v(x)])
def direc(L,y):
    L=orth(L); vy=v(y); c=L.T@vy                      # coordinates of P_L v(y) in L
    K=np.linalg.svd(c[None,:])[2][1:].T               # orthogonal complement in L
    L0=orth(np.c_[vy,L@K])
    f=np.array([B(L0[:,j],vy) for j in range(L0.shape[1])])
    M=L0@np.linalg.svd(f[None,:])[2][1:].T            # L0 cap F(y,R^4)
    # an element of F(y,R^4) is s v(y)+D_y h : s = last coordinate, h = first four - s y
    H=np.array([M[:4,j]-M[5,j]*y for j in range(M.shape[1])]).T
    u,s,_=np.linalg.svd(H); return u[:,:L.shape[1]-2], s
worst={1:0,2:0}; exact=0; lip=0
for t in range(20000):
    j=rng.integers(1,3); y=rng.uniform(-1,1,4); x=rng.uniform(-1,1,4)
    if np.linalg.norm(x-y)<.3: continue
    U0=orth(rng.normal(size=(4,j))); L=sph(y,x,U0)
    U,_=direc(L,y); exact=max(exact,np.linalg.norm(P(U)-P(U0),2))
    eps=10.0**rng.uniform(-6,-3)
    L1=orth(L+eps*rng.normal(size=L.shape)); e=np.linalg.norm(P(L1)-P(L),2)
    U1,_=direc(L1,y); worst[int(j)]=max(worst[int(j)],np.linalg.norm(P(U1)-P(U0),2)/e)
    y2=y+eps*rng.normal(size=4)
    U2,_=direc(L1,y2); lip=max(lip,np.linalg.norm(P(U2)-P(U1),2)/(np.linalg.norm(y2-y)+e))
print("exact spheres: max error %.1e;  perturbed: max error/eps  j=1: %.1f  j=2: %.1f;  |x-y|>=0.3;  dependence on y: %.1f"%(exact,worst[1],worst[2],lip))
for eta in (Fr(1),Fr(1,1000)):
    beta=eta/3; om1=beta/10**6; A=Fr(5,4)**25; b1=Fr(1,10**5); b0=b1/A; om=b0*om1/10**5
    for k in (1,5):
        # exponents with respect to rho=r^K:  h_K=rho^{10 om}, h_S=rho^{10 om*10^7 k}
        print("eta=%s k=%d: h_K^3 > w0^{om1/9}: %s;  h_S^3 > w0^{om1/9}: %s"%(eta,k,30*om<b0*om1/9,30*om*10**7*k<b0*om1/9))
