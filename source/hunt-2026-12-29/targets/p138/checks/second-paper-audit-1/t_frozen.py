# Lemma 3.1: construct H^kappa by the recipe of the paper, for the single power |u|^{2r}; exact arithmetic
# monomial = (k tuple, m tuple); polynomial in kappa: dict {(k,m,p):coef}
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial
from collections import defaultdict
import random, sys
def comps(n,parts):
    if parts==1: yield (n,); return
    for a in range(n+1):
        for r in comps(n-a,parts-1): yield (a,)+r
def newton(t):
    # e_t as polynomial in s_1..s_t : dict {partition multiplicities tuple:coef}; from exp(sum (-1)^{j-1}s_j z^j/j)
    res=defaultdict(F)
    def rec(j,rem,mult,c):
        if j>t:
            if rem==0: res[tuple(mult)]+=c
            return
        a=0
        while a*j<=rem:
            rec(j+1,rem-a*j,mult+[a],c*F((-1)**((j-1)*a),j**a*factorial(a))); a+=1
    rec(1,t,[],F(1)); return dict(res)
def build(N,r,skip=True):
    L=list(range(-N,N+1)); d=len(L)
    orig=defaultdict(F); C=list(comps(r,d))
    mom=defaultdict(list)
    for a in C: mom[sum(n*x for n,x in zip(L,a))].append(a)
    groups={}
    for M,lst in mom.items():
        for a in lst:
            for b in lst:
                k=tuple(x-y for x,y in zip(a,b)); m=tuple(min(x,y) for x,y in zip(a,b))
                c=F(factorial(r)**2)
                for x in a+b: c/=factorial(x)
                orig[(k,m)]+=c
                m0=tuple(0 if (kk==0 and mm==1) else mm for kk,mm in zip(k,m))
                if (k,m0) in groups: assert groups[(k,m0)]==c, 'coefficient depends on S'
                groups[(k,m0)]=c
    H=defaultdict(F)
    for (k,m0),c in groups.items():
        W=[i for i in range(d) if k[i]!=0 or m0[i]!=0]; O=[i for i in range(d) if i not in W]
        t=r-sum(map(abs,k))//2-sum(m0)
        if t>len(O): 
            continue
        for mult,cn in newton(t).items():
            # product: s1^{mult0} prod_{j>=2} s_j^{mult_{j-1}} with s1=M-sum_W I
            polys={(m0,0):c*cn}
            for jj,a in enumerate(mult):
                j=jj+1
                for _ in range(a):
                    new=defaultdict(F)
                    for (m,p),v in polys.items():
                        if j==1:
                            new[(m,p+1)]+=v
                            for i in W:
                                mm=list(m); mm[i]+=1; new[(tuple(mm),p)]-=v
                        else:
                            for i in O:
                                mm=list(m); mm[i]+=j; new[(tuple(mm),p)]+=v
                    polys=new
            for (m,p),v in polys.items(): H[(k,m,p)]+=v
    H={a:v for a,v in H.items() if v!=0}
    return L,orig,H
def ev(poly,L,u,w,kap=None):
    s=F(0)
    for key,v in poly.items():
        k,m=key[0],key[1]; x=v
        for i in range(len(L)):
            if k[i]>0: x*=u[i]**k[i]
            elif k[i]<0: x*=w[i]**(-k[i])
            if m[i]: x*=(u[i]*w[i])**m[i]
        if len(key)==3: x*=kap**key[2]
        s+=x
    return s
for N,r in [(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,2),(4,3),(4,2),(3,4),(4,4)]:
    L,orig,H=build(N,r)
    bad=[key for key in H if any(kk==0 and mm==1 for kk,mm in zip(key[0],key[1]))]
    degs=sorted(set(sum(map(abs,k))+2*sum(m) for k,m,p in H))
    ok=True
    for _ in range(3):
        u=[F(random.randint(-3,3)) for _ in L]; w=[F(random.randint(-3,3)) for _ in L]
        kap=sum(a*b for a,b in zip(u,w))
        ok&=(ev(orig,L,u,w)==ev(H,L,u,w,kap))
    sym=all(H.get((tuple(-x for x in k),m,p))==v for (k,m,p),v in H.items())
    I2=set(); d=len(L)
    for i in range(d):
        e=tuple(2 if j==i else 0 for j in range(d)); z=tuple([0]*d)
        I2.add(tuple(sorted((p,str(v)) for (k,m,p),v in H.items() if k==z and m==e)))
    mx=max(abs(v) for v in H.values())
    print('N',N,'r',r,'terms',len(H),'pair(0,1):',len(bad),'degrees',degs,'identity on M=kappa:',ok,'k->-k symmetric:',sym,'coef of I_n^2 (p,coef):',I2,'max|coef|',mx)
