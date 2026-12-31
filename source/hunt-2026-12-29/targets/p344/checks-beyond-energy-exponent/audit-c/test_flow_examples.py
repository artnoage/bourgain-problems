"""Consistency of the flow inequalities of 6.4 and 6.5 with TRUE examples.

The flow argument of 6.4 can be written for a general energy exponent Q (E <= alpha^{2Q} |U'|) and a general exponent q'
for which (H) holds (true for all q' < (n+1)/(n-1) by Bourgain-Demeter, up to alpha^eps).  It then says

   (C10)  2Q-2q' + q'/(n-1) X_l(b) - (q'-1)/(n-1) sum_{m!=l,i} M_ml(a) - M_il(a)/(n-1) + kc/(n-1)
              <  (X_l(b)-X_l(a))/(n-2) + c(a)
     ==>  G_l(b) <= G_l(a),        kc = crowding exponent = M_i^b - M_i^a.

and without pruning the same with (q'-1)/(n-1) sum_{m != l} M_ml(a) and no kc.
Family B: all n waves focused at one point, label sets of product type with arbitrary branching:
   c(r) = n rho(r),  x_m = sum_{l'} M_{ml'},  0 <= M(b)-M(a) <= rho_b-rho_a,  M(a) <= rho_a,
   E/|U| = s^{-(n+1)},  x_m(s) = 2.
If the implication failed for such an example, the lemma would be false.  LP: maximise G_l(b)-G_l(a) under (C10).
"""
import numpy as np
from scipy.optimize import linprog

def run(n, qp, pruned=True):
    # variables: ra, rb, rs, Ma[m][l'], Mb[m][l'], Ms[m][l'] (m != l'), index l = 0, i = 1
    l, i = 0, 1
    idx = {}; k = 0
    for name in ('ra','rb','rs'): idx[name] = k; k += 1
    for lab in ('a','b','s'):
        for m in range(n):
            for j in range(n):
                if j != m: idx[(lab,m,j)] = k; k += 1
    nv = k
    A, b = [], []
    def le(co, rhs):
        row = np.zeros(nv)
        for key, c in co.items(): row[idx[key]] += c
        A.append(row); b.append(rhs)
    Aeq, beq = [], []
    def eq(co, rhs):
        row = np.zeros(nv)
        for key, c in co.items(): row[idx[key]] += c
        Aeq.append(row); beq.append(rhs)
    le({'ra':1,'rb':-1},0); le({'rb':1,'rs':-1},0)
    for m in range(n):
        for j in range(n):
            if j == m: continue
            le({('a',m,j):1,'ra':-1},0)
            le({('a',m,j):1,('b',m,j):-1},0); le({('b',m,j):1,('a',m,j):-1,'rb':-1,'ra':1},0)
            le({('b',m,j):1,('s',m,j):-1},0); le({('s',m,j):1,('b',m,j):-1,'rs':-1,'rb':1},0)
        eq({('s',m,j):1 for j in range(n) if j != m}, 2.0)
    # 2Q = (n+1) rs
    co = {'rs': (n+1.0)}
    def add(key, c): co[key] = co.get(key, 0) + c
    for m in range(n):
        if m == l: continue
        for j in range(n):
            if j == m: continue
            add(('b',m,j), qp/(n-1) - 1/(n-2)); add(('a',m,j), 1/(n-2))
    for m in range(n):
        if m == l: continue
        if m == i and pruned: add(('a',m,l), -1/(n-1))
        else: add(('a',m,l), -(qp-1)/(n-1))
    if pruned:
        for j in range(n):
            if j != i: add(('b',i,j), 1/(n-1)); add(('a',i,j), -1/(n-1))
    add('ra', -n)
    le(co, 2*qp)
    # objective: maximise X_l(b)-X_l(a) - (n-2) n (rb-ra)
    c = np.zeros(nv)
    for m in range(n):
        if m == l: continue
        for j in range(n):
            if j != m: c[idx[('b',m,j)]] -= 1; c[idx[('a',m,j)]] += 1
    c[idx['rb']] += n*(n-2); c[idx['ra']] -= n*(n-2)
    r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0,None)]*nv, method='highs')
    return r

for n in (4,5,6,7):
    qc = (n+1)/(n-1); q0 = (n-1)/(n-2)
    for pr in (True, False):
        out = []
        for qp in np.linspace(1.0, qc-1e-6, 9):
            r = run(n, qp, pr)
            out.append((round(qp,4), r.status, None if r.status else round(-r.fun,6)))
        print("n",n,"pruned" if pr else "unpruned", "q0=%.4f qc=%.4f"%(q0,qc), out)
