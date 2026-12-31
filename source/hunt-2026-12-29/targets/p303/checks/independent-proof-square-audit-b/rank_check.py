"""Structural zero eigenvalue of B_3: test with random K (Re P_F K P_F>=1/2), random u_0,u_1,u_2,w_1."""
import mpmath as mp, random
from b3 import Ncoef,Bk,disc4
mp.mp.dps=50
for seed in (1,2):
    random.seed(seed)
    r=lambda n,m: mp.matrix([[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(m)] for _ in range(n)])
    A=r(4,4); H=(A+A.H)/2; B=r(4,4); K=B*B.H/4+mp.eye(4)/2+1j*H
    u0,u1,u2,w1=[r(4,1)/3 for _ in range(4)]
    N=Ncoef(K,u0,u1,u2,w1); B3=Bk(N,3); ev,d=disc4(B3)
    print("random data",seed,": |B_2|=",mp.nstr(mp.norm(Bk(N,2)),3)," eigenvalues of B_3:",[mp.nstr(x,8) for x in ev]," |B_3-B_3^*|=",mp.nstr(mp.norm(B3-B3.H),3))
