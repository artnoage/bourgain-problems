# (4.11) by Monte Carlo at a K that satisfies the conditions of the proof (K0 = 61958 for |V|=1, k in [pi/4,3pi/4]); exact phases with big integers
import random, math
import numpy as np
random.seed(7)
def run(K,m,k1,k2,lam,q,n=60000):
    P=int(m*math.log2(K))+90; two=1<<P
    lo=int(k1/(2*math.pi)*2**60)<<(P-60); hi=int(k2/(2*math.pi)*2**60)<<(P-60)
    U=[random.randrange(lo,hi) for _ in range(n)]
    sh=P-60
    k=np.array([(u>>sh) for u in U],dtype=float)/2.0**60*2*np.pi
    s=np.sin(k); w=np.ones(n,complex); pw=1
    res=[]
    for i in range(1,m+1):
        nw=pw*K; g=K if i==1 else nw-pw; pw=nw
        ph=np.array([((g*u)&(two-1))>>sh for u in U],dtype=float)/2.0**60*2*np.pi
        v=lam*random.choice((-1,1))/s; z=np.exp(1j*ph)*w; w=z-v*z.imag
        a=1/np.abs(w); J=(k2-k1)*a.mean(); err=(k2-k1)*a.std()/math.sqrt(n)
        res.append((i,J,err,math.pi*q**i))
    return res
q=0.97250317
r=run(61958,60,math.pi/4,3*math.pi/4,1.0,q)
for i,J,e,b in r:
    if i in (1,2,3,5,10,20,30,40,50,60): print("K=61958 m=%2d  int dk/|omega_m| = %.4f +- %.4f   bound pi q^m = %.4f   (J_m/J_0)^(1/m) = %.4f, q = %.4f"%(i,J,e,b,(J/(math.pi/2))**(1/i),q))
print("all within bound (3 sigma):",all(J+3*e<=b for _,J,e,b in r))
