# Numerical check (double precision, exact gradients by hand-coded differentiation) of the bracket identities of Sections 2 and 3:
# (2.6) for {h1^k,h0} and {I,h1^k}, (3.8), the sign in (2.7), and the formula for Z_4 in Lemma 2.1. Not a proof.
import numpy as np, itertools, random
rng=np.random.default_rng(1)
modes=list(range(-6,7)); pos={n:i for i,n in enumerate(modes)}; M=len(modes)
v=rng.normal(size=M)+1j*rng.normal(size=M); lam=-0.7
# monomials given as (list n, list m, coeff)
def ev(mon,v):
    n,m,c=mon; r=c
    for a in n: r*=v[pos[a]]
    for b in m: r*=np.conj(v[pos[b]])
    return r
def grad(mons,v):
    gu=np.zeros(M,complex); gb=np.zeros(M,complex)
    for n,m,c in mons:
        for i,a in enumerate(n):
            r=c
            for j,x in enumerate(n):
                if j!=i: r*=v[pos[x]]
            for x in m: r*=np.conj(v[pos[x]])
            gu[pos[a]]+=r
        for i,b in enumerate(m):
            r=c
            for x in n: r*=v[pos[x]]
            for j,x in enumerate(m):
                if j!=i: r*=np.conj(v[pos[x]])
            gb[pos[b]]+=r
    return gu,gb
def br(g1,g2): return -1j*np.sum(g1[0]*g2[1]-g1[1]*g2[0])
# all sextics in modes
S=[]
trip={}
for a in itertools.combinations_with_replacement(modes,3): trip.setdefault((sum(a),sum(x*x for x in a)),[]).append(a)
for L in trip.values():
    for x,y in itertools.combinations(L,2):
        if not set(x)&set(y): S.append((x,y))
print("sextics up to sign:",len(S))
coef=[rng.normal()+1j*rng.normal() for _ in S]
h1=[]   # list of (k vector, monomial)
def kvec(n,m):
    k=np.zeros(M)
    for a in m: k[pos[a]]+=1
    for a in n: k[pos[a]]-=1
    return k
for (x,y),c in zip(S,coef):
    h1.append((kvec(x,y),(x,y,c))); h1.append((kvec(y,x),(y,x,np.conj(c))))
J=np.abs(v)**2; mass=J.sum()
g_h0=((2*lam*mass-lam*J)*np.conj(v),(2*lam*mass-lam*J)*v)
# (2.6): {h1^k,h0}=-i lam (k.J) h1^k and {I,h1^k}=-i (k.J*) h1^k
err=max(abs(br(grad([mon],v),g_h0)-(-1j*lam*(k@J)*ev(mon,v))) for k,mon in h1); print("err {h1^k,h0}:",err)
Js=J+0.1*rng.normal(size=M)
g_I=(Js*np.conj(v),Js*v)
err=max(abs(br(g_I,grad([mon],v))-(-1j*(k@Js)*ev(mon,v))) for k,mon in h1); print("err {I,h1^k}:",err)
# (3.8)
rho=0.3
Rs=[(k,mon) for k,mon in h1 if abs(k@Js)>12*rho]; Rn=[(k,mon) for k,mon in h1 if not abs(k@Js)>12*rho]
print("in R*:",len(Rs),"outside:",len(Rn))
gI1u=np.zeros(M,complex); gI1b=np.zeros(M,complex)
for k,mon in Rs:
    r=(k@Js)/(k@J); hk=ev(mon,v); gu,gb=grad([mon],v)
    gI1u+=-(1/lam)*(r*gu+hk*(-(k*np.conj(v))/(k@J)*r)); gI1b+=-(1/lam)*(r*gb+hk*(-(k*v)/(k@J)*r))
lhs=br(g_I,grad([mon for k,mon in h1],v))+br((gI1u,gI1b),g_h0)
rhs=-1j*sum((k@Js)*ev(mon,v) for k,mon in Rn)
print("err (3.8):",abs(lhs-rhs),"size",abs(rhs))
# (2.5),(2.7): the quartic part of H_lambda
q=[(a,b,c,a+b-c) for a in modes for b in modes for c in modes if (a+b-c) in pos]
P4=[((a,b),(c,d),lam/2) for a,b,c,d in q]
chi=[((a,b),(c,d),1j*(lam/2)/(a*a+b*b-c*c-d*d)) for a,b,c,d in q if a*a+b*b!=c*c+d*d]
nn=np.array(modes)**2
gL=(nn*np.conj(v),nn*v)
Zr=[((a,b),(c,d),lam/2) for a,b,c,d in q if a*a+b*b==c*c+d*d]
lhs=br(gL,grad(chi,v)); rhs=sum(ev(x,v) for x in Zr)-sum(ev(x,v) for x in P4); print("err (2.7):",abs(lhs-rhs),"chi real:",abs(sum(ev(x,v) for x in chi).imag))
print("Z4 formula err:",abs(sum(ev(x,v) for x in Zr)-(lam*mass**2-lam/2*(J**2).sum())))
