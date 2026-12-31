"""Does the bound of the family (1,48),(0,9), eps=1 stay bounded if sigma is chosen by a linear programme?"""
import numpy as np
import t1_induction_cyclic as t1, t2_induction_real as t2
from scipy.optimize import linprog
def lp_sigma(absT, N, m):
    # minimise s subject to |T| x <= s, sum x = 2m+3; a vertex has at most m+2 fractional coordinates
    c = np.zeros(N+1); c[-1] = 1
    A = np.hstack([absT, -np.ones((m,1))])
    res = linprog(c, A_ub=A, b_ub=np.zeros(m), A_eq=np.hstack([np.ones((1,N)), [[0]]]), b_eq=[2*m+3],
                  bounds=[(0,1)]*N+[(0,None)], method='highs-ds')
    x = res.x[:-1]; ones = np.where(x > 1-1e-9)[0]
    return ones[:m] if len(ones) >= m else None
orig = t1.greedy_sigma
def run(N, fam, eps, fq):
    log=[]
    V,U = t2.buildR(N,eps,fam,fq,log)
    e = log[-1]
    print(N, 'bound %.2f'%(t1.opnorm(U)*t1.opnorm(V)), {k:(round(float(v),3)) for k,v in e.items()}, flush=True)
fam=[(1,48),(46,48),(0,9),(8,9)]
print('greedy'); 
for N in [144,288,576,1152,2304]: run(N,fam,1,7)
src = open('t1_induction_cyclic.py').read()
# second choice of sigma
def cancel_lp(P,VB,UB,log):
    N,m = VB.shape
    T = UB@P/ t1.opnorm(UB@P)
    s = lp_sigma(np.abs(T),N,m)
    t1.greedy_sigma = lambda P_, m_: s
    out = CAN(P,VB,UB,log)
    t1.greedy_sigma = orig
    return out
CAN = t1.cancel
t2.cancel = cancel_lp
print('linear programme')
for N in [144,288,576,1152,2304]: run(N,fam,1,7)
