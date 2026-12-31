# independent check of (5.24),(5.25): Poisson integral of the density formula against 2Re M(z)-1 from the time evolution
import numpy as np
from evolve import *
from numpy.polynomial.legendre import leggauss
C=np.array([[1,2,2],[2,-2,1],[2,1,-2]])/3
_,_,b=Rseq(C,TRI,420)
gx,gw=leggauss(400)
def rho_blocks(x):
    """rho_-, rho_+ (2x2, hermitian, basis e0,(e1+e2)/sqrt2) at x in (0,pi) by the formula; substitution s=s0+v^2, s=-(4tau+v^2), v=t/(1-t)"""
    tau=np.tan(x/2); r=np.roots([1,0,12,-16*tau]); s0=r[np.abs(r.imag)<1e-9].real[0]
    t=(gx+1)/2; w=gw/2; v=t/(1-t); dv=w/(1-t)**2
    s=s0+v*v; dmu1=2*np.sqrt(s+4*tau)/(s*(16+s*s)*np.sqrt(s*s+s*s0+s0*s0+12))*dv; Y1=v*v*(s*s+s*s0+s0*s0+12)/(s+4*tau)
    u=4*tau+v*v; dmu2=2*v*v/(u*(16+u*u)*np.sqrt(u**3+12*u+16*tau))*dv; s2=-u; Y2=(u**3+12*u+16*tau)/(v*v)
    S=np.concatenate([s,s2]); D=np.concatenate([dmu1,dmu2]); Y=np.concatenate([Y1,Y2])
    minus=4/np.pi*(Y*D).sum()
    W=np.array([np.sqrt(2/3)*(1-1j*S/4),np.sqrt(1/3)*(1+1j*S/2)])
    plus=48/np.pi*np.einsum('in,jn,n->ij',W,W.conj(),D)
    V=.5*((S[:,None]-S[None,:])**2*D[:,None]*D[None,:]).sum()
    assert abs(np.linalg.det(plus).real-288/np.pi**2*V)<1e-9*max(1,V)
    return minus,plus
# grid in x: Gauss-Legendre on dyadic pieces near 0 and pi
g2,w2=leggauss(12); edges=np.unique(np.concatenate([np.pi*2.0**-np.arange(1,40),np.pi-np.pi*2.0**-np.arange(1,30)])); edges=np.concatenate([[0],edges,[np.pi]])
edges=np.unique(np.concatenate([edges,np.linspace(0.05,3.1,60)]))
X=np.concatenate([(a+c)/2+(c-a)/2*g2 for a,c in zip(edges[:-1],edges[1:])]); Wt=np.concatenate([(c-a)/2*w2 for a,c in zip(edges[:-1],edges[1:])])
ok=(X>1e-11)&(X<np.pi-1e-8); X=X[ok]; Wt=Wt[ok]
B=[rho_blocks(x) for x in X]; m=np.array([q[0] for q in B]); p=np.array([q[1] for q in B])
print('int rho_- dm = %.8f, int rho_+ dm ='%(m@Wt/np.pi), np.round(np.einsum('nij,n->ij',p,Wt).real/np.pi,8).tolist(),' (exact: 1 and the identity)')
O=np.array([[1,0,0],[0,2**-.5,2**-.5],[0,2**-.5,-2**-.5]])          # new basis e0,(e1+e2)/r2,(e1-e2)/r2
n=np.arange(b.shape[0])
for rad,om in ((.97,.3),(.97,1.0),(.95,2.2),(.96,.05)):
    z=rad*np.exp(1j*om); M=np.einsum('nij,n->ij',b,z**n); lhs=O@(M+M.conj().T-np.eye(3))@O.T
    # rho(e^{i om'}) depends on x=3 om'; Poisson kernel of the variable w=z^3
    r3=rad**3; x0=3*om; P=lambda x:(1-r3**2)/(1-2*r3*np.cos(x-x0)+r3**2)
    mi=((P(X)+P(-X))*m)@Wt/(2*np.pi); pl=np.einsum('nij,n->ij',p,P(X)*Wt)/(2*np.pi)+np.einsum('nij,n->ij',p.conj(),P(-X)*Wt)/(2*np.pi)
    rhs=np.zeros((3,3),complex); rhs[:2,:2]=pl; rhs[2,2]=mi
    print('z=%.2f e^{%.2fi}: max |difference| = %.2e'%(rad,om,np.abs(lhs-rhs).max()))
# the two integrals of Lemma 5.11 with floating point numbers
vp=1+3/8*np.cos(X)-1/4*np.cos(2*X); det=np.array([np.linalg.det(q).real for q in p])
print('int pi log det rho_+ = %.6f  (bound -0.538283),  int log rho_- = %.6f (bound -0.326413),  int pi log pi = %.8f'%((vp*np.log(det))@Wt/np.pi,np.log(m)@Wt/np.pi,(vp*np.log(vp))@Wt/np.pi))
