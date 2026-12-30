import numpy as np, io, contextlib
from toy import params
from toy_chain import chain
R=0.5
for eps0 in (0.2,0.0):
    par=params(eps0=eps0); N0=40
    with contextlib.redirect_stdout(io.StringIO()):
        z,Xo,e,ns,hs=chain(par,R,4000.0,0.005,N0,tol=1e-8)
    cr=z[ns*np.arange(N0+1),:8]; phi=2*par[2]*(cr[:,5:7]-Xo)
    mid=z[ns*np.arange(N0)+ns//2,:8]; an=np.arctan2(mid[:,2],mid[:,1])
    print(f"eps0={eps0}: angle of p_U first {an[0]:.5f}, last {an[-1]:.5f}, spread {an.max()-an.min():.2e}; max|phi_a| at the crossings {np.abs(phi).max():.3f} (gate 1)")
