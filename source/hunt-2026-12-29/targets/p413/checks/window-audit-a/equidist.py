# (27.13): sup over arcs of |#-P|I|| (discrepancy) / P^0.6
import numpy as np
def disc(om,P):
    x=np.sort((np.arange(P)*om)%1.0); j=np.arange(P)
    a=(j+1)/P-x; b=x-j/P
    return P*(a.max()+b.max())
def cf(a):
    x=0.
    for k in reversed(a): x=1/(k+x)
    return x
for name,om in (("golden",(5**.5-1)/2),("sqrt2-1",2**.5-1),("cf [9,1,9,1,...]",cf([9,1]*20)),("cf [2,30,2,30..]",cf([2,30]*15))):
    print(name,[round(disc(om,P)/P**0.6,3) for P in (10,100,1000,10**4,10**5,10**6)])
