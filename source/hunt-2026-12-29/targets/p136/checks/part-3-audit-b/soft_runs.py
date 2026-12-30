#!/usr/bin/env python3
"""fullchain.py with a soft permanent part (lambda_min(S) = 0.0084 w/g is not >> w): the hypothesis lambda_* >> w is violated on purpose.
One start from the polygon, up to 500 Newton steps; prints the state every 50 steps."""
import numpy as np, sys, time
from fullchain import Full
g=float(sys.argv[1]); c=Full(3,1.0,g,0,4); M=4; y=c.poly.copy(); t0=time.time()
Full.minimize.__defaults__=(50,False); fo=0.
for r in range(10):
    f,y=c.minimize(y); xi=y[c.cor]-c.poly[c.cor]; d=np.diff(y,axis=0); ym=.5*(y[1:]+y[:-1]); ph=ym@c.Pu.T+np.outer(c.zm,c.Pz); U=(1-np.cos(ph))@c.c
    print("g=%g steps<=%d F=%.6f max|y(xi)|=%.4f max|Q|=%.4f min(1/4+2U)=%.4f %.0fs"%(g,50*(r+1),f,np.abs(xi[:,:M]).max(),np.linalg.norm(y[:,M:],axis=1).max(),(.25+2*U).min(),time.time()-t0),flush=True)
    if abs(f-fo)<1e-9*abs(f): break
    fo=f
