# Test program of the author of the paper p136-drift-of-actions-non-local-perturbations. Subject: the numbers for the integral E_4 in Section 6. Evidence, not a part of a proof.
from fractions import Fraction as Fr
import sympy as sp, random
q={**{a:1 for a in (0,4,7,11)},**{b:-1 for b in (1,2,9,10)}}
S={a:sum(x for n,x in q.items() if n>=a) for a in range(12)}
print('S_n(q):',S)
om={0:6,1:6,2:6,4:12,7:12,9:6,10:6,11:6}
w={a:sum(om[n] for n in om if n>=a)//6 for a in range(12)}
sg={a:S[a] for a in S if S[a]}
print('varsigma',sg,'w',{a:w[a] for a in sg})
f=lambda g:sum(g(a) for a in sg)
print([f(lambda a:sg[a]),f(lambda a:a*sg[a]),f(lambda a:sg[a]*w[a]),f(lambda a:a*sg[a]*w[a]),f(lambda a:sg[a]*w[a]**2),
 f(lambda a:sg[a]**2),f(lambda a:a*sg[a]**2),f(lambda a:sg[a]**2*w[a]),'cubic',f(lambda a:sg[a]**3)])
# E4 formula against the matrix of the Lax operator is replaced by a check of the generating function
import mpmath as mp
mp.mp.dps=60
g=[mp.mpf(random.random())/3 for _ in range(6)]
S_=lambda n: sum(g[n-1:]) if n>=1 else sum(g)
la=lambda n: n-sum(g[n:])   # lambda_n = n - sum_{k>n} gamma_k
def G(eta):
    p=1/(1+eta*la(0))
    for n in range(1,7): p*=1-eta*g[n-1]/(1+eta*la(n))
    return p
c=mp.taylor(G,0,6)
E=[(-1)**k*c[k] for k in range(5)]
E2,E3,E4=E[2],E[3],E[4]
print('E0,E1',E[0],mp.nstr(E[1],5))
print('E2-sum n g',mp.nstr(E2-sum(n*g[n-1] for n in range(1,7)),5))
print('E3',mp.nstr(E3-(sum(n**2*g[n-1] for n in range(1,7))-sum(S_(n)**2 for n in range(1,7))),5))
print('E4',mp.nstr(E4-E2**2/2-(sum(n**3*g[n-1] for n in range(1,7))-3*sum((n-mp.mpf(1)/2)*S_(n)**2 for n in range(1,7))+sum(S_(n)**3 for n in range(1,7))),5))
# direct limit of the change of E4 for the chain c_j=2j
def E4act(J,k):
    N=max(J); 
    Sn={};t=mp.mpf(0)
    for n in range(N,0,-1):
        t+=k*J.get(n,0); Sn[n]=t
    return sum(-3*(n-mp.mpf(1)/2)*Sn[n]**2+Sn[n]**3 for n in Sn)
def J(P):
    d={}
    for (typ,j),p in P.items():
        t=48*j+(1 if typ=='D' else 13)
        for a,x in q.items(): d[t+a]=mp.mpf(2)**(-j)*om[a]+2*x*p
    return d
M=45
mu0=mp.sqrt(3)/2; muN=mp.sqrt(mp.mpf(6)/11)
P0={(t,j):(mu0*mp.mpf(2)**-j if t=='D' else 0) for t in 'DY' for j in range(M)}
PN={(t,j):(muN*mp.mpf(2)**-j if t=='D' else (muN/2 if j<2 else 0)) for t in 'DY' for j in range(M)}
for k in (mp.mpf(1),mp.mpf('0.01')):
    ch=E4act(J(PN),k)-E4act(J(P0),k)
    print('kappa',k,'change/k^2',mp.nstr(ch/k**2,15),'formula',mp.nstr(-mp.mpf(4320)/11-mp.mpf(14580)/11*k,15))
