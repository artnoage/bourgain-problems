# Check of Step A in Section 6.3: trace of U_b over 2^b sites = tr(N M^R) = a cos(R theta + chi), a >= 2; and the limit of |B(U) cap B(U_b)|.
import numpy as np
rng=np.random.default_rng(3)
def A(E,v): return np.array([[E-v,-1.0],[1.0,0.0]])
def prod(E,vals):
    P=np.eye(2)
    for v in vals: P=A(E,v)@P
    return P
N=np.array([[1.0,-1.0],[0.0,1.0]])
a=4
U=np.zeros(2**a,int); U[[3,9]]=1     # period 16, U(s)=0 at s=0
E=np.linspace(-2.3,3.3,560001)
def mono(vals):   # vectorised monodromy
    p11=np.ones_like(E); p12=np.zeros_like(E); p21=np.zeros_like(E); p22=np.ones_like(E)
    for v in vals:
        q11=(E-v)*p11-p21; q12=(E-v)*p12-p22; p21=p11; p22=p12; p11=q11; p12=q12
    return p11,p12,p21,p22
m11,m12,m21,m22=mono([U[i%16] for i in range(1,17)])   # sites s+1,...,s+16
D=m11+m22; ell=np.abs(D)<2
th=np.arccos(np.clip(D/2,-1,1)); dE=E[1]-E[0]
# M^R = sin(R th)/sin th * M - sin((R-1) th)/sin th
def trNMR(R):
    s=np.sin(th); s[s==0]=1e-300
    c1=np.sin(R*th)/s; c0=np.sin((R-1)*th)/s
    x11=c1*m11-c0; x21=c1*m21; x22=c1*m22-c0
    return x11-x21+x22                  # tr(N X) = X11 - X21 + X22
# amplitude: tr(N M^R) = 2 cos(R th) + kappa sin(R th), kappa = (tr(NM) - cos th*2)/sin th
kap=(trNMR(1)-2*np.cos(th))/np.where(np.sin(th)==0,1e-300,np.sin(th))
amp=np.sqrt(4+kap**2)
lim=np.sum((2/np.pi)*np.arcsin(2/amp[ell]))*dE
print("|B(U)| = %.4f, limit integral = %.4f"%(ell.sum()*dE,lim))
for b in range(5,13):
    R=2**(b-a); t=trNMR(R)
    # direct check at some energies
    vals=[(U[i%16] or (i%(2**b)==0)) for i in range(1,2**b+1)]
    err=0
    for k in rng.integers(0,len(E),20):
        if ell[k]: err=max(err,abs(np.trace(prod(E[k],vals))-t[k]))
    err2=np.max(np.abs(t[ell]-(2*np.cos(R*th[ell])+kap[ell]*np.sin(R*th[ell]))))
    print("b=%2d: |B(U) cap B(U_b)| = %.4f   max error of trace formula %.1e, of amplitude formula %.1e"%(b,(ell&(np.abs(t)<2)).sum()*dE,err,err2))
