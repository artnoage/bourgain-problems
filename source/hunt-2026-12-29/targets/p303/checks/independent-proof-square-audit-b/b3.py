"""B_2, B_3 from (5.7),(5.8) for the test coin."""
import mpmath as mp, pickle
from test52_t0 import phi_k
import localdata as ld
mp.mp.dps=60
def data():
    Kd=pickle.load(open("K_fit.pkl","rb")); K=mp.matrix(4,4)
    for q in range(16): K[q//4,q%4]=mp.mpc(*Kd[q])
    L=ld.L; return K,L["u0"],L["u1"],L["u2"],L["w1"]
def Ncoef(K,u0,u1,u2,w1,n1=64,n2=16,r1=mp.mpf('0.02'),r2=mp.mpf('0.02'),wmax=8,kmax=4,full=False,extra=None):
    A00=u0*u0.H; A10=u0*u1.H+u1*u0.H; A20=u0*u2.H+u2*u0.H+u1*u1.H; A30=u1*u2.H+u2*u1.H; A01=w1*w1.H
    ph={ml:[phi_k(ml[0],ml[1],k) for k in range(12)] for ml in ((0,0),(1,0),(2,0),(3,0),(0,1))}
    acc=[[mp.matrix(4,4) for k in range(kmax+1)] for w in range(wmax+1)]
    for b in range(n2):
        th=r2*mp.expjpi(mp.mpf(2*b)/n2); f={ml:mp.fsum(c*th**k for k,c in enumerate(v)) for ml,v in ph.items()}
        for a in range(n1):
            z=r1*mp.expjpi(mp.mpf(2*a)/n1)
            M=K+mp.pi*(A00*f[(0,0)]/z+A10*f[(1,0)]*z+A20*f[(2,0)]*z**3+(A30*f[(3,0)]+A01*f[(0,1)])*z**5)
            if extra: M=M+extra(z,th)
            N=mp.inverse(M)
            for w in range(wmax+1):
                for k in range(kmax+1):
                    acc[w][k]+=N*(mp.expjpi(-mp.mpf(2*a*w)/n1-mp.mpf(2*b*k)/n2)/(n1*n2)/r1**w/r2**k)
    return acc
def Bk(N,kap):
    R=mp.matrix(4,4)
    for k in range(kap+1):
        kp=kap-k
        for w in range(0,4*kap-6+1):
            wp=4*kap-6-w
            fac=1-mp.expjpi(mp.mpf(wp-4*kp)/3)
            if abs(fac)<mp.mpf(10)**-40: continue
            R+=fac*(N[w][k].H*N[wp][kp])
    return R
def disc4(B):
    ev=mp.eigh((B+B.H)/2,eigvals_only=True); d=mp.mpf(1)
    for i in range(4):
        for j in range(i): d*=(ev[i]-ev[j])**2
    return ev,d
if __name__=="__main__":
    K,u0,u1,u2,w1=data(); N=Ncoef(K,u0,u1,u2,w1)
    print("N_{0,k}, k>=1:",[mp.nstr(mp.norm(N[0][k]),4) for k in (1,2,3)])
    B2=Bk(N,2); B3=Bk(N,3)
    print("|B_2| =",mp.nstr(mp.norm(B2),5)," |B_3| =",mp.nstr(mp.norm(B3),12)," |B_3-B_3^*| =",mp.nstr(mp.norm(B3-B3.H),4))
    ev,d=disc4(B3); print("eigenvalues of B_3:",[mp.nstr(x,15) for x in ev]," disc B_3 =",mp.nstr(d,12))
    for r in range(4): print([mp.nstr(B3[r,c],14) for c in range(4)])
    pickle.dump([[mp.nstr(B3[r,c].real,40),mp.nstr(B3[r,c].imag,40)] for r in range(4) for c in range(4)],open("B3_text.pkl","wb"))
