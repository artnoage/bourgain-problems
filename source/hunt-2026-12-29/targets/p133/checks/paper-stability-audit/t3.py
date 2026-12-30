"""Nonlinear test. Prescribe h_inf (vanishing to order 9 at k=0), put eta(tau_m)=G[e^{-i tau_m(1+k^2)}h_inf],
integrate i v_tau+v_yy+|v|^4 v=0 backwards from tau_m to 0, v=e^{i tau}(Q+eta).
Checks: Psi=eta(0)-G[h_inf] is O(eps^2); mass and energy of v(0) against the exact values predicted by z*."""
import numpy as np, sys, time
from waves import *
import scipy.fft as sf
eps=float(sys.argv[1]); taum=float(sys.argv[2]); dt=float(sys.argv[3])
Lb=640.; M=2**15; dy=2*Lb/M; Y=(np.arange(M)-M//2)*dy; ks=2*np.pi*sf.fftfreq(M,dy)
Q=3**.25/np.sqrt(np.cosh(np.minimum(2*np.abs(Y),700)))
# k-quadrature: resolve oscillation up to y~600
nk=420; K=7.0
k,wk=gl(0,K,nk,16)
kk=np.concatenate([[0.0],k]); S=series(kk); 
yp=Y[M//2:]           # y>=0
ins=yp<=Y0
te,V=inner(S,yp[ins]); P=phases(kk,V[0])
f1o,_,f3o,_=eval_series(S,yp[(~ins)&(yp<9)])
F1=np.concatenate([V[:ins.sum(),0:2].transpose(1,0,2),f1o],axis=1); F3=np.concatenate([V[:ins.sum(),4:6].transpose(1,0,2).real,f3o],axis=1)
p={};q={};d={}
for s in '+-':
    D,dl,c=P[s]; th=np.imag(np.exp(1j*dl)*F1)+c.real*F3; p[s]=th[0][:,1:]; q[s]=th[1][:,1:]; d[s]=dl[1:]
nin=F1.shape[1]; yo=yp[nin:]
def G(h):
    out={}
    for s in '+-':
        a=(p[s]@(wk*h[s])+q[s]@(wk*np.conj(h[s])))/np.pi
        # outside: only sin(ky+delta)
        b=np.empty(yo.size,complex)
        for i0 in range(0,yo.size,2000):
            yy=yo[i0:i0+2000]; b[i0:i0+2000]=np.sin(np.outer(yy,k)+d[s])@(wk*h[s])/np.pi
        out[s]=np.concatenate([a,b])
    ev=out['+']; od=out['-']; full=np.empty(M,complex); full[M//2:]=ev+od
    full[1:M//2]=(ev-od)[1:][::-1]; full[0]=0
    return full
c0=(3**9*np.exp(-4.5))
hp=eps*(1+0.4j)*(1.5*k)**9*np.exp(-(1.5*k)**2/2)/c0*(1+0.3*k); hm=eps*(0.6-0.7j)*(1.5*k)**9*np.exp(-(1.5*k)**2/2)/c0
h={'+':hp,'-':hm}
f=G(h); ph=np.exp(-1j*taum*(1+k*k)); em=G({s:h[s]*ph for s in '+-'})
massz=sum(np.sum(wk*np.abs(h[s])**2) for s in '+-')/np.pi; enz=.5*sum(np.sum(wk*k*k*np.abs(h[s])**2) for s in '+-')/np.pi
nr=lambda g: np.sqrt(np.sum(np.abs(g)**2)*dy)
print('eps',eps,'||f||',nr(f),' ||eta(taum)||^2',nr(em)**2,' (1/2pi)||h||^2',massz)
v=np.exp(1j*taum)*(Q+em)
# 4th order Yoshida, backward
c1=1/(2-2**(1/3)); c2=1-2*c1; steps=int(round(taum/dt)); dt=taum/steps
lin=lambda a: np.exp(-1j*ks**2*(-a*dt))
ea=[lin(c1/2),lin((c1+c2)/2),lin((c1+c2)/2),lin(c1)]
nl=lambda v,a: v*np.exp(1j*np.abs(v)**4*(-a*dt))
t0=time.time()
vh=sf.fft(v)*lin(c1/2)
for n in range(steps):
    v=sf.ifft(vh); v=nl(v,c1); vh=sf.fft(v)*ea[1]; v=sf.ifft(vh); v=nl(v,c2); vh=sf.fft(v)*ea[2]; v=sf.ifft(vh); v=nl(v,c1)
    vh=sf.fft(v)*(ea[3] if n<steps-1 else lin(c1/2))
v=sf.ifft(vh)
eta0=v-Q; psi=eta0-f
vx=sf.ifft(1j*ks*sf.fft(v)); E=.5*nr(vx)**2-np.sum(np.abs(v)**6)*dy/6
print('time',time.time()-t0,' ||Psi||',nr(psi),' ||Psi||/eps^2',nr(psi)/eps**2,' sup',np.abs(psi).max())
print(' mass(v0)-mass(Q)=',nr(v)**2-nr(Q)**2,' predicted ||z*||^2=',massz,'  linear part alone ||f||^2=',nr(f)**2)
print(' energy(v0)=',E,' predicted 1/2||d v_+||^2=',enz)
np.savez('t3_%g_%g_%g.npz'%(eps,taum,dt),Y=Y,eta0=eta0,f=f)
