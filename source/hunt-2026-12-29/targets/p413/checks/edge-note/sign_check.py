# Numerical check (not a proof) of the sign convention for the rotation number.
# B_s(x) = [[1+s p(x), s],[p(x),1]] acts on (J,a)^T; angles counterclockwise, in full turns.
# Compared: (1) rotation number from the definition (continuous lift, homotopy to 1),
#           (2) k(s) = density of eigenvalues < |s| of K_x = |p|^{-1/2}(2-A)|p|^{-1/2}, sb>0.
# Lemma 27.11(i): rho = +k/2 for s<0 and rho = -k/2 for s>0.  Lemma 28.2(i): rho non-increasing in s.
import numpy as np
om=(np.sqrt(5)-1)/2*0.7+0.05
def p(x,b):
    w=np.cos(2*np.pi*(x+om))-np.cos(2*np.pi*x)
    return -(b*b-w*w)/(2*b)
def step(J,a,s,px):
    # product [[1,s],[0,1]]*[[1,0],[p,1]]; each factor is a shear, its lift moves an angle by less than half a turn
    a2=a+px*J; d1=np.arctan2(J*a2-a*J,J*J+a*a2)
    J2=J+s*a2; d2=np.arctan2(J*a2-a2*J2,J*J2+a2*a2)
    r=np.hypot(J2,a2); return J2/r,a2/r,(d1+d2)/(2*np.pi)
def rho(s,b,N=20000,x0=0.123):
    J,a,tot=1.0,0.3,0.0
    for n in range(N):
        J,a,d=step(J,a,s,p(x0+n*om,b)); tot+=d
    return tot/N
def k(s,b,L=3000,x0=0.123):
    x=x0+np.arange(L)*om; q=np.abs(p(x,b))**-0.5
    K=np.diag(2*q*q)-np.diag(q[1:]*q[:-1],1)-np.diag(q[1:]*q[:-1],-1)
    return (np.linalg.eigvalsh(K)<abs(s)).mean()
for b in (3.0,-3.0):
    print("b =",b)
    prev=None
    for s in (-3,-2,-1,-0.4,-0.1,0,0.1,0.4,1,2,3):
        r=rho(s,b); kk=k(s,b) if s*b>0 else 0.0
        pred=0.5*kk if s<0 else -0.5*kk
        print(f"  s={s:5.1f}  rho={r:8.4f}  prediction 27.11(i)={pred:8.4f}  non-increasing: {prev is None or r<=prev+1e-3}")
        prev=r
