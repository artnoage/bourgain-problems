# LP check of Lemma 7.8: (7.13) => for every (y_m) and every phi <= log_alpha G(...) there is m with
#   phi + q y_m - (q-1) M_ml <= 2 q1 - w X_l + c - c9 .
# maximise the margin t with which the claim fails simultaneously for all m != l. Must be <= 0.
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F
def lp(n,q,w):
    q1=(n-1)*w; k0=1-q/q1
    N=n-1
    # vars: phi, y_1..y_N, x_1..x_N, M_1..M_N, c, t ; c9 := 0 is the worst normalisation (homogeneous part), keep c9 as variable>=0
    ip=0; iy=lambda m:1+m; ix=lambda m:1+N+m; iM=lambda m:1+2*N+m; ic=1+3*N; ic9=ic+1; it=ic+2; nv=ic+3
    A=[];b=[]
    def le(co,rhs):
        r=np.zeros(nv)
        for k,v in co: r[k]+=v
        A.append(r); b.append(rhs)
    # phi <= 2q1 - w Y
    le([(ip,1)]+[(iy(m),w) for m in range(N)],2*q1)
    # phi <= k0 (2q1 - w X) + q/q1 (2q1 - wY)
    le([(ip,1)]+[(ix(m),k0*w) for m in range(N)]+[(iy(m),q/q1*w) for m in range(N)],2*q1)
    # (7.13): (q-1) sum M >= q X - N c + N c9
    le([(iM(m),-(q-1)) for m in range(N)]+[(ix(m),q) for m in range(N)]+[(ic,-N),(ic9,N)],0)
    # negation for every m
    for m in range(N):
        # phi + q y_m - (q-1)M_m >= 2q1 - wX + c - c9 + t
        le([(ip,-1),(iy(m),-q),(iM(m),(q-1)),(ic,1),(ic9,-1),(it,1)]+[(ix(j),-w) for j in range(N)],-2*q1)
    cst=np.zeros(nv); cst[it]=-1
    B=50
    bounds=[(-1000,1000)]+[(-B,B)]*(3*N)+[(-B,B),(0,B),(None,None)]
    r=linprog(cst,A_ub=np.array(A),b_ub=np.array(b),bounds=bounds,method='highs')
    return -r.fun
for n in (3,4,5,6):
    qc=F(n-1,n-2)
    for q in (1+(qc-1)/4,1+(qc-1)/2,1+(qc-1)*F(9,10),1+(qc-1)*F(99,100)):
        wmin=q/(n-1); wmax=F(1,n-2)
        for th in (F(1,10),F(1,2),F(9,10)):
            w=wmin+(wmax-wmin)*th
            print(n,float(q),'w=',round(float(w),4),'(n-2)w=',round(float((n-2)*w),4),'q1=',round(float((n-1)*w),4),' max failure margin t =',round(lp(n,float(q),float(w)),9))
