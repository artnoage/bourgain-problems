"""refined |Sigma(p/q)| (fine x grid) against mean|a|/2 (several phases)"""
import numpy as np
from density_lib import *
tests = {
    "AMO lambda=2": (lambda x: 4*np.cos(2*np.pi*x), lambda x: -8*np.pi*np.sin(2*np.pi*x)),
    "2*2.5(cos+0.12 sin4pi x)": (lambda x: 5*np.cos(2*np.pi*x)+0.6*np.sin(4*np.pi*x),
                                 lambda x: -10*np.pi*np.sin(2*np.pi*x)+2.4*np.pi*np.cos(4*np.pi*x)),
    "GPS a=2.5 b=0.3": (lambda x: 5*np.cos(2*np.pi*x)/(1-0.3*np.cos(2*np.pi*x)),
                        lambda x: -10*np.pi*np.sin(2*np.pi*x)/(1-0.3*np.cos(2*np.pi*x))**2),
}

for name,(vf,dvf) in tests.items():
    ms=[]
    for x in (0.31,0.77,0.123,0.555):
        E,a,c,edge=box(vf,dvf,GOLD,5000,x)
        ok=edge<1e-10
        ms.append(abs(a[ok]).mean()/2)
    out=[]
    for n in (8,9,10):
        p,q=fib(n)
        r=[spectrum_measure(vf,p,q,nx=nx) for nx in (100,200,400)]
        # error is linear in 1/nx: Richardson
        out.append((q,r[-1],2*r[-1]-r[-2]))
    print(name,'mean|a|/2: %.4f +- %.4f'%(np.mean(ms),np.std(ms)),' |Sigma(p/q)|:',[(q,round(a,4),round(b,4)) for q,a,b in out])
