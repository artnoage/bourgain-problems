# Remark 3.3: integrate w-system Lambda+Z4+P restricted to N={0,1,2,4,5,6} with action-angle reduced equations AND with the full ODE
import numpy as np
from scipy.integrate import solve_ivp
modes=np.array([0,1,2,4,5,6]); k=np.array([-1,1,1,-1,-1,1]); lam=1.0
assert k.sum()==0 and (k*modes).sum()==0 and (k*modes**2).sum()==0
def rhs(t,y,lam):
    w=y[:6]+1j*y[6:]; I=abs(w)**2; M=I.sum()
    # P=lam*Re(w0 w4 w5 conj(w1 w2 w6)); dP/dwbar
    w0,w1,w2,w4,w5,w6=w
    A=w0*w4*w5; B=w1*w2*w6            # P=lam*(A conj B + conj A B)/2
    g=np.array([np.conj(w4*w5)*B, A*np.conj(w2*w6), A*np.conj(w1*w6), np.conj(w0*w5)*B, np.conj(w0*w4)*B, A*np.conj(w1*w2)])*lam/2
    dw=-1j*((2*lam*M-lam*I)*w+g)      # Lambda removed (rotating frame; k in R so P is invariant)
    return np.concatenate([dw.real,dw.imag])
for eps in (0.05,0.02,0.01):
    th=np.zeros(6); th[1]=-np.pi/2    # k.theta=-pi/2
    w=eps*np.exp(-1j*th); T=1/(30*lam*eps**3)
    # lambda>0: time runs backwards
    sol=solve_ivp(rhs,[0,-T],np.concatenate([w.real,w.imag]),args=(lam,),rtol=1e-11,atol=1e-14,method='DOP853')
    w1=sol.y[1]+1j*sol.y[7]
    print("eps=%g  T=%.3g  | |w_1(T)|^2-|w_1(0)|^2 |/eps^3 = %.5f  (claimed >= 1/120=%.5f, <=1/20)"%(eps,T,abs(abs(w1[-1])**2-eps**2)/eps**3,1/120))
