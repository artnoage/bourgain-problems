# Example 4.4: the lower constant e^{-alpha lambda} is sharp: functions peaking just outside the spiral (illustration)
import numpy as np
TP=2*np.pi
rho=lambda t,lam: -np.expm1(-lam*t/TP)
def ratio(al,lam,u,beta,t0=12.0):
    # w with argument t0 (branch), 1-|w| = e^{lam u} e^{-lam t0/2pi}, 0<u<1 (u -> 1: just outside the previous turn of Gamma)
    w=(1-np.exp(lam*u-lam*t0/TP))*np.exp(1j*t0); assert rho(t0-TP,lam)<abs(w)<rho(t0,lam)
    # hyperbolic grid around w (g decays like a power beta of the pseudohyperbolic distance), plus coarse global grid
    r=np.concatenate([np.linspace(0,.6,400),np.linspace(.6,.9995,400)])[:,None]; a=np.exp(1j*np.linspace(0,TP,721))[None,:]
    z=(r*a+w)/(1+np.conj(w)*r*a); s=abs(z); th=np.mod(np.angle(z),TP)
    T=-TP/lam*np.log1p(-s); t=th+TP*(np.floor((T-th)/TP)+1)
    logg=beta*np.log((1-abs(w)**2)/abs(1-np.conj(w)*z))-(al)*np.log(abs(1-np.conj(w)*z))
    A=np.max(logg+al*np.log1p(-s)); B=np.max(logg-al*lam*t/TP); return np.exp(B-A)
for al,lam in ((.7,3.),(1.,1.),(1.5,2.)):
    print(f"alpha={al}, lambda={lam}, e^(-alpha lambda)={np.exp(-al*lam):.4f}:",[ (u,beta,round(float(ratio(al,lam,u,beta)),4)) for u,beta in ((.5,50),(.8,400),(.9,3000),(.95,20000))])
