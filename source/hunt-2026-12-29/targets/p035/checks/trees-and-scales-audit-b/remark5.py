# Remark 5: exact combinatorial facts and LP values of the transport norms.
import itertools, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
# (1) every ball in {0..L} (radius r) is covered by three balls of radius r/2 with centres in {0..L}
def cover_ok(L):
    for x in range(L+1):
        for r2 in range(0,4*L+3):           # r = r2/2, half-integer radii suffice: B(x,r) and B(c,r/2) change only at r in {integers}, r/2 integers
            r=Fr(r2,2)
            lo=max(0,x-int(r)); hi=min(L,x+int(r)); a=int(r/2)
            need=0; p=lo
            while p<=hi:                    # greedy: a ball with centre c <= L covering p and going right as far as possible
                c=min(p+a,L); need+=1; p=c+a+1
            if need>3: return False,(L,x,r)
    return True,None
print('three balls in {0..L}, L<=60:',all(cover_ok(L)[0] for L in range(1,61)))
# (2) norms: F(M), M={0..L}^n with l_infty metric: dual LP max <f,mu>, f 1-Lipschitz for king moves (graph metric = l_infty metric)
def norm(mu,L,n):
    pts=list(itertools.product(range(L+1),repeat=n)); idx={p:i for i,p in enumerate(pts)}
    rows=[];cols=[];vals=[];k=0
    for p in pts:
        for e in itertools.product((-1,0,1),repeat=n):
            if any(e):
                q=tuple(a+b for a,b in zip(p,e))
                if q in idx:
                    rows+= [k,k]; cols+=[idx[p],idx[q]]; vals+=[1.,-1.]; k+=1
    A=coo_matrix((vals,(rows,cols)),shape=(k,len(pts)))
    c=np.zeros(len(pts))
    for p,v in mu.items(): c[idx[p]]-=float(v)
    bounds=[(0,0) if i==0 else (None,None) for i in range(len(pts))]
    r=linprog(c,A_ub=A.tocsr(),b_ub=np.ones(k),bounds=bounds,method='highs')
    return -r.fun
def add(mu,p,v): mu[p]=mu.get(p,0)+v
def test(n,L):
    U=list(itertools.product(range(1,L),repeat=n)); w=Fr(1,len(U))
    out=[]
    ys=[]
    for i in range(n):
        mu={}
        for u in U:
            add(mu,tuple(u[j]+(j==i) for j in range(n)),w); add(mu,u,-w)
        ys.append(mu)
    nu=[norm(y,L,n) for y in ys]
    for xi in itertools.product((-1,1),repeat=n):
        s={}; z={}
        for i in range(n):
            for p,v in ys[i].items(): add(s,p,xi[i]*v)
        for u in U: add(z,tuple(a+b for a,b in zip(u,xi)),w); add(z,u,-w)
        d=dict(z)
        for p,v in s.items(): add(d,p,-v)
        out.append((xi,norm(s,L,n),norm(z,L,n),norm(d,L,n)))
    print('n=%d L=%d  ||y_i||='%(n,L),np.round(nu,6),' bound n(n+1)/(L-1)=%.4f'%(n*(n+1)/(L-1)))
    print('   max||sum xi y||=%.5f max||z||=%.5f max||z-sum||=%.5f'%(max(o[1] for o in out),max(o[2] for o in out),max(o[3] for o in out)))
test(1,4); test(2,16); test(2,8); test(3,8); test(3,12)
import math
print('N admissible: ceil(log2(4n^2)) / log(n+1):',[round(max(2,math.ceil(math.log2(4*n*n)))/math.log(n+1),3) for n in (1,2,3,5,10,100,10**4,10**8)])
