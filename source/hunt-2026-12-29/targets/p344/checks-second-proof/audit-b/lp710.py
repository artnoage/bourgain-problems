# Linear programs for Lemma 7.8, Lemma 7.10, (7.12), n = 3,4,5,6 and several q around (n-1)/(n-2)
import numpy as np, itertools
from scipy.optimize import linprog
from fractions import Fraction as F

def lp710(n,q,far,i):
    """variables: c, x_1..x_n, M_ml (l!=m), t.   c_3 = 1.
       minimise the error t >= 0 such that all inequalities of Lemma 7.10's contradiction hypothesis hold up to t"""
    pairs=[(m,l) for m in range(n) for l in range(n) if l!=m]
    nv=1+n+len(pairs)+1
    ic=0; ix=lambda m:1+m; iM={p:1+n+k for k,p in enumerate(pairs)}; it=nv-1
    A=[];b=[]
    def le(coef,rhs):
        row=np.zeros(nv)
        for k,v in coef: row[k]+=v
        A.append(row); b.append(rhs)
    d=[(ic,n-1)]+[(ix(m),-1) for m in range(n)]   # d = (n-1)c - X
    neg=lambda L:[(k,-v) for k,v in L]
    le(neg(d)+[(it,-1)],0)                         # d >= -t
    for m in range(n): le([(ix(m),-1),(it,-1)],0)  # x_m >= -t
    le([(ic,-1),(it,-1)],0)                        # c >= -t
    # Lemma 7.3(c) in the sharper form from its proof: d >= 1 - x_i - t
    le(neg(d)+[(ix(i),-1),(it,-1)],-1)
    # Lemmas 7.4, 7.6
    for m in range(n):
        co=[(ix(m),1),(it,-1)]+[(iM[(m,l)],-1) for l in range(n) if l!=m]
        if m in far: co+=neg(d)
        le(co,0)
    # (7.13) false for all l:  (q-1) sum_{m!=l} M_ml <= q X_l - (n-1) c + t
    for l in range(n):
        co=[(iM[(m,l)],q-1) for m in range(n) if m!=l]+[(ix(m),-q) for m in range(n) if m!=l]+[(ic,n-1),(it,-1)]
        le(co,0)
    c=np.zeros(nv); c[it]=1
    bounds=[(None,None)]*(1+n)+[(0,None)]*len(pairs)+[(0,None)]
    r=linprog(c,A_ub=np.array(A),b_ub=np.array(b),bounds=bounds,method='highs')
    return r

for n in (3,4,5,6):
    qc=F(n-1,n-2)
    print('n=',n,'critical q=',qc)
    for dq in (F(-1,4)*(qc-1)*4*F(3,4),F(-1,10)*1,F(-1,100),F(-1,1000),F(0),F(1,1000),F(1,100),F(1,10)):
        q=qc+dq
        if q<=1: continue
        best=None
        for nf in range(0,n-1):
            for far in itertools.combinations(range(n),nf):
                for i in range(n):
                    r=lp710(n,float(q),set(far),i)
                    if best is None or r.fun<best[0]-1e-12: best=(r.fun,far,i,r.x)
        A1=float((n-1)-q*(n-2)); A2=float(n-(q-1)*(n-2))
        print(f'   q={float(q):.4f}  brackets: {A1:.4f},{A2:.4f}   min error t* = {best[0]:.6f}  far={best[1]} i={best[2]}')
        if dq==F(1,1000): print('        solution c,x:',np.round(best[3][:1+n],4),' M:',np.round(best[3][1+n:-1],4))
