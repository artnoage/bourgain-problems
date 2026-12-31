# Second opinion on Section 5.6 (coin C_*): exact R_60, l_1, l_2 (fractions) and the three integrals (mpmath quadrature, not rigorous).
from fractions import Fraction as Fr
import mpmath as mp, sys
C3=[[1,2,2],[2,-2,1],[2,1,-2]]           # 3 C_*
steps=[(-1,-1),(1,0),(0,1)]
NM=60
# m_n = 3^n int W_k^n dk = 3^n * (amplitude matrix of return to 0 after n steps), only n = 0 mod 3
def returns(NM):
    psi=[{(0,0):[1 if i==j else 0 for i in range(3)]} for j in range(3)]
    ms=[]
    for n in range(1,NM+1):
        new=[]
        for j in range(3):
            d={}
            for (a,b),v in psi[j].items():
                w=[sum(C3[i][l]*v[l] for l in range(3)) for i in range(3)]
                for i in range(3):
                    if w[i]:
                        p=(a+steps[i][0],b+steps[i][1]); d.setdefault(p,[0,0,0])[i]+=w[i]
            new.append(d)
        psi=new
        ms.append([[psi[j].get((0,0),[0,0,0])[i] for j in range(3)] for i in range(3)])
    return ms
ms=returns(NM)
def mul(A,B): return [[sum(A[i][l]*B[l][j] for l in range(3)) for j in range(3)] for i in range(3)]
# M = 1 + M A  =>  a_n = m_n - sum_{0<k<n} m_k a_{n-k}
a=[]
for n in range(1,NM+1):
    X=[r[:] for r in ms[n-1]]
    for k in range(1,n):
        Y=mul(ms[k-1],a[n-k-1])
        for i in range(3):
            for j in range(3): X[i][j]-=Y[i][j]
    a.append(X)
R=[[Fr(0)]*3 for _ in range(3)]
for n,A in enumerate(a,1):
    for i in range(3):
        for j in range(3): R[i][j]+=Fr(sum(A[l][i]*A[l][j] for l in range(3)),9**n)
print('(R_60)_- =',float(R[1][1]-R[1][2]))
v=[Fr(1),Fr(1,16),Fr(1,16)]; ray=sum(v[i]*R[i][j]*v[j] for i in range(3) for j in range(3))/sum(t*t for t in v)
print('Rayleigh quotient =',float(ray))
# even block of M: basis e0, (e1+e2)/sqrt2
def even(m,n):
    q=Fr(1,3**n); return [[m[0][0]*q,2*m[0][1]*q],[(m[1][0]+m[2][0])*q/2,(m[1][1]+m[1][2])*q]]   # similar matrix (basis e0, e1+e2)
E3=even(ms[2],3); E6=even(ms[5],6)
tr3=E3[0][0]+E3[1][1]; det3=E3[0][0]*E3[1][1]-E3[0][1]*E3[1][0]; tr6=E6[0][0]+E6[1][1]
print('l_1 =',tr3,' l_2 =',tr6+det3-tr3*tr3/2)
mp.mp.dps=20
def mom(tau):
    s0=4*mp.sinh(mp.asinh(tau)/3)      # s^3+12 s = 16 tau
    H=s0+4*tau
    d1=lambda v:2*mp.sqrt(s0+v*v+4*tau)/((s0+v*v)*(16+(s0+v*v)**2)*mp.sqrt((s0+v*v)**2+(s0+v*v)*s0+s0**2+12))
    d2=lambda v:2*v*v/((4*tau+v*v)*(16+(4*tau+v*v)**2)*mp.sqrt((4*tau+v*v)**3+12*(4*tau+v*v)+16*tau))
    pts=[0,mp.sqrt(s0)/4,mp.sqrt(s0),1,3,10,mp.inf]; pts=sorted(set(pts))
    q=lambda f:mp.quad(f,pts)
    A=[q(lambda v:v**(2*j)*d1(v)) for j in range(3)]; B=[q(lambda v:v**(2*j)*d2(v)) for j in range(3)]
    V=(A[0]*A[2]-A[1]**2)+(B[0]*B[2]-B[1]**2)+H*H*A[0]*B[0]+2*H*(A[1]*B[0]+A[0]*B[1])+A[2]*B[0]+2*A[1]*B[1]+A[0]*B[2]
    y1=lambda v:2*v*v*mp.sqrt((s0+v*v)**2+(s0+v*v)*s0+s0**2+12)/(mp.sqrt(s0+v*v+4*tau)*(s0+v*v)*(16+(s0+v*v)**2))
    y2=lambda v:2*mp.sqrt((4*tau+v*v)**3+12*(4*tau+v*v)+16*tau)/((4*tau+v*v)*(16+(4*tau+v*v)**2))
    return 288/mp.pi**2*V, 4/mp.pi*(q(y1)+q(y2))
w=lambda x:1+mp.mpf(3)/8*mp.cos(x)-mp.mpf(1)/4*mp.cos(2*x)
cache={}
def g(x):
    if x not in cache: cache[x]=mom(mp.tan(x/2))
    return cache[x]
nodes=[0,mp.mpf(1)/1000,mp.mpf(1)/50,mp.mpf(1)/4,mp.pi/2,mp.pi-mp.mpf(1)/4,mp.pi-mp.mpf(1)/50,mp.pi-mp.mpf(1)/1000,mp.pi]
mp.mp.dps=15
I1=mp.quad(lambda x:w(x)*mp.log(g(x)[0]),nodes,maxdegree=4)/mp.pi
I2=mp.quad(lambda x:mp.log(g(x)[1]),nodes,maxdegree=4)/mp.pi
I3=mp.quad(lambda x:w(x)*mp.log(w(x)),[0,1,2,mp.pi])/mp.pi
print('int w log det rho_+ =',I1,' int log rho_- =',I2,' int w log w =',I3)
