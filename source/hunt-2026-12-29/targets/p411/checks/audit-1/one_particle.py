"""One-particle facts of Section 3 for the almost Mathieu operator, lambda>1.

Model used for N, L, w:  for a convergent p/q the theta-averaged quantities are
  w_q(z) = (1/q) log( (D(z)+sqrt(D(z)^2-4 lam^{2q}))/2 ),
D = theta-independent part of the discriminant (Chambers).  Then L_q = log lam
exactly on Sigma_q = {|D| <= 2 lam^q}, i.e. N_q is the equilibrium measure of
Sigma_q and cap(Sigma_q) = lam: the only structural property of L that the
proof of Proposition 4.1 uses.

Band edges of Sigma_q are the eigenvalues of the two q x q periodic matrices of
the *dual* (subcritical) problem scaled by lam, which is numerically stable:
  Sigma_q(lam) = lam * Sigma_q(1/lam), and for the dual the averaged edges are
  given by theta with cos(2 pi q theta) = +-1 (exponentially small error lam^{-q}).
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
import sys

def convergents(a):
    p0,p1=1,0; q0,q1=0,1
    # omega = [0;a1,a2,...]
    out=[]
    P=[0,1]; Q=[1,0]
    pm1,pm=1,0; qm1,qm=0,1
    for ak in a:
        pn=ak*pm+pm1; qn=ak*qm+qm1
        out.append((pn,qn)); pm1,pm=pm,pn; qm1,qm=qm,qn
    return out

def cf_value(a):
    x=0.0
    for ak in reversed(a): x=1.0/(ak+x)
    return x

def dual_bands(lam,p,q):
    """edges of the q bands of the 1/lam operator (union over theta), times lam"""
    mu=1.0/lam
    n=np.arange(q)
    def spec(theta,kap):
        H=np.zeros((q,q),dtype=complex)
        v=2*mu*np.cos(2*np.pi*(theta+n*((n*0+p)/q)))
        v=2*mu*np.cos(2*np.pi*(theta+((n*p)%q)/q))
        H[n,n]=v
        for i in range(q-1):
            H[i,i+1]+=1; H[i+1,i]+=1
        H[0,q-1]+=np.exp(-1j*kap); H[q-1,0]+=np.exp(1j*kap)
        return eigvalsh(H)
    # D_theta(E) = D(E) - 2 mu^q cos(2 pi q theta) (sign (-1)^? irrelevant); spectrum: |D_theta|<=2
    # union over theta: |D| <= 2+2mu^q ; averaged model uses D=+-2 : cos(2 pi q theta)=0 -> theta=1/(4q)
    th=1.0/(4*q)
    e0=spec(th,0.0); e1=spec(th,np.pi)
    ed=np.sort(np.concatenate([e0,e1]))
    return lam*ed.reshape(q,2)

if __name__=="__main__":
    lam=float(sys.argv[1]) if len(sys.argv)>1 else 1.5
    a=[1]*13
    conv=convergents(a); p,q=conv[-1]
    om=cf_value([1]*60)
    B=dual_bands(lam,p,q)
    print("lam",lam,"p/q",p,q,"width of Sigma_q:",np.sum(B[:,1]-B[:,0]),"(4|1-lam| =",4*abs(1-lam),")")
    # gaps: between band j and j+1, N=(j+1)/q = k p/q mod 1
    pinv=pow(p,-1,q)
    rows=[]
    for j in range(q-1):
        k=((j+1)*pinv)%q
        if k>q/2: k-=q
        rows.append((abs(k),k,B[j+1,0]-B[j,1],(j+1)/q))
    rows.sort()
    print("|k|  |G_k|   |G_k|*lam^{|k|/2}  log|G_k|/(-|k| log lam)")
    for r in rows[:40:2]:
        print(r[0],"%.3e"%r[2],"%.3f"%(r[2]*lam**(r[0]/2)),"%.3f"%(np.log(max(r[2],1e-300))/(-r[0]*np.log(lam))))
