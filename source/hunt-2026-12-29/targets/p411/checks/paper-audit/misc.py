import numpy as np, sympy as sp
rng=np.random.default_rng(5)
# (a) J = min ||T g - 1||^2 + k0^2||g||^2  versus the determinant formula, and translation; one-step decay inequality
def Qidx(M): return [(i,j) for i in range(-M,M+1) for j in range(-M,M+1)]
def Tmat(M,V,E):
    big=Qidx(M+1); small=Qidx(M); pos={p:i for i,p in enumerate(big)}
    T=np.zeros((len(big),len(small)))
    for c,(i,j) in enumerate(small):
        T[pos[(i,j)],c]=V[(i,j)]-E
        for d in ((1,0),(-1,0),(0,1),(0,-1)): T[pos[(i+d[0],j+d[1])],c]+=1
    one=np.zeros(len(big)); one[pos[(0,0)]]=1
    return T,one,big,small,pos
for M in (1,2,3):
    V={p:rng.normal()*3 for p in Qidx(M+1)}; E=0.7; k0=np.exp(-1.3)
    T,one,big,small,pos=Tmat(M,V,E)
    A=T.T@T+k0**2*np.eye(len(small)); b=T.T@one
    g=np.linalg.solve(A,b)
    J1=np.sum((T@g-one)**2)+k0**2*np.sum(g**2)
    J2=np.linalg.det(np.block([[np.ones((1,1)),b[None,:]],[b[:,None],A]]))/np.linalg.det(A)
    print("J:",J1,J2)
# (b) zero energy example
lam=1.7; om=(np.sqrt(5)-1)/2; th=0.31; u=0.05; K=12
psi=lambda n1,n2: (-1)**n1 if n1==n2 else 0
err=0
for n1 in range(-K,K+1):
    for n2 in range(-K,K+1):
        h=psi(n1+1,n2)+psi(n1-1,n2)+psi(n1,n2+1)+psi(n1,n2-1)+(2*lam*np.cos(2*np.pi*(th+n1*om))+2*lam*np.cos(2*np.pi*(th+.5+n2*om))+(u if n1==n2 else 0))*psi(n1,n2)
        err=max(err,abs(h-u*psi(n1,n2)))
print("H psi = u psi, max error",err)
# number of patterns of u 1_{n1=n2}
for M in (1,2,3,5):
    S=set()
    for j in range(-4*M-3,4*M+4):
        S.add(tuple((m2-m1==j) for m1 in range(-M,M+1) for m2 in range(-M,M+1)))
    print("patterns",M,len(S),4*M+2,(2*M+1)**2)
# (c) discriminant degree of the characteristic polynomial for N'=1 (9x9) is heavy; use N'=1 with one coordinate removed -> check on random 1D-like example
z,E=sp.symbols("z E")
lam1,lam2=sp.Rational(3,2),sp.Rational(7,5)
import itertools
a1,a2=sp.Rational(3,5)+sp.I*sp.Rational(4,5),sp.Rational(5,13)+sp.I*sp.Rational(12,13)  # e^{2 pi i theta}
def pot(n1,n2): 
    f=lambda a,n: a*z**n+1/a*z**(-n)
    return sp.nsimplify(lam1)*f(a1,n1)+sp.nsimplify(lam2)*f(a2,n2)
sites=[(0,0),(1,0),(0,1),(1,1)]
H=sp.zeros(4,4)
for i,s in enumerate(sites):
    H[i,i]=pot(*s)
    for j,t in enumerate(sites):
        if abs(s[0]-t[0])+abs(s[1]-t[1])==1: H[i,j]=1
P=sp.expand((E*sp.eye(4)-H).det(method='berkowitz'))
d=sp.discriminant(sp.Poly(sp.expand(P*z**4),E),E) if False else sp.discriminant(sp.Poly(P,E),E)
d=sp.together(sp.expand(d)); num,den=sp.fraction(d)
print("disc: numerator degree",sp.degree(sp.expand(num),z),"denominator",sp.factor(den)," bound |j|<=N' d(d-1)=",1*4*3)
# (d) Lemma 3.4 count
def fr(x): return x-np.floor(x)
for w in ((np.sqrt(5)-1)/2, np.sqrt(2)-1, np.pi-3):
    worst=0
    for k0 in (10,30,100,300,1000,3000):
        k=np.concatenate([np.arange(k0+1,2*k0+1),-np.arange(k0+1,2*k0+1)]); x=np.sort(fr(k*w))
        for J in (1e-4,1e-3,1e-2,1e-1):
            c=np.searchsorted(x,x+J,side='right')-np.arange(len(x))
            worst=max(worst,c.max()/(k0*J+k0**(1/101)))
    print("Lemma 3.4: omega",round(w,5),"max ratio",worst)
