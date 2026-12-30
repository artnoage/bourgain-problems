# Checks of the exact identities used in the second derivations of AUDIT.md (evidence only).
import numpy as np
rng=np.random.default_rng(8)
mx=[0,0,0]
for trial in range(300):
    n=12; Nb=[0,1,2,3]
    R=rng.normal(size=(n,n)); R=(R+R.T)/2
    J=rng.normal(size=(n,3)); Im=-(J@J.T)*rng.choice([0,1e-3,1.0])
    D0=R+1j*Im
    p=np.zeros(n); p[Nb]=1
    psi=rng.choice([-1,1],4)*rng.uniform(.2,2,4)
    b=rng.normal(size=n)+1j*rng.normal(size=n)
    E=rng.normal(); c0=E-psi.sum()          # c_0-E=-sum psi, as in (D3)
    G0=np.linalg.inv(D0); phi0=-(G0@p)
    e=phi0[Nb]-psi
    xi0=E+p@G0@p; z0=-G0@b
    for s in rng.uniform(-.3,.3,3):
        Sg=np.zeros((n,n))
        for i,x in enumerate(Nb): Sg[x,x]=s/((1+s)*psi[i])
        Gs=np.linalg.inv(D0+Sg); xis=E+p@Gs@p; cs=E+(1+s)*(c0-E); zs=-Gs@b
        r=np.zeros(n,complex); r[Nb]=e/psi
        rhs=(1+s)**2*(xi0-c0)-s*(1+s)*np.sum(e**2/psi)+s**2*(r@Gs@r)
        sc=1+np.linalg.norm(Gs)**2+np.linalg.norm(G0)**2+abs(rhs)
        mx[0]=max(mx[0],abs(xis-cs-rhs)/sc)
        rhs2=(1+s)*(p@z0)+s*(r@zs)
        mx[1]=max(mx[1],abs(p@zs-rhs2)/(sc*np.linalg.norm(b)))
print('exact identity for xi_0(s)-c_s, max rel. error',mx[0])
print('exact identity for p^T z_s,     max rel. error',mx[1])

# thinning: Russo's formula and the integrated inequality for a random set function
from itertools import combinations
def subsets(n):
    for m in range(1<<n): yield m
for n in (2,3,5):
    F=rng.uniform(0,1,1<<n)
    def e(q):
        return sum(q**bin(m).count('1')*(1-q)**(n-bin(m).count('1'))*F[m] for m in subsets(n))
    q=.37; h=1e-6
    lhs=q*(e(q+h)-e(q-h))/(2*h)
    rhs=0
    for m in subsets(n):
        w=q**bin(m).count('1')*(1-q)**(n-bin(m).count('1'))
        rhs+=w*sum(F[m]-F[m&~(1<<i)] for i in range(n) if m>>i&1)
    print('Russo n=%d'%n,lhs,rhs)
print('min over n>=2 of (1-1/n)^n =',min((1-1/n)**n for n in range(2,10000)))
