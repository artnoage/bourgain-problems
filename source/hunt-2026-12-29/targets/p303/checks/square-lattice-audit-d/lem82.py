"""Exact test of Lemma 8.2 and of the formal algebra in 8.5 (auditor's code)."""
from fractions import Fraction as F
import itertools, sympy as sp
import numpy as np
from scipy.optimize import linprog
A=[[2,-1,0],[-1,2,-1],[0,-1,2]]
def gram(m1,mu1,m2,mu2):
    M=list(m1)+[mu1]+list(m2)+[mu2]      # order a1 b1 c1 h1 a2 b2 c2 h2
    G=[[F(0)]*8 for _ in range(8)]
    for j in (0,4):
        for i in range(3):
            for k in range(3): G[j+i][j+k]+=-A[i][k]
        G[j+3][j+3]+=F(-1,2)
        G[j+3][j+1]+=1; G[j+1][j+3]+=1
    G[3][7]+=F(1,2); G[7][3]+=F(1,2)
    for i in range(8):
        for k in range(8): G[i][k]+=F(M[i]*M[k],2)
    return G
def q3(y): return F((y[0]+2*y[1]+y[2])**2,4)+F(y[0]**2+y[2]**2,2)
def s3(y): return y[0]+2*y[1]+y[2]
def main():
    R=6
    cnt=0; types={'HH':0,'DH':0,'DD':0}; full=0; bad=[]; nof=0
    import math
    def rank(G): return sp.Matrix(G).rank()
    pats=[]
    for m1 in itertools.product(range(-R,R+1),repeat=3):
        for mu1 in range(-R,R+1):
            nu2=2*mu1+s3(m1)          # 2 nu
            # condition (8.6): q(m1)+q(m2)=2+2nu^2
            rest=2+F(nu2*nu2,2)-q3(m1)
            if rest<0: continue
            pats.append((m1,mu1,nu2,rest))
    print(len(pats))
    # group second triples by (nu2, q)
    from collections import defaultdict
    D=defaultdict(list)
    for m1,mu1,nu2,rest in pats: D[(nu2,q3(m1))].append((m1,mu1))
    sols=[]
    for m1,mu1,nu2,rest in pats:
        for (m2,mu2) in D.get((nu2,rest),[]):
            sols.append((m1,mu1,m2,mu2,F(nu2,2)))
    print('solutions of (8.6) in the box',len(sols))
    import pickle; pickle.dump(sols,open('sols82.pkl','wb'))
    # verify rank 6 on a sample, u1=u2 in the radical
    import random
    random.seed(1)
    for s in random.sample(sols,60):
        m1,mu1,m2,mu2,nu=s; G=gram(m1,mu1,m2,mu2); Ms=sp.Matrix(G)
        ev=np.linalg.eigvalsh(np.array(G,float)); sig=(sum(ev>1e-9),sum(ev<-1e-9))
        d=[F(1,2),1,F(1,2),1,-F(1,2),-1,-F(1,2),-1]
        r=[sum(G[i][k]*d[k] for k in range(8)) for i in range(8)]
        assert Ms.rank()==6 and sig==(1,5) and all(x==0 for x in r),(s,Ms.rank(),sig,r)
    print('sample: rank 6, signature (1,5), u1-u2 in radical')
if __name__=='__main__': main()
