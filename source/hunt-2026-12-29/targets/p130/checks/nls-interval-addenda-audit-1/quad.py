# exact arithmetic: (3.19),(3.20), Lemma 3.11(a); model of Lemma 6.5, item (1), with arbitrary positive I_l
from fractions import Fraction as F
import random
random.seed(1)
def quads(amax,bmax):
    from collections import defaultdict
    d=defaultdict(list)
    for x in range(1,bmax+1):
        for y in range(x,bmax+1): d[x*x+y*y].append((x,y))
    out=[]
    for v in d.values():
        for (a,b) in v:
            for (c,e) in v:
                if a<c<=e<b and a<=amax: out.append((a,b,c,e))
    return out
Q=quads(60,400)
print('number of quadruples with a<=60,b<=400:',len(Q))
def G(l,j): return F(1,(j-l)**2)+F(1,(j+l)**2)
worst=None; bad=0
for (a,b,c,d) in Q:
    kz=F(1,a*a)+F(1,b*b)-F(1,c*c)-F(1,d*d)
    if not kz>=F(1,2*a**4): bad+=1
    ls=range(1,a) if a<=25 else random.sample(range(1,a),8)
    for l in ls:
        val=G(l,a)+G(l,b)-G(l,c)-G(l,d)
        r=val/kz
        if r<2: bad+=1
        if worst is None or r<worst[0]: worst=(r,(a,b,c,d),l)
print('violations of kappa.z>=1/(2a^4) or (3.20):',bad,' smallest ratio sum kappa_j G_l/(kappa.z)=',float(worst[0]),worst[1:])
# derivative of Z from (3.19), exact, random actions; compare the full sum with the l<a part of the first sum
def dZ(I,j,N):
    s1=sum(I[l]**2*G(l,j) for l in range(1,N+1) if l!=j)
    s2=sum(I[l]*G(l,j) for l in range(1,N+1) if l!=j)
    return -F(1,8)*s1-F(1,4)*I[j]*s2-F(3,32)*I[j]**2/F(j*j)
def Z(I,N):
    s=F(0)
    for l in range(1,N+1):
        for j in range(1,N+1):
            if l!=j: s+=I[l]**2*I[j]*G(l,j)
    return -F(1,8)*s-F(1,32)*sum(I[j]**3/F(j*j) for j in range(1,N+1))
N=9
I=[F(0)]+[F(random.randint(1,50),random.randint(1,50)) for _ in range(N)]
# exact derivative of the cubic polynomial Z via 4 values (cubic in I_j)
ok=True
for j in range(1,N+1):
    vals=[]
    for t in (-2,-1,1,2):
        J=I[:]; J[j]=I[j]+t; vals.append(Z(J,N))
    der=(vals[0]-8*vals[1]+8*vals[2]-vals[3])/12
    ok&=(der==dZ(I,j,N))
print('formula for dZ/dI_j (exact):',ok)
# full kappa.dZ with quickly decreasing I_l=s_l*A*l^-M (M=40), s_l random in [A^eps l^-1.1, A^-eps l^.1]-like range
import math
cnt=0; mxr=0
for (a,b,c,d) in random.sample([q for q in Q if 6<=q[0]<=20 and q[1]<=60],60):
    M=60; Nn=b+3
    A=F(1,10**6)
    I=[F(0)]+[A*F(random.randint(1,300),100)*F(1,l)*F(1,l**M) if random.random()<.5 else A*F(random.randint(1,300),100)*F(1,l**M) for l in range(1,Nn+1)]
    kz=F(1,a*a)+F(1,b*b)-F(1,c*c)-F(1,d*d)
    tot=dZ(I,a,Nn)+dZ(I,b,Nn)-dZ(I,c,Nn)-dZ(I,d,Nn)
    ratio=float(-tot/(F(1,4)*I[1]**2*kz)); 
    if ratio<1-1e-9: cnt+=1
    mxr=max(mxr,ratio)
print('model of Lemma 6.5(1): cases with -kappa.dZ < (1/4) I_1^2 kappa.z :',cnt,'of 60; largest ratio',mxr)
