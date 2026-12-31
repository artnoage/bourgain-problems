"""Section 5 on a small example: F(rho) (4 discs orthogonal to S^1) + 4 or 16 discs inside B(0,1/3), radii times t."""
import numpy as np, math
from schottky_lib import gens, words, delta
def datum(rho,inner,t):
    p=math.sqrt(1+rho*rho); P=[p,1j*p,-p,-1j*p]; r=[rho]*4; th=[-1,1,-1,1]; bar=[2,3,0,1]
    k=4
    for (c,rad) in inner: P.append(c); r.append(rad*t)
    n=len(inner)
    for i in range(n): bar.append(4+(i^1)); th.append(1)
    return P,r,th,bar
inner4=[(0.15+0.15j,0.10),(-0.15+0.15j,0.10),(-0.15-0.15j,0.10),(0.15-0.15j,0.10)]
def grid(M,frac):   # M x M grid with discs in B(0,1/3)
    h=0.33/(math.sqrt(2)*((M-1)/2)+frac*1.0001) ; pts=[((i-(M-1)/2)+1j*(j-(M-1)/2))*h for i in range(M) for j in range(M)]
    assert max(abs(z) for z in pts)+frac*h<1/3
    return [(z,frac*h) for z in pts]
def dl(rho,inner,t,m):
    P,r,th,bar=datum(rho,inner,t); lev=words(gens(P,r,th,bar),bar,m); return delta(lev,m-2)
if __name__=="__main__":
    rho=0.7
    print("delta0=delta(F(0.7)) ~ 0.6097; with 4 inner discs:")
    for t in (1,0.5,0.1,1e-2,1e-4,1e-8): print("   t=%g  delta(D_t)~%.5f"%(t,dl(rho,inner4,t,6)))
    g4=grid(4,0.49)
    print("4x4 inner grid, radius .49*spacing: exponent of H alone and of D_t")
    P=[c for c,_ in g4]; r=[x for _,x in g4]; bar=[i^1 for i in range(16)]; lev=words(gens(P,r,[1]*16,bar),bar,4); print("   delta(H)~",[round(delta(lev,i),4) for i in (0,1,2)])
    for t in (1,0.5,0.1,1e-2,1e-4): print("   t=%g  delta(D_t)~%.5f"%(t,dl(rho,g4,t,4)))
