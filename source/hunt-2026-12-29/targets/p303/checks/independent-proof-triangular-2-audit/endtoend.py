"""End-to-end test of Section 3 for generic coins: M_+ on the real circle from deformed tori (Lemmas 3.1, 3.2), the form (3.1) with the same
A(tau),B(tau) for tau>0 and tau<0 and l(tau)=log|tau|-(i pi/2)sgn tau, then 1+R = (1/2pi) int K dtheta (1.3), against R from the walk."""
import numpy as np, sys
from multiprocessing import Pool
from crit import haar, coords, Phi, data, crit
from logcoef import adj3
from complexC import CC
from Rnum import Rnum
def Mplus(args):
    C,phi,thf,bs,sh,th,N,s0=args       # field taken at the real angle thf; optional rigid translation sh
    co=CC(C,np.zeros((3,3)),phi); g=2*np.pi*(np.arange(N)/N-.5); bet=bs+np.stack(np.meshgrid(g,g,indexing='ij'),-1)
    p,gr,_,c=co.f(thf,bet.astype(complex)); XX=c.real[...,None]*gr.real
    D=sh+1j*s0*XX; P=bet+D; kk=np.fft.fftfreq(N,1/N)
    D1=np.fft.ifft(1j*kk[:,None,None]*np.fft.fft(D,axis=0),axis=0); D2=np.fft.ifft(1j*kk[None,:,None]*np.fft.fft(D,axis=1),axis=1)
    jac=(1+D1[...,0])*(1+D2[...,1])-D1[...,1]*D2[...,0]
    E=np.exp(1j*co.e(P)); X=np.eye(3)-np.exp(1j*th)*E[...,:,None]*co.C; A=adj3(X); pp=(X[...,0,:]*A[...,:,0]).sum(-1)
    return (A*(jac/pp)[...,None,None]).mean((0,1))
ell=lambda t: np.log(abs(t))-.5j*np.pi*np.sign(t)
def basis(t,K): return np.array([t**k for k in range(K+1)]+[t**k*ell(t) for k in range(K+1)])
def run(seed,want,N=900,s0=.15,gmin=.16,emin=.1,vmin=.25,t0=.05):
    rng=np.random.default_rng(seed)
    while True:
        C=haar(rng); x,y=coords(C)
        if (Phi(x,y)>1)!=want: continue
        Z=crit(C); Z=Z[~np.isnan(Z[:,0])]; rho,gam,phi,delta=data(C)
        ths=np.sort(np.unique(np.round(np.mod((-2*Z[:,7]-phi)/3,2*np.pi/3),9))); gaps=np.diff(np.append(ths,ths[0]+2*np.pi/3))
        if len(Z)!=(8 if want else 12): continue          # coarse grid missed a close pair (coin next to a wall)
        if gaps.min()>gmin and abs(Z[:,6]).min()>emin and abs(Z[:,4]-Z[:,0]).min()>vmin: break
    print("coin seed %d Phi=%.3f, %d critical angles mod 2pi/3, gaps"%(seed,Phi(x,y),len(ths)),np.round(gaps,3))
    co=CC(C,np.zeros((3,3)),phi); Kd=4
    fit=t0*np.array([.24,.32,.42,.54,.68,.84,1.]); chk=t0*np.array([.27,.48,.76]); jobs=[]; tag=[]
    for i,th in enumerate(ths):
        z=min(Z,key=lambda z:abs((np.mod((-2*z[7]-phi)/3,2*np.pi/3)-th+1)%(2*np.pi/3)-1)); th0=(-2*z[7]-phi)/3
        bs=(np.angle(z[0]+1j*z[1:4])-gam+(th0+phi)/2)[1:]
        for t in np.concatenate([fit,-fit,chk,-chk]):
            sh=co.bc(th0+t,bs)-bs; jobs.append((C,phi,th0,bs,sh,th0+t,N,s0)); tag.append((i,t))
    nodes,w=np.polynomial.legendre.leggauss(16); jj=[]
    for i,th in enumerate(ths):
        a,b=th+t0,th+gaps[i]-t0
        for u,wu in zip(nodes,w): q=(a+b)/2+(b-a)/2*u; jobs.append((C,phi,q,np.zeros(2),np.zeros(2),q,N,s0)); tag.append(("J",wu*(b-a)/2))
    with Pool(8) as p: Ms=p.map(Mplus,jobs,chunksize=2)
    tot=np.zeros((3,3),complex)
    for i in range(len(ths)):
        d={t:M for (k,t),M in zip(tag,Ms) if k==i}
        tt=np.concatenate([fit,-fit]); X=np.array([basis(t,Kd) for t in tt]); Y=np.array([d[t].ravel() for t in tt])
        sol,res,rk,sv=np.linalg.lstsq(X,Y,rcond=None); r1=abs(X@sol-Y).max()
        r2=max(abs(basis(t,Kd)@sol-d[t].ravel()).max() for t in np.concatenate([chk,-chk])); B0=sol[Kd+1].reshape(3,3); s=np.linalg.svd(B0)[1]
        # explicit B(0,C0)
        z=min(Z,key=lambda z:abs((np.mod((-2*z[7]-phi)/3,2*np.pi/3)-ths[i]+1)%(2*np.pi/3)-1)); th0=(-2*z[7]-phi)/3
        be=np.angle(z[0]+1j*z[1:4])-gam+(th0+phi)/2; V=np.exp(1j*th0)*np.diag(np.exp(1j*be))@C; vst=1.5*(z[4]-z[0])
        fac=-np.sign(z[1]+z[2]) if z[6]>0 else -1j*np.sign(vst); Bp=-fac/(2*np.pi*np.sqrt(abs(z[6])))*adj3((np.eye(3)-V)[None])[0]/(-2j*np.exp(1j*(3*th0+phi)/2))
        # int_{-t0}^{t0} K dtau with the fitted form, tau=+-exp(-v)
        v,wv=np.polynomial.legendre.leggauss(60); I=np.zeros((3,3),complex); lo,hi=-np.log(t0),-np.log(t0)+36; vv=(lo+hi)/2+(hi-lo)/2*v
        for q,wq in zip(vv,wv*(hi-lo)/2):
            for sg in (1,-1):
                t=sg*np.exp(-q); Mi=np.linalg.inv((basis(t,Kd)@sol).reshape(3,3)); I+=wq*abs(t)*(Mi.conj().T@Mi)
        tot+=I
        print("  %s: residual of (3.1) at fit points %.1e, at other points %.1e; B0 fitted: sv2/sv1=%.1e, |B0-explicit|=%.1e (|B0|=%.3f)"%("extremum" if z[6]>0 else "saddle  ",r1,r2,s[1]/s[0],np.linalg.norm(B0-Bp),s[0]))
    for (k,wu),M in zip(tag,Ms):
        if k=="J": Mi=np.linalg.inv(M); tot+=wu*(Mi.conj().T@Mi)
    R=3*tot/(2*np.pi)-np.eye(3); Rw,tr,off=Rnum(C,420,True)
    print("  R from (1.3) and M_+  : eigenvalues",np.linalg.eigvalsh((R+R.conj().T)/2)); print("  R from the walk n<=420: eigenvalues",np.linalg.eigvalsh(Rw)," |difference|=%.1e, |n<=420 minus n<=210|=%.1e"%(np.linalg.norm(R-Rw),np.linalg.norm(tr[1]-tr[0])))
if __name__=="__main__":
    run(5,True); run(8,True,t0=.045); run(6,False,N=1300,s0=.15,gmin=.1,emin=.05,vmin=.12,t0=.04); run(7,False,N=1300,s0=.15,gmin=.1,emin=.05,vmin=.12,t0=.04)
