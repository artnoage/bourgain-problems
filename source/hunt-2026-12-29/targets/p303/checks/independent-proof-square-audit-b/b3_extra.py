"""Does B_3 change when the full A_30, A_01 (with u_0-terms), K_1 theta s^4 (the t in Khat) and higher terms are included?  Also rank of B_3."""
import mpmath as mp, pickle
import b3, localdata as ld
from b3 import *
mp.mp.dps=60
K,u0,u1,u2,w1=data(); L=ld.L
print("keys of the local data:",list(L.keys()))
u3=L["u3"]; w2=L["w2"]
import random
random.seed(5)
R1=mp.matrix(4,4); R2=mp.matrix(4,4)
for i in range(16):
    R1[i//4,i%4]=mp.mpc(random.uniform(-1,1),random.uniform(-1,1)); R2[i//4,i%4]=mp.mpc(random.uniform(-1,1),random.uniform(-1,1))
f3=[phi_k(3,0,k) for k in range(12)]; f01=[phi_k(0,1,k) for k in range(12)]
def ex(z,th):
    p3=mp.fsum(c*th**k for k,c in enumerate(f3)); p1=mp.fsum(c*th**k for k,c in enumerate(f01))
    return mp.pi*((u0*u3.H+u3*u0.H)*p3+(u0*w2.H+w2*u0.H)*p1)*z**5 + R2*z**6
N=Ncoef(K,u0,u1,u2,w1); Nx=Ncoef(K,u0,u1,u2,w1,extra=ex)
print("|B_2| with extra terms:",mp.nstr(mp.norm(Bk(Nx,2)),4))
print("|B_3(extra)-B_3| =",mp.nstr(mp.norm(Bk(Nx,3)-Bk(N,3)),4))
# terms K_1*theta*vs^4 (dependence of Khat on t): these are absorbed in tau'
Nt=Ncoef(K,u0,u1,u2,w1,extra=lambda z,th: R1*th*z**4)
print("with R1*theta*vs^4 kept as a function of (vs,theta) instead of tau': |B_2| =",mp.nstr(mp.norm(Bk(Nt,2)),4)," |B_3 change| =",mp.nstr(mp.norm(Bk(Nt,3)-Bk(N,3)),4))
B3=Bk(N,3); U,S,V=mp.svd_c(B3); print("singular values of B_3:",[mp.nstr(x,8) for x in S])
