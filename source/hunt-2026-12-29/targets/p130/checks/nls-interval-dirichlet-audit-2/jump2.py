# values of h*f(h), h^2 f(h), f(h)=P'(h)+P'(-h), around a change of formula (degree 10, low letters (1,1,2,2))
import sys
sys.argv=['x','2','1','6','1','1']
from full import *
f=lru_cache(None)(lambda j:P(NS+NW,INF,diag(1,1,2,2,j))+P(NS+NW,INF,diag(1,1,2,2,-j)))
for h in list(range(2296,2314)): print(h, "h f = %.6g   h^2 f = %.6g"%(float(h*f(h)),float(h*h*f(h))))
print()
for h in list(range(9208,9226)): print(h, "h f = %.6g   h^2 f = %.6g"%(float(h*f(h)),float(h*h*f(h))))
