"""Test of (7.x) (definition of v_+), (8.6) and Prop. 9.1(a), phases included.
1. linear: e^{i tau}G[e^{-i tau(1+k^2)}h_inf] against e^{i tau d_y^2}v_+ with v_+ from h_inf by the formula of the paper.
2. nonlinear: v (data at tau_m from h_inf), v0 (same scheme, eps=0) and Z (solution of the same NLS with Z(tau_m)=e^{i tau_m d^2}v_+),
   all backwards; ||v-v0-Z||_{L^2}(tau) = ||u-S-z||_{L^2}(t), t=-1/(1+tau), should go to 0 fast."""
import numpy as np, sys, time
from waves import *
import scipy.fft as sf
eps=float(sys.argv[1]); taum=float(sys.argv[2]); dt=float(sys.argv[3]); order=int(sys.argv[4])
Lb=640.; M=2**15; dy=2*Lb/M; Y=(np.arange(M)-M//2)*dy; ks=2*np.pi*sf.fftfreq(M,dy)
Q=3**.25/np.sqrt(np.cosh(np.minimum(2*np.abs(Y),700)))
nk=420; K=7.0
k,wk=gl(0,K,nk,16)
kk=np.concatenate([[0.0],k]); S=series(kk)
yp=Y[M//2:]; ins=yp<=Y0
te,V=inner(S,yp[ins]); P=phases(kk,V[0])
f1o,_,f3o,_=eval_series(S,yp[(~ins)&(yp<9)])
F1=np.concatenate([V[:ins.sum(),0:2].transpose(1,0,2),f1o],axis=1); F3=np.concatenate([V[:ins.sum(),4:6].transpose(1,0,2).real,f3o],axis=1)
p={};q={};d={}
for s in '+-':
    D,dl,c=P[s]; th=np.imag(np.exp(1j*dl)*F1)+c.real*F3; p[s]=th[0][:,1:]; q[s]=th[1][:,1:]; d[s]=dl[1:]
nin=F1.shape[1]; yo=yp[nin:]
def fold(out):
    ev=out['+']; od=out['-']; full=np.empty(M,complex); full[M//2:]=ev+od
    full[1:M//2]=(ev-od)[1:][::-1]; full[0]=0
    return full
def G(h):
    out={}
    for s in '+-':
        a=(p[s]@(wk*h[s])+q[s]@(wk*np.conj(h[s])))/np.pi
        b=np.empty(yo.size,complex)
        for i0 in range(0,yo.size,2000):
            yy=yo[i0:i0+2000]; b[i0:i0+2000]=np.sin(np.outer(yy,k)+d[s])@(wk*h[s])/np.pi
        out[s]=np.concatenate([a,b])
    return fold(out)
n=order; c0=(n**n*np.exp(-n))**.5
base=(1.5*k)**n*np.exp(-(1.5*k)**2/2)/c0
hp=eps*(1+0.4j)*base*(1+0.3*k*k); hm=eps*(0.6-0.7j)*base
h={'+':hp,'-':hm}
# v_+ : hat v_+(k)=-i H^+(k), k>0;  hat v_+(-k)=-i H^-(k)
Hp=np.exp(1j*d['+'])*hp+np.exp(1j*d['-'])*hm; Hm=np.exp(1j*d['+'])*hp-np.exp(1j*d['-'])*hm
def freev(tau):
    """e^{i tau d^2}v_+ on the grid by quadrature: even and odd part"""
    a=-1j*Hp*np.exp(-1j*tau*k*k); b=-1j*Hm*np.exp(-1j*tau*k*k)
    ev=(a+b); od=(a-b); out={'+':np.empty(yp.size,complex),'-':np.empty(yp.size,complex)}
    for i0 in range(0,yp.size,2000):
        o=np.outer(yp[i0:i0+2000],k)
        out['+'][i0:i0+2000]=np.cos(o)@(wk*ev)/(2*np.pi); out['-'][i0:i0+2000]=1j*(np.sin(o)@(wk*od))/(2*np.pi)
    return fold(out)
nr=lambda g: np.sqrt(np.sum(np.abs(g)**2)*dy)
print('order',order,'eps',eps,'||v_+||',nr(freev(0.)),' predicted',np.sqrt(sum(np.sum(wk*np.abs(h[s])**2) for s in '+-')/np.pi))
for tau in (2.,4.,8.,16.,30.):
    g=np.exp(1j*tau)*G({s:h[s]*np.exp(-1j*tau*(1+k*k)) for s in '+-'})
    print('  linear, tau=%5.1f  ||e^{i tau}eta_lin - e^{i tau d^2}v_+|| / ||v_+|| = %.3e'%(tau,nr(g-freev(tau))/nr(g)))
if taum>0:
    em=np.exp(1j*taum)*G({s:h[s]*np.exp(-1j*taum*(1+k*k)) for s in '+-'})
    st=np.array([np.exp(1j*taum)*Q+em,np.exp(1j*taum)*Q+0j,freev(taum)])
    c1=1/(2-2**(1/3)); c2=1-2*c1; steps=int(round(taum/dt)); dt=taum/steps
    lin=lambda a: np.exp(-1j*ks**2*(-a*dt))
    e1,e2,e3=lin(c1/2),lin((c1+c2)/2),lin(c1)
    nl=lambda v,a: v*np.exp(1j*np.abs(v)**4*(-a*dt))
    want={int(round((taum-t)/dt)):t for t in (20.,15.,10.,8.,6.,5.,4.,3.,2.,1.,0.5,0.)}
    res=[]
    for m in range(1,steps+1):
        v=sf.ifft(sf.fft(st,axis=1)*e1,axis=1); v=nl(v,c1); v=sf.ifft(sf.fft(v,axis=1)*e2,axis=1); v=nl(v,c2)
        v=sf.ifft(sf.fft(v,axis=1)*e2,axis=1); v=nl(v,c1); st=sf.ifft(sf.fft(v,axis=1)*e1,axis=1)
        if m in want:
            t=want[m]; w=st[0]-st[1]-st[2]; loc=np.abs(Y)<3
            print('  nonlinear tau=%5.1f |t|=%.4f  ||u-S-z||=%.4e  ||eta||=%.4e  local ||eta||_{|y|<3}=%.4e  splitting error of S %.1e'%(t,1/(1+t),nr(w),nr(st[0]-st[1]),nr((st[0]-st[1])*loc),nr(st[1]-np.exp(1j*t)*Q)),flush=True)
