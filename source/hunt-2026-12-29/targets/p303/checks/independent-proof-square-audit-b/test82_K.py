"""8.2 coin: K, and the data at the cusp, by direct numerical integration of M(s;C) (walkM: residue in k_1, Gauss in k_2; no expansion of the text used)
and a fit of the Puiseux series in vs=s^{1/6} (exponents: odd >= -1 and multiples of 6)."""
import pickle, mpmath as mp
from drv import head,run
import my82_exact as X
from test52_t0 import phi_k
mp.mp.dps=90
fr=lambda q: mp.mpf(q.numerator)/q.denominator
C=mp.matrix(4,4)
for r in range(4):
    for c in range(4): C[r,c]=mp.mpc(fr(X.C[r][c].r),fr(X.C[r][c].i))
D=pickle.load(open("my82.pkl","rb"))
Kt=mp.matrix(4,4)
for r in range(4):
    for c in range(4): Kt[r,c]=mp.mpc(*D["K"][r][c])
v={n:mp.matrix([mp.mpc(*z) for z in D["vec"][n]]) for n in D["vec"]}
if __name__=="__main__":
    exps=sorted(set(range(-1,60,2))|set(range(0,60,6)))[:38]; n=len(exps)
    rhos=[mp.mpf('0.23')+mp.mpf('0.15')*mp.cos(mp.pi*(2*j+1)/(2*n)) for j in range(n)]
    z=[r*mp.expj(mp.pi/12) for r in rhos]
    L=head(C,300,80)
    for w in z: s=w**6; L.append("M %s %s"%(mp.nstr(s.real,85),mp.nstr(s.imag,85)))
    M=run(L)
    V=mp.matrix(n,n)
    for i in range(n):
        for j,e in enumerate(exps): V[i,j]=z[i]**e
    Vi=mp.inverse(V); co={}
    for j,e in enumerate(exps[:12]):
        m=mp.matrix(4,4)
        for i in range(n): m+=Vi[j,i]*M[i]
        co[e]=m
    print("|K_fit| =",mp.nstr(mp.norm(co[0]),15)," |K_fit - K by (8.2)| =",mp.nstr(mp.norm(co[0]-Kt),5))
    u0,u1,u2,w1=v["u0"],v["u1"],v["u2"],v["w1"]
    A00=u0*u0.H; A10=u0*u1.H+u1*u0.H
    print("exponent -1: |fit-(5.2)| =",mp.nstr(mp.norm(co[-1]-mp.pi*A00*phi_k(0,0,0)),5)," exponent 1:",mp.nstr(mp.norm(co[1]-mp.pi*A10*phi_k(1,0,0)),5))
    # exponents 3 and 5 modulo terms with u_0 on one side: compress to F=u0-perp
    P=mp.eye(4)-u0*u0.H/(mp.norm(u0)**2)
    print("exponent 3 (compressed to F):",mp.nstr(mp.norm(P*(co[3]-mp.pi*(u1*u1.H)*phi_k(2,0,0))*P),5)," [phi_20(0)=",mp.nstr(phi_k(2,0,0),3),"]")
    print("exponent 5 (compressed to F): |fit|=",mp.nstr(mp.norm(P*co[5]*P),8)," |fit-(5.2)|=",mp.nstr(mp.norm(P*(co[5]-mp.pi*((u1*u2.H+u2*u1.H)*phi_k(3,0,0)+w1*w1.H*phi_k(0,1,0)))*P),5))
    # a second test of M itself: trapezoidal sum in two dimensions at one s
    s=mp.mpc('0.3','0.7'); a=run(head(C,120,60)+["M 0.3 0.7"])[0]
    import numpy as np
    Cn=np.array([[complex(C[r,c]) for c in range(4)] for r in range(4)]); nn=600; S=np.zeros((4,4),complex); zz=np.exp(1j*complex(s))
    k=2*np.pi*np.arange(nn)/nn
    for k1 in k:
        d=np.array([np.full(nn,np.exp(1j*k1)),np.full(nn,np.exp(-1j*k1)),np.exp(1j*k),np.exp(-1j*k)]).T
        A=np.eye(4)[None,:,:]-zz*d[:,:,None]*Cn[None,:,:]; S+=np.linalg.inv(A).sum(axis=0)
    S/=nn*nn; print("walkM against the 2D trapezoidal sum at s=0.3+0.7i:",max(abs(S[r,c]-complex(a[r,c])) for r in range(4) for c in range(4)))
