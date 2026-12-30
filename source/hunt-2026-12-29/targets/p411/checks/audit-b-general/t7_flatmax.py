# potentials with a quartic maximum: acceleration on the spectrum
from qp import *
import ctypes,os
lib=ctypes.CDLL('./libclyap.so'); dp=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
lib.clyap.argtypes=[dp,dp,ctypes.c_long,dp,ctypes.c_long,dp]; lib.clyap.restype=None
def Ly(c,om,y,E,n=300000,x0=0.31):
    z=((x0+np.arange(n)*om)%1.0)+1j*y
    v=np.zeros(n,dtype=complex)
    for k,ck in c.items(): v+=ck*np.exp(2j*np.pi*k*z)+np.conj(ck)*np.exp(-2j*np.pi*k*z)
    L=np.empty(len(E)); lib.clyap(np.ascontiguousarray(v.real),np.ascontiguousarray(v.imag),n,np.ascontiguousarray(E,dtype=float),len(E),L); return L
if __name__=='__main__':
    for lam in (1.5,3.0,10.0):
        for tau,name in ((0.0,'cos'),(-0.10,'cos-.1cos2'),(-0.25,'cos-.25cos2 (quartic max)'),(-0.35,'cos-.35cos2 (double well)')):
            c={1:lam,2:lam*tau}; v=Pot(c); rng=np.random.default_rng(1)
            E=np.sort(np.concatenate([box_eigs(v,GOLD,rng.random(),0,399) for _ in range(3)]))
            ys=[0.0,0.004,0.008,0.016,0.032,0.064]
            Ls=[Ly(c,GOLD,y,E) for y in ys]
            sl=[(Ls[i+1]-Ls[i])/(2*np.pi*(ys[i+1]-ys[i])) for i in range(len(ys)-1)]
            acc=np.round(sl[0]); bad=np.abs(sl[0]-acc)>0.1
            print('lam',lam,name,'min L on sample %.3f'%Ls[0].min(),'| slope/2pi on [0,.004]: frac 1: %.3f  frac 2: %.3f  other/unresolved %.3f'%(np.mean((acc==1)&~bad),np.mean((acc==2)&~bad),np.mean(bad|((acc!=1)&(acc!=2)))),
                  '| energies with 2: [%s]'%(', '.join('%.2f'%z for z in (E[(acc==2)&~bad][[0,-1]] if ((acc==2)&~bad).any() else []))),'max E %.2f'%E[-1],'max v %.2f'%(2*lam*(1+tau) if tau>-0.25 else max(2*lam*(np.cos(t)+tau*np.cos(2*t)) for t in np.linspace(0,3,3000))),flush=True)
