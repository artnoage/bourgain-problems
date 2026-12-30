from flow_test import *
from run_linear import prof
from math import factorial
import json
TM=12.0; dt=1e-3; ev=10
# A on the basis B=[iQ,Q',LQ,iyQ,iy^2Q,rho]
AM=np.zeros((6,6)); AM[0,2]=2; AM[1,3]=-2; AM[2,4]=-4; AM[4,5]=-1      # columns = images
def expA(s): 
    M=np.eye(6); P=np.eye(6)
    for j in range(1,4): P=P@AM; M=M+s**j*P/factorial(j)
    return M
def Fnl(e): return np.abs(q+e)**4*(q+e)-q**5-3*q**4*e-2*q**4*np.conj(e)
loc=np.exp(-np.abs(x))
R={}
for amp in (0.1,0.2,0.4):
    h=prof(amp); f=G(h)
    vT=np.exp(1j*TM)*(q+G(np.exp(-1j*TM*(1+k**2))*h))
    out=nls(vT,TM,0.0,dt,out=True,every=ev)
    eta0=out[-1][1]-q; Psi=eta0-f
    # integral equation (4.1)
    ts=np.array([o[0] for o in out])[::-1]; et=[(np.exp(-1j*o[0])*o[1]-q) for o in out][::-1]
    m=len(ts); sw=np.ones(m); sw[1:-1:2]=4; sw[2:-1:2]=2; sw*=(ts[1]-ts[0])/3
    Ih=np.zeros((2,len(k)),complex); In=np.zeros(6)
    for i in range(m):
        g=1j*Fnl(et[i]); Ih+=sw[i]*np.exp(1j*ts[i]*(1+k**2))*F(g); In+=sw[i]*expA(-ts[i])@P0c(g)
    dh=F(eta0)-h; dn=P0c(eta0)
    print('amp',amp,'||f||=%.4f'%nrm(f),'||Psi||=%.3e'%nrm(Psi),'||Psi||/||f||^2=%.4f'%(nrm(Psi)/nrm(f)**2),
      '| (4.1): max|h(0)-h_inf + int|=%.2e of %.2e'%(np.max(np.abs(dh+Ih)),np.max(np.abs(dh))),' n(0)+int: %.2e of %.2e'%(np.max(np.abs(dn+In)),np.max(np.abs(dn))),flush=True)
    rec=[]
    for i in range(0,m,100):
        e=et[i]; rec.append((ts[i],nrm(loc*e),np.max(np.abs(e)),float(np.max(np.abs(P0c(e))))))
    print('  tau, ||e^{-|y|}eta||, max|eta|, |n|'); 
    for r in rec: print('  %5.1f %.3e %.3e %.3e'%r)
    # uncorrected datum
    ou=nls(q+f,0.0,TM,dt,out=True,every=2000)
    print('  uncorrected Q+f: ||e^{-|y|}eta(tau)||:',' '.join('%.0f:%.2e'%(o[0],nrm(loc*(np.exp(-1j*o[0])*o[1]-q))) for o in ou))
    co=nls(q+f+Psi,0.0,TM,dt,out=True,every=2000)
    print('  corrected Q+f+Psi forward   :',' '.join('%.0f:%.2e'%(o[0],nrm(loc*(np.exp(-1j*o[0])*o[1]-q))) for o in co),flush=True)
    # (5.6): z* against u(t)-S(t), t=-1/(1+tau)
    if amp==0.2:
        np.savez('nl_amp02.npz',eta0=eta0,f=f,h=h)
        ds=W['+'][4],W['-'][4]
        Hp=np.exp(1j*ds[0])*h[0]+np.exp(1j*ds[1])*h[1]; Hm=np.exp(1j*ds[0])*h[0]-np.exp(1j*ds[1])*h[1]
        for i in (m-1,(m-1)//2):
            tau=ts[i]; lam=1/(1+tau); X=lam*x   # grid in x
            uS=np.exp(1j)*lam**-0.5*np.exp(-1j*X**2/(4*lam))*np.exp(1j*tau)*et[i]
            z=np.zeros(n,complex)
            for sgn,H in ((1,Hp),(-1,Hm)):
                s_=np.abs(X)/2; val=np.interp(s_,np.r_[0,k],np.r_[0,H.real])+1j*np.interp(s_,np.r_[0,k],np.r_[0,H.imag])
                z=np.where(sgn*X>0,(4*np.pi)**-0.5*np.exp(1j-3j*np.pi/4)*np.exp(1j*X**2/4)*val,z)
            print('  (5.6): t=%.4f'%(-lam),' ||u-S-z*||_2=%.3e'%(nrm(uS-z)*lam**0.5),' ||z*||_2=%.3e'%(nrm(z)*lam**0.5))
