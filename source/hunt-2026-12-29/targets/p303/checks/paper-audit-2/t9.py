# full check of (7.40), (7.41) with real coins: prediction of mu2/mu1 and mu3/(mu1 lam^2) from the constants S_ij,
# Lemma 6.4 (psi, chi) and the regular part h at the A3^- coin.
from ycal import *
import numpy as np, sys, mpmath as mp
from multiprocessing import Pool
S12,S13,S22,S23,S33=-0.000311229105360,0.001170330789508,0.007138725438391,0.021865173771303,0.036376942321429
def eigs(Y):
    """eigenvalues of a hermitian acb matrix in high precision (mpmath)"""
    mp.mp.dps=60
    A=mp.matrix(4,4)
    f=lambda x: mp.mpc(mp.mpf(x.real.mid().str(70,radius=False)),mp.mpf(x.imag.mid().str(70,radius=False)))
    for i in range(4):
        for j in range(4): A[i,j]=(f(Y[i,j])+mp.conj(f(Y[j,i])))/2
    E=mp.eigh(A,eigvals_only=True)
    return sorted([e for e in E],key=lambda x:-abs(x))
def job(arg):
    pars,ee,prec,nh,seed,n=arg
    setprec(prec)
    a,v1,v2,tau,T00=[arb(x) for x in pars]
    e=arb(ee)
    T=normal_T(-1,v1,v2,tau,T00,(arb(0),arb(0)),(-e*v2,e*v1))
    C0=coin(a,T)
    cf0=quartic(C0,acb(1)); r4=-cf0[3]/cf0[4]-3; lam=abs(complex(r4-1))
    cf1=quartic(C0,(I*arb('1e-60')).exp())
    dc=sum((complex((cf1[i]-cf0[i])*arb('1e60')) for i in range(5)))
    R=lam/14; rho='%.3e'%(R**3*abs(complex(cf0[4]))*lam/abs(dc))
    rng=np.random.default_rng(seed)
    G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
    H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
    t=arb(rho)*arb('1e-4')
    try: Y,F,c,sh=Ycal(expiH(C0,H,t),rho,n=n,ret=True,eta=0.3,nh=nh,nq=150)
    except Exception as ex: return arg,repr(ex)
    ab=eigs(Y*(1/t**3))
    h=tonp(F.h(acb(0)))
    aa,V1,V2,TA,T0=[float(x) for x in pars]; b=np.sqrt(1-aa*aa); r=1/np.sqrt(2)
    phi=np.array([aa,aa,b,b])*r; f1b=np.array([r,-r,0,0]); f2b=np.array([0,0,r,-r]); f0b=np.array([b,b,-aa,-aa])*r
    B=np.array([f1b,f2b,f0b]).T
    N0=B@np.linalg.inv(B.T@h@B)@B.T
    row=phi@(np.eye(4)-h@N0)
    iota=np.array([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]],float)
    F0=(row+row@iota)/2; F1=(row-row@iota)/2/np.pi
    T2=np.array([[-V1*V1,-V1*V2+1j*TA],[-V1*V2-1j*TA,-V2*V2]])
    psr=aa*b*(T2-1j*np.eye(2))@np.array([-V2,V1]); psi_r=psr[0]*f1b+psr[1]*f2b
    chi_r=-1j*TA*V1*V2*aa*b*(T0-1j)*f0b
    g1=psi_r.conj()@N0                                     # f1 = (kappa0/c1) g1
    k=np.vdot(g1,F1)/np.vdot(g1,g1); defect=np.linalg.norm(F1-k*g1)/np.linalg.norm(F1)
    c1=(2*aa*aa*b*b*TA*TA*T0*V1*V1*V2*V2)**0.25
    F2=k/c1*(chi_r.conj()@N0)
    lamp=c1/(2*b*abs(V2))/4                                # lambda_paper / lam
    # sign of Y: branch with positive Y; psi -> -psi if v changes; only relative sign conventions for f1 matter: take both
    out=[]
    for sg in (1,-1):
        g=np.array([[0,S12,S13],[S12,S22,S23],[S13,S23,S33]])
        rows=np.array([F0,sg*F1,F2])
        L=np.diag([1,1,0.0]);
        M2=rows[:2].conj().T@g[:2,:2]@rows[:2]; ev2=sorted(np.linalg.eigvalsh((M2+M2.conj().T)/2),key=lambda x:-abs(x))
        Gr3=np.linalg.det(rows@rows.conj().T).real; Gr2=np.linalg.det(rows[:2]@rows[:2].conj().T).real
        mu3=np.linalg.det(g)/np.linalg.det(g[:2,:2])*Gr3/Gr2
        out.append((ev2[1]/ev2[0],mu3/ev2[0]*lamp**2))
    return arg,'posdef %.4f lam %.3g\n  mu2/mu1        computed %s  predicted %.9f\n  mu3/mu1/lam^2  computed %s  predicted %.9f\n  mu4/mu1 = %s = %s lam^4   check f1 ~ kappa0 psi^* N0: defect %.1e'%(F.posdef,lam,mp.nstr(ab[1]/ab[0],12),out[0][0],mp.nstr(ab[2]/ab[0]/lam**2,12),out[0][1],mp.nstr(ab[3]/ab[0],5),mp.nstr(ab[3]/ab[0]/lam**4,5),defect)
if __name__=='__main__':
    p1=('0.6','0.8','0.6','0.7','0.5'); p2=('0.45','0.5','-0.9','-1.1','0.3'); p3=('0.8','1.2','0.7','0.4','1.5')
    L=[(p1,'1e-6',800,2000,5,192),(p1,'1e-8',900,2400,7,192),(p2,'1e-6',800,2000,5,192),(p2,'1e-8',900,2400,7,192),(p3,'1e-6',800,2000,5,192),(p3,'1e-8',900,2400,7,192)]
    with Pool(8) as p:
        for r in p.imap(job,L): print(r[0],r[1]); sys.stdout.flush()
