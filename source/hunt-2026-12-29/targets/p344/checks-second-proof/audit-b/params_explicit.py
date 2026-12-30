# Section 7: the choice of eta.  All error terms are written out explicitly (limit alpha -> infinity, i.e. without the terms C'/log alpha),
# and for given (n,q) the largest eta=2^-j is found for which (i) every exponent inequality used in Section 7 holds and
# (ii) the system {7.3(a), 7.3(c), 7.4, 7.6, not (7.13) for all l} is infeasible (linear program) for every set of far indices and every i.
import numpy as np, itertools
from scipy.optimize import linprog
def lp_infeasible(n,q,eta):
    c3=eta; eta0=eta; c9=eta**2; ep=eta**3; c8=eta**4; c0=eta**6
    ws=(1-eta0)/(n-1)
    pairs=[(m,l) for m in range(n) for l in range(n) if m!=l]
    nv=n+1+len(pairs)                       # x_m, c, M_ml   (all divided by c3)
    idx={p:n+1+j for j,p in enumerate(pairs)}
    for nf in range(0,n-1):
        for far in [tuple(range(nf))]:       # by symmetry the first nf indices are far
            for i in range(n):
                A=[];b=[]
                def add(row,rhs): A.append(row); b.append(rhs)      # row.x <= rhs
                r=np.zeros(nv); r[:n]=ws; r[n]=-1; add(r,ws*2*n*c0/c3)                       # 7.3(a)
                r=np.zeros(nv); r[:n]=ws; r[i]-=ws; r[n]=-1; add(r,ws*(2*n*c0/c3-1))          # 7.3(c)
                for m in range(n):
                    r=np.zeros(nv)
                    for l in range(n):
                        if l!=m: r[idx[(m,l)]]=-1
                    if m in far:                                                             # 7.6
                        r[:n]+=1; r[m]+=1; r[n]=-1/ws; add(r,((n-1)*ep+2*(n+1)*c0)/c3)
                    else: r[m]+=1; add(r,((n-1)*ep+2*c0)/c3)                                 # 7.4
                for l in range(n):                                                           # not (7.13)
                    r=np.zeros(nv); r[n]=(n-1)
                    for m in range(n):
                        if m!=l: r[m]-=q; r[idx[(m,l)]]+=q-1
                    add(r,(n-1)*c9/c3)
                bounds=[(-2*c8/c3,4*n*n)]*n+[(0,3)]+[(0,4*n*n+1)]*len(pairs)
                res=linprog(np.zeros(nv),A_ub=np.array(A),b_ub=np.array(b),bounds=bounds,method='highs')
                if res.status==0: return False
    return True
for n in (3,4,5,6):
    qc=(n-1)/(n-2)
    for frac in (0.1,0.5,0.9,0.99):
        q=1+frac*(qc-1); q1=(q+qc)/2; w=q1/(n-1)
        for j in range(1,60):
            eta=2.0**-j
            c3=eta; c9=eta**2; ep=eta**3; c8=eta**4; eI=eta**5; c0=eta**6; c1=eta**7
            ok=[2*q*c0>=c1,(q-1)*eI-2*q*c0>=c1,q*c8-eI>=c1,2*n*c0<c3,c3>=c1,6*(n-1)*c3+2*n*c0*2+2*n*c8<=4*n*n*c3,
                2*(q1-q)-w*4*n*n*(n-1)*c3-c9>0,eI<=c9/4,c1<c9/2-eI, 2-4*n*n*c3-c9>1]
            if all(ok) and lp_infeasible(n,q,eta): break
        print('n=%d q=%.4f (critical %.4f): eta = 2^-%d works'%(n,q,qc,j))
