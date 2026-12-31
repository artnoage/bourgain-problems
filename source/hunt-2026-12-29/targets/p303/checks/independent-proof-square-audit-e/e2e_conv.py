from endtoend import *
from loop_const import curveI
from periods import coin_curve
import time
name=sys.argv[1]
ctx.prec=400
from m0 import exact_data
from coins import build
ctx.prec=400
typ,d,Kf,C0=build(name)
Ct = curveI(name) if typ!="C0" else coin_curve(name)
v0=d["v0"]
k2s=2*(arb(v0.denominator)/arb(v0.numerator)).atan()
k1s=2*(arb(d["X0"].denominator)/arb(d["X0"].numerator)).atan() if typ!="C0" else arb(0)
tau=arb(1)/10**5
C=midm(Ct(acb(tau)))
U=C*adjm(C)
print(name,"unitarity %.1e"%max(abs(complex(U[i,j]-(1 if i==j else 0))) for i in range(4) for j in range(4)))
ex=[(acb(0),acb(0),acb(0)),(acb(k1s),acb(k2s),acb(tau))]
prev=None
for nq,ns in ((12,12),(24,12),(24,16),(24,24),(32,24),(32,32),(32,48)):
    t0=time.time(); R,cr=Rstar(C,ex,nq=nq,ns=ns,verbose=prev is None)
    print("nq,ns",nq,ns,"time %.1f"%(time.time()-t0), "" if prev is None else "diff to previous %.2e"%max(abs(complex((R-prev)[i,j])) for i in range(4) for j in range(4)))
    prev=R; sys.stdout.flush()
