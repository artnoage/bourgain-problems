"""controls: (1) eps0=0 (no coupling): p_U is an exact integral; the chain BVP with turning gates must have no solution;
(2) independent check of the 6-crossing orbit with a high order integrator (multiple shooting defects)."""
import numpy as np
from scipy.integrate import solve_ivp
from toy import params, Hgrad, JJ
from toy_chain import chain
R=0.5
print("control eps0 = 0, turning gates:")
import io, contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        out=chain(params(eps0=0.0),R,4000.0,0.005,6,tol=1e-8)
    except Exception as ex:
        out=None; print("exception",type(ex).__name__,ex)
lines=buf.getvalue().splitlines()
print("\n".join(lines[:3]+["  ..."]+lines[-3:]), "\n solution found:", out is not None)
print("control eps0 = 0, straight gates (all directions equal):")
with contextlib.redirect_stdout(io.StringIO()):
    out=chain(params(eps0=0.0),R,4000.0,0.0,6,tol=1e-8)
print(" solution found:", out is not None)
par=params()
out=chain(par,R,4000.0,0.005,6,tol=1e-9)
z,Xo,e,ns,hs=out
f=lambda t,y: (Hgrad(y[None,:],par)[1]@JJ.T)[0]
mx=0
for i in range(0,len(hs)):
    T=z[i+1,8]
    if hs[i]*T>1.5: continue
    s=solve_ivp(f,(0,hs[i]*T),z[i,:8],method='DOP853',rtol=1e-12,atol=1e-13)
    mx=max(mx,np.abs(s.y[:,-1]-z[i+1,:8]).max())
print("largest one-step defect of the discrete orbit against DOP853 (steps up to 1.5):",mx)
