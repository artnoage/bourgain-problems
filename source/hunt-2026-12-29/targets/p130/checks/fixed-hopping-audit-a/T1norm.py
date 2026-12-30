# norm of T_1 and T_1^2 on L^2(R), T_1 g(z)= int rho(lam-z-1/zeta)|zeta|^-1 g(zeta) dzeta = (rho * (J g))(lam - z).
# discretisation: variable z=tan-like grid; use s=log|z|, two signs; kernel in the coordinates F(s,sign)=|z|^{1/2} g(z): (J F)(s)=F(-s),
# C F: f(z)=|z|^{-1/2}F; (C f)(z)=int rho(lam-z-u) f(u) du. We discretise by cell averages (piecewise constant functions on cells in z), exact overlaps.
import numpy as np
from scipy.sparse.linalg import svds, LinearOperator
def cells(L,m):
    # symmetric in s -> -s ; cells [e^{s_i},e^{s_{i+1}}], s in [-L,L], both signs
    s=np.linspace(-L,L,2*m+1); e=np.exp(s)
    a=np.concatenate([-e[::-1][:-1], e[:-1]]); b=np.concatenate([-e[::-1][1:], e[1:]])
    return a,b
def overlap_kernel(a,b,W,lam):
    # M_{ij} = <e_i, C e_j> with e_j=1_{[a_j,b_j]}/sqrt(|cell|): 1/W * int_{cell i} dz | cell j  intersect [lam-z-W, lam-z] |
    # G(t)= int_0^t ... use second antiderivative of indicator: area{(z,u): z in I, u in J, 0<=lam-z-u<=W}
    # area = Phi over corners, Phi(q)= max(q,0)^2/2 ; region {z+u<=lam} minus {z+u<=lam-W}
    def ar(c):
        P=lambda q: np.maximum(q,0)**2/2
        A=a[:,None];B=b[:,None];AA=a[None,:];BB=b[None,:]
        return P(c-A-AA)-P(c-B-AA)-P(c-A-BB)+P(c-B-BB)
    len_=b-a
    M=(ar(lam)-ar(lam-W))/W
    return M/np.sqrt(len_[:,None]*len_[None,:])
def run(W,lam,L=9,m=500):
    a,b=cells(L,m); n=len(a); h=n//2
    M=overlap_kernel(a,b,W,lam)
    # J maps cell with s in [s_i,s_{i+1}] to the reflected one, same sign
    perm=np.concatenate([np.arange(h)[::-1], h+np.arange(h)[::-1]])
    T=M[:,perm]
    s1=np.linalg.norm(T,2); s2=np.linalg.norm(T@T,2)
    return s1,s2
if __name__=="__main__":
  for W in [0.25,0.5,1,2,4,8,20]:
      k=np.linspace(0.125,400,4000001); sup=np.abs(np.sinc(k*W/2/np.pi)).max(); d1=1-sup; d=d1/100
      best=(0,0,0)
      for lam in np.linspace(-2,W+2,9):
          s1,s2=run(W,lam,L=8,m=300)
          if s2>best[1]: best=(s1,s2,lam)
      print('W=%5.2f  delta1=%.3e  claimed ||T1^2|| <= %.8f ; discretised: max over lambda ||T1||=%.5f ||T1^2||=%.5f (lambda=%.2f)'%(W,d1,np.sqrt(1-d),*best))
