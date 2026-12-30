# Test of Lemma 5.1 and of the step identity (5.9) by explicit computation with polynomials, N=2,3.
import random, math, cmath
import numpy as np
from scipy.integrate import solve_ivp
from ukjm import Alg
random.seed(11)
def rpoly(al,nt,kmax,mdeg,scale):
    F={}
    while len(F)<nt:
        k=tuple(random.randint(-kmax,kmax) for _ in range(al.N))
        m=[0]*al.N
        for _ in range(mdeg()): m[random.randrange(al.N)]+=1
        if (k,tuple(m))==(al.z0,al.z0): continue
        F[(k,tuple(m))]=scale*complex(random.gauss(0,1),random.gauss(0,1))
    return F
# Lemma 5.1
mxerr=0
for t in range(200):
    al=Alg([random.uniform(0.1,1.2) for _ in range(random.choice([1,2,3]))])
    Q=rpoly(al,3,2,lambda:random.choice([2,3]),1.0); F=rpoly(al,4,2,lambda:random.choice([0,1]),1.0)
    F0=al.P(F,lambda d:d==0)
    L=al.P(al.br(Q,F),lambda d:d<=1); R=al.P(al.br(Q,F0),lambda d:d==1)
    D=al.add(L,al.scale(-1,R)); mxerr=max([mxerr]+[abs(c) for c in D.values()])
    # P_0{Q,F}=0
    assert all(abs(c)<1e-12 for c in al.P(al.br(Q,F),lambda d:d==0).values())
print("Lemma 5.1: max deviation",mxerr)
# One step
for N in (2,3):
    A=[0.3,0.2,0.25][:N]; al=Alg(A); om=[1.03,2.11,3.37][:N]
    e1=[tuple(1 if i==j else 0 for i in range(N)) for j in range(N)]
    LJ={(al.z0,e1[j]):om[j] for j in range(N)}
    E=rpoly(al,7,2,lambda:random.choice([0,1]),2e-3); E[(al.z0,e1[0])]=1e-3
    Q=rpoly(al,5,1,lambda:2,0.4)
    H=al.add(LJ,E,Q)
    ks={k for (k,m) in E}|{k for (k,m) in al.br(Q,E)}
    dot=lambda k:sum(a*b for a,b in zip(k,om))
    R={k for k in ks if k!=al.z0 and abs(dot(k))>0.4}      # the rest is 'postponed'
    R={k for k in R if random.random()<0.8}
    part=lambda G:{q:c for q,c in G.items() if q[0] in R}
    solve=lambda G:{q:1j/dot(q[0])*c for q,c in G.items() if q[0] in R}
    E0=al.P(E,lambda d:d==0); F0=solve(E0)
    Y=al.add(E,al.P(al.br(Q,F0),lambda d:d==1)); F=solve(Y)
    YR=part(Y)
    assert max([0]+[abs(c) for c in al.add(al.br(LJ,F),YR).values()])<1e-14
    W=al.br(E,F); T1=al.add(E,Q); T2=YR; lmax=5 if N==2 else 4
    X=T1; Z=T2
    X=al.br(X,F)
    for l in range(2,lmax+1):
        X=al.br(X,F); Z=al.br(Z,F)
        W=al.add(W,al.scale(1/math.factorial(l),X),al.scale(-1/math.factorial(l),Z))
    sig=[Y.get((al.z0,e1[j]),0) for j in range(N)]
    Enew=al.add({q:c for q,c in Y.items() if q[0] not in R and q[0]!=al.z0},al.P(W,lambda d:d<=1))
    Qnew=al.add(Q,al.P(al.br(Q,F),lambda d:d>=2),al.P(W,lambda d:d>=2))
    LJ2={(al.z0,e1[j]):om[j]+sig[j] for j in range(N)}
    Hnew=al.add(LJ2,Enew,Qnew)
    dF={a:al.d(a,F) for a in al.letters}
    def rhs(t,y):
        z=list(y[:N]); zb=list(y[N:])
        return np.array([-1j*al.ev(dF[(j,-1)],z,zb) for j in range(N)]+[1j*al.ev(dF[(j,1)],z,zb) for j in range(N)])
    vals=[]
    for t in range(4):
        th=[random.uniform(0,6.28) for _ in range(N)]
        z=[A[j]*cmath.exp(-1j*th[j])+0.03*complex(random.gauss(0,1),random.gauss(0,1)) for j in range(N)]
        zb=[A[j]*cmath.exp(1j*th[j])+0.03*complex(random.gauss(0,1),random.gauss(0,1)) for j in range(N)]
        sol=solve_ivp(rhs,(0,1),np.array(z+zb,dtype=complex),method='DOP853',rtol=1e-13,atol=1e-15)
        y=sol.y[:,-1]; vals.append((al.ev(H,list(y[:N]),list(y[N:])),al.ev(Hnew,z,zb),al.ev(H,z,zb)))
    c=[a-b for a,b,_ in vals]; naive=[a-b for a,_,b in vals]
    print("N=%d |R|=%d, postponed %d; spread of H(Phi)-Hnew over points: %.2e ; |H(Phi)-H| ~ %.2e"%(N,len(R),len(ks)-len(R),max(abs(x-c[0]) for x in c),max(abs(x) for x in naive)))
    print("     sup|E_+|(coeff, k in R) = %.2e   (E had %.2e)"%(max([0]+[abs(c) for q,c in Enew.items() if q[0] in R]),max(abs(c) for q,c in E.items())))
