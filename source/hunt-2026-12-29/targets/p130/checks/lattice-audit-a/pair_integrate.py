# integrate one pair of Proposition 1 inside and outside of the event E_i
import numpy as np
from scipy.integrate import solve_ivp
def rhs(r):
    def f(t,z):
        a=z[0]+1j*z[1]; b=z[2]+1j*z[3]
        N=abs(a)**2+abs(b)**2; G=2*(a*np.conj(b)).real
        da=-1j*(abs(a)**2*a+2.0**(-r)*(N**r*b+r*N**(r-1)*G*a))
        db=-1j*(abs(b)**2*b+2.0**(-r)*(N**r*a+r*N**(r-1)*G*b))
        return [da.real,da.imag,db.real,db.imag]
    return f
def run(r,A,w,wp,M,u,up,phi,T,n=200001):
    t1=A*w**(-M); t2=A*wp**(-M)
    a0=np.sqrt(t1*u)*np.exp(1j*phi); b0=np.sqrt(t2*up)+0j
    sol=solve_ivp(rhs(r),[0,T],[a0.real,a0.imag,b0.real,b0.imag],method='DOP853',rtol=1e-12,atol=1e-15,t_eval=np.linspace(0,T,n))
    a=sol.y[0]+1j*sol.y[1]; b=sol.y[2]+1j*sol.y[3]
    N=abs(a)**2+abs(b)**2; S=(abs(a)**2-abs(b)**2)/N; X=2*(a*np.conj(b)).real/N
    delta=2.0**(-r)*N**(r-1)
    Q=S**2+4*delta*X
    ph=np.unwrap(np.angle(a*np.conj(b)))
    return dict(Q0=Q[0],dQ=np.ptp(Q)/abs(Q[0]),maxReab=X.max(),wind=(ph[-1]-ph[0])/(2*np.pi),phmin=ph.min(),phmax=ph.max(),relmax=np.max(np.abs(abs(a)**2/abs(a[0])**2-1)))
rng=np.random.default_rng(1)
for r in [1,2,3]:
    A=0.5; M=1.0; w=10.; wp=11.
    ti=A*w**(-M); tip=A*wp**(-M); rho=ti/tip
    di=2.0**(-r)*(ti/2)**(r-1)
    print('r=',r,'t_i=',ti,'rho=',round(rho,4),'delta_i=',di)
    # inside: extreme corners of E_i
    N=ti*0.7+tip*0.7
    Tper=2*np.pi/(N*np.sqrt(4*2.0**(-r)*N**(r-1)))
    T=60*Tper
    for (u,sg,phi) in [(0.6,1,2*np.pi/3),(0.8,-1,2*np.pi/3),(0.6,-1,4*np.pi/3),(0.7,0,np.pi)]:
        up=rho*u+sg*np.sqrt(di)/40
        R=run(r,A,w,wp,M,u,up,phi,T)
        print('  inside  u=%.2f sg=%+d phi=%.3f'%(u,sg,phi),{k:float('%.4g'%v) for k,v in R.items()})
    # outside: large difference
    for (u,up,phi) in [(0.6,0.9,np.pi),(0.8,0.5,np.pi),(0.7,rho*0.7,0.0)]:
        R=run(r,A,w,wp,M,u,up,phi,T)
        print('  outside u=%.2f up=%.3f phi=%.3f'%(u,up,phi),{k:float('%.4g'%v) for k,v in R.items()})
