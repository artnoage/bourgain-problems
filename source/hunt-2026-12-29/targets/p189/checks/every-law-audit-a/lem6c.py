# exact rank over Q of span{R_w : |w|=h} for special energies (elements of finite order etc.)
import numpy as np, itertools, sympy as sp
from fractions import Fraction
P=2**31-1
def rho(t):  # A=[[t,-1],[1,0]], integer t ; G^T=[[t,1],[-1,0]]
    a,b,c,d=t,1,-1,0
    return np.array([[a*a,a*c,c*c],[2*a*b,a*d+b*c,2*c*d],[b*b,b*d,d*d]],dtype=object)
def rank_mod(M,p=P):
    M=[[int(x)%p for x in r] for r in M]; r=0; n=len(M[0])
    for c in range(n):
        piv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],p-2,p); M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
        if r==len(M): break
    return r
def ranks(l,lp,a,b,hmax=12):
    # incremental: S_{h+1}=R_a S_h + R_b S_h ; keep a basis only
    Rs=[np.kron(rho(l-v),rho(lp-v)) for v in (a,b)]
    basis=[np.eye(9,dtype=object)]; out=[1]
    for h in range(1,hmax+1):
        cand=[(R.dot(M))%P for R in Rs for M in basis]
        rows=[c.reshape(81).tolist() for c in cand]
        # select independent rows
        sel=[]; ech=[]
        for idx,row in enumerate(rows):
            v=[x%P for x in row]
            for (c,e) in ech:
                if v[c]:
                    f=v[c]; v=[(x-f*y)%P for x,y in zip(v,e)]
            c=next((i for i,x in enumerate(v) if x),None)
            if c is None: continue
            inv=pow(v[c],P-2,P); v=[x*inv%P for x in v]
            ech.append((c,v)); sel.append(idx)
        basis=[cand[i] for i in sel]; out.append(len(basis))
        if len(basis)==81 and h>=7: break
    return out
for (l,lp,a,b) in ((0,1,0,1),(0,-1,0,1),(1,2,0,1),(0,1,0,2),(1,-1,0,1),(1,-1,0,2),(0,2,0,2),(2,0,1,0),(1,0,0,1),(0,3,1,2),(2,-2,0,1),(1,-1,-1,1),(1,-1,1,-1),(3,-3,3,-3),(2,-2,2,-2),(5,-5,0,1)):
    print("l=%d l'=%d a=%d b=%d ranks h=0,1,..:"%(l,lp,a,b),ranks(l,lp,a,b,40))
