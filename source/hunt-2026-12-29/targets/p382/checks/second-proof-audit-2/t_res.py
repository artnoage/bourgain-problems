# zeros of det(1-L_s) (resonances) close to Re s = delta for |Im s|<=14, untwisted
import numpy as np
from t_spec_fn import setup,Lm
from ps import delta
n=18; nodes,P=setup(n)
def f(s): return np.linalg.det(np.eye(4*n)-Lm(s,n,nodes,P))
def newton(s):
    s0=s
    for _ in range(40):
        h=1e-6; v=f(s); d=(f(s+h)-f(s-h))/(2*h)
        ds=v/d; s=s-ds
        if not np.isfinite(abs(s)) or abs(s-s0)>0.8: return None
        if abs(ds)<1e-11: return s
    return None
Z=[]
for b in np.arange(0,14,0.35):
    for a in (0,-0.05,-0.12,-0.2):
        z=newton(delta+a+1j*b)
        if z is None or z.real<0.05 or z.real>delta+1e-6 or abs(z.imag)>15: continue
        if all(abs(z-y)>1e-6 for y in Z): Z.append(z)
Z.sort(key=lambda z:-z.real)
for z in Z[:25]: print(z.real-delta,z.imag,flush=True)
