"""Lower bound of ||pi_h-pi_{h+1}|| by the law of Y (number of components equal to 1) for the FIRST d primes 2,3,5,...
(the case that is least favourable for sum 1/P_a).  Law of Y under p_t: Poisson-binomial with parameters q+(1-q)/P_a, q=e^{-t}.
Integration over q in (0,1): pi_h has the density lam q^{lam-1}, lam=2^{-h}; substitution q=v^{1/lam'} to remove the singularity."""
import numpy as np
from sympy import prime
def laws(d,qs):
    P=np.array([prime(i) for i in range(1,d+1)],float)
    L=np.zeros((len(qs),d+1)); L[:,0]=1
    for a in range(d):
        p=qs+(1-qs)/P[a]
        L[:,1:a+2]=L[:,1:a+2]*(1-p)[:,None]+L[:,:a+1]*p[:,None]; L[:,0]*=(1-p)
    return L
x,w=np.polynomial.legendre.leggauss(1200); x=(x+1)/2; w=w/2
for h in (0,1,2):
    lam=2.0**-h; mu=lam/2
    q=x**(1/mu)                                 # q^{mu} = x uniform: density mu q^{mu-1}dq = dx ;  lam q^{lam-1}dq = 2x dx
    row=[]
    for d in (1,2,4,10,30,100,300,1000):
        L=laws(d,q)
        diff=((2*x-1)*w)@L                      # pi_h - pi_{h+1}
        row.append((d,round(float(np.abs(diff).sum()),4)))
    print("h=",h,row,flush=True)
