"""Lemma 4.5: exponent of F(rho), boundary length ell with 2cosh(ell/2)=4rho^-4-2, and the Rayleigh bound lambda_0<=ell sinh(1)/(2pi)
(lambda_0=delta(1-delta) if delta>=1/2)."""
import math
from schottky_lib import gens, words, delta
bar=[2,3,0,1]
for rho in (0.01,0.1,0.3,0.5,0.7,0.9,0.97,0.99):
    p=math.sqrt(1+rho*rho); lev=words(gens([p,1j*p,-p,-1j*p],[rho]*4,[-1,1,-1,1],bar),bar,10)
    d=[delta(lev,i) for i in (6,7,8)]; ell=2*math.acosh((4*rho**-4-2)/2)
    print("rho=%.2f delta~%.6f (previous levels %.6f %.6f) ell=%.4f  delta(1-delta)=%.5f  bound %.5f"%(rho,d[2],d[0],d[1],ell,d[2]*(1-d[2]),ell*math.sinh(1)/(2*math.pi)))
