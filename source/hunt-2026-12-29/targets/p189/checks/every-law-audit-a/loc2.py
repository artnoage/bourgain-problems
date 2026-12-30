from loc import *
import time
Cs=[1,2,4,8]
for sigma,p,n,ns in [(1.0,0.5,3200,24),(1.0,0.5,6400,8),(1.0,0.1,3200,24),(1.0,0.1,6400,8),(2.0,0.5,3200,24),(2.0,0.5,6400,8)]:
    t=time.time(); o,e=run(sigma,p,n,ns,Cs)
    print("sigma=%g p=%g n=%d"%(sigma,p,n)," ".join("C=%d: min %.4f med %.4f (ends min %.4f)"%(C,min(o[C]),np.median(o[C]),min(e[C])) for C in Cs if o[C]),"%.0fs"%(time.time()-t),flush=True)
