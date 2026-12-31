"""Test of Step 1 of Lemma 2: formula (3.1), positivity, mass, coefficients.
(A) exact: for M = 2,...,24 the integral int zeta^lam dK_z is computed from the DEFINITION of K_z (expand the density as a
    Laurent polynomial in zeta with coefficients in Q[x0,x1,y,1/x0,1/x1,1/y], then integrate zeta^j over R_M: 1 if M|j, else 0) and
    compared with the right side of (3.1), as Laurent polynomials with rational coefficients. No aliasing formula is used on the left.
(B) floating point: K_z is evaluated at the points of R_M for random z; density >= 0, mass 1, int zeta^lam dK_z = (3.1).
"""
from fractions import Fraction as Fr
from collections import defaultdict
import numpy as np, random
random.seed(5); rng=np.random.default_rng(5)

def pos(a): return a if a>0 else type(a)(0)
def dist(l,M): r=l%M; return min(r,M-r)
def star(l,M):
    r=l%M; return r if 2*r<=M else r-M            # for |l|_M=M/2 the choice is irrelevant (factor 0)

def omega_terms(theta,M):                           # j -> coefficient (1-theta|j|/M)_+
    return {j:pos(1-theta*abs(j)/M) for j in range(-M,M+1) if pos(1-theta*abs(j)/M)!=0}

def left(lam,M,al,t0,t1):
    """int zeta^lam dK_z from the definition; keys (exponent of x0, of x1, of y)"""
    g=M//2; out=defaultdict(Fr)
    dens=defaultdict(Fr)                            # (power of zeta, e0, e1, ey) -> coefficient
    for j,c in omega_terms(t0,M).items(): dens[(j,-j,0,0)]+=al*c
    for j,c in omega_terms(t1,M).items():
        dens[(j,0,-j,0)]+=(1-al)*c
        dens[(j-g,0,-j,1)]+=(1-al)*c/2             # Re(y zeta^-g) = (y zeta^-g + ybar zeta^g)/2
        dens[(j+g,0,-j,-1)]+=(1-al)*c/2
    for (p,e0,e1,ey),c in dens.items():
        if (p+lam)%M==0: out[(e0,e1,ey)]+=c
    return {k:v for k,v in out.items() if v!=0}

def right(lam,M,al,t0,t1):
    g=M//2; out=defaultdict(Fr)
    W=lambda l,th:(pos(1-th*Fr(dist(l,M),M)),star(l,M))
    c,e=W(lam,t0); out[(e,0,0)]+=al*c
    c,e=W(lam,t1); out[(0,e,0)]+=(1-al)*c
    c,e=W(lam-g,t1); out[(0,e,1)]+=(1-al)*c/2
    c,e=W(lam+g,t1); out[(0,e,-1)]+=(1-al)*c/2
    return {k:v for k,v in out.items() if v!=0}

n=0
for M in range(2,25):
    assert 3*(M//2)>=M and dist(M//2,M)==M//2
    for t0 in [Fr(2),Fr(9,4),Fr(5,2),Fr(8,3),Fr(3)]:
        for t1 in [Fr(3),Fr(10,3),Fr(7,2),Fr(4)]:
            for al in [Fr(0),Fr(1,3),Fr(1)]:
                for lam in range(-M,2*M):
                    L=left(lam,M,al,t0,t1); R=right(lam,M,al,t0,t1); n+=1
                    assert L==R,(M,t0,t1,al,lam,L,R)
                    assert all(v>=0 for v in R.values()) and sum(R.values())<=1
                    if lam%M==0: assert R=={(0,0,0):1}
                    else: assert (0,0,0) not in R and len(R)<=4
print("(A) (3.1) exact:",n,"cases (M=2..24), all equal; coefficients >=0, sum <=1, no trivial character for lam!=0")

worst=0; mn=1e9
for M in range(2,41):
    z=np.exp(2j*np.pi*np.arange(M)/M); g=M//2
    for _ in range(40):
        x0,x1,y=np.exp(2j*np.pi*rng.random(3)); al=rng.random(); t0=2+rng.random()*2; t1=3+rng.random()
        om=lambda th,u:sum(max(0,1-th*abs(j)/M)*u**j for j in range(-M,M+1))
        d=al*om(t0,np.conj(x0)*z)+(1-al)*(1+(y*z**(-g)).real)*om(t1,np.conj(x1)*z)
        assert abs(d.imag).max()<1e-9; d=d.real; mn=min(mn,d.min())
        assert abs(d.mean()-1)<1e-10
        for lam in range(M):
            W=lambda l,th,x:max(0,1-th*dist(l,M)/M)*x**star(l,M)
            r=al*W(lam,t0,x0)+(1-al)*(W(lam,t1,x1)+.5*y*W(lam-g,t1,x1)+.5*np.conj(y)*W(lam+g,t1,x1))
            worst=max(worst,abs((z**lam*d).mean()-r))
print("(B) floating point, M=2..40: max error of (3.1) %.1e, smallest value of the density %.1e, mass 1"%(worst,mn))
