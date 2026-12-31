"""Machine check of the linear algebra of the exponents in 6.1, 6.4, 6.5 of NOTE-BEYOND-THE-ENERGY-EXPONENT.md, n = 4,5,6 (and 7).

All small exponents are measured in units of c_3 (homogeneous), eta -> 0.
Part A: symbolic identities (sympy, exact).
Part B: LP: under exactly the constraints that are available in 6.4 (Lemma 4.3(b),(c),(d), non-closing at r_a and r_b,
        monotonicity of M, (6.1), G_l(r_a) >= c_3/(9n)) maximise the defect of condition (3.10).
Part C: LP for 6.1: (6.2), (6.3), existence of l, k_0.
Part D: LP for Lemma 6.6: maximal value of q' y_m - c(r) in units of c_3 (gives C_6(n)).
"""
import sympy as sp, numpy as np, itertools
from scipy.optimize import linprog

print("=== Part A: symbolic")
for n in (4,5,6,7):
    eta, kc, vp, d1 = sp.symbols('eta kappa_c varpi d1', positive=True)   # d1 = n*delta_1*c_3
    q0 = sp.Rational(n-1, n-2); qp = q0 - eta**4; w = (1-eta)/(n-2)
    ms = [m for m in range(n) if m != 0]; i = 1   # l = 0, i = 1
    xa = sp.symbols('xa0:%d'%n); xb = sp.symbols('xb0:%d'%n); M = sp.symbols('M0:%d'%n); ca, kap = sp.symbols('c_a'), sp.symbols('k0:%d'%n)
    lam = {m: 2 - xb[m] for m in ms}; lam[i] = 2 - (xb[i] - vp)          # exponents of lambda_m
    gam = {m: qp for m in ms}; gam[i] = 2
    q_ = {m: -(qp-1)*M[m] for m in ms}; q_[i] = -M[i] + kc + 2*vp + (2-qp)*(2 - xb[i])
    p_ = {m: -w*sum(kap[j] for j in ms) + gam[m]*kap[m] - gam[m]*lam[m] for m in ms}
    mean = sp.expand(sum(p_[m] + q_[m] for m in ms)/(n-1))
    # coefficients of kappa_m
    ck = {m: sp.factor(mean.coeff(kap[m])) for m in ms}
    assert sp.simplify(ck[2] - (qp/(n-1) - w)) == 0 and sp.simplify(ck[i] - (sp.Rational(2, n-1) - w)) == 0
    assert sp.simplify((qp/(n-1) - w) - (eta/(n-2) - eta**4/(n-1))) == 0
    rest = sp.expand(mean - sum(ck[m]*kap[m] for m in ms))
    text = -2*qp + qp/(n-1)*sum(xb[m] for m in ms) - (qp-1)/(n-1)*sum(M[m] for m in ms if m != i) - M[i]/(n-1)
    err = sp.simplify(sp.expand(rest - text)); print("n",n,"kappa coeffs:",ck[2],";",ck[i]," error in the mean:",err)
    # condition (3.10): rest + 2 q0 <= w sum(x^b - x^a) + c_a   with x_i^a = xa_i + d1, x_i^b = xb_i - vp
    rhs = w*(sum(xb[m]-xa[m] for m in ms) - vp - d1) + ca
    defect = sp.expand(rest + 2*q0 - rhs)
    d0 = sp.expand(defect.subs(eta, 0))
    G = sum(xa[m] for m in ms) - (n-2)*ca
    want = G/sp.Integer(n-2) - sp.Rational(1,(n-1)*(n-2))*sum(M[m] for m in ms) - (2-q0)/(n-1)*M[i] + kc/(n-1) + (vp+d1)/(n-2)
    assert sp.simplify(d0 - want) == 0
    print("   eta=0 defect == G_l/(n-2) - sum M/((n-1)(n-2)) - (2-q0)/(n-1) M_il + kc/(n-1) + (varpi+n d1 c3)/(n-2):  OK")
    # conclusion (3.11)
    cb = sp.symbols('c_b'); concl = (cb - ca) - (w*(sum(xb[m]-xa[m] for m in ms) - vp - d1))
    Gb = sum(xb[m] for m in ms) - (n-2)*cb
    assert sp.simplify((concl.subs(eta,0))*(n-2) - (G - Gb + vp + d1)) == 0
    print("   (3.11) <=> G_l(b) - G_l(a) <= varpi + n delta_1 c_3 (eta=0): OK")

class LP:
    def __init__(s): s.idx={}; s.A=[]; s.b=[]; s.Ae=[]; s.be=[]; s.lo={}
    def v(s, k):
        if k not in s.idx: s.idx[k]=len(s.idx)
        return k
    def le(s, co, r): [s.v(k) for k in co]; s.A.append(co); s.b.append(r)
    def ge(s, co, r): s.le({k:-c for k,c in co.items()}, -r)
    def solve(s, obj, maximize=True):
        [s.v(k) for k in obj]; N=len(s.idx)
        def row(co):
            a=np.zeros(N)
            for k,c in co.items(): a[s.idx[k]]+=c
            return a
        c=row(obj); c=-c if maximize else c
        r=linprog(c, A_ub=np.array([row(a) for a in s.A]), b_ub=np.array(s.b), bounds=[(s.lo.get(k,None),None) for k in s.idx], method='highs')
        return r.status, (None if r.status else (-r.fun if maximize else r.fun)), r
def add(*ds):
    o={}
    for d in ds:
        for k,c in d.items(): o[k]=o.get(k,0)+c
    return o
def scal(a,d): return {k:a*c for k,c in d.items()}

def one_scale(P, n, t, d1, tight, nonclosing=True):
    """constraints at one chosen scale t (label)"""
    X = {('x',t,m):1.0 for m in range(n)}; c={('c',t):1.0}
    G = {l: add({('x',t,m):1.0 for m in range(n) if m!=l}, scal(-(n-2), c)) for l in range(n)}
    for m in range(n): P.ge({('x',t,m):1.0}, 0)
    P.ge(add(scal(n-1,c), scal(-1,X)), 0)                                   # 4.3(b)
    for l in range(n):
        for m in range(n):
            if m!=l: P.ge(add({('M',t,m,l):1.0}, scal(-1,G[l])), 0); P.ge({('M',t,m,l):1.0},0)   # 4.3(c)
    for m in tight: P.ge(add({('M',t,m,l):1.0 for l in range(n) if l!=m}, {('x',t,m):-1.0}), 0)   # 4.3(d)
    if nonclosing:
        for l in range(n): P.le(add({('M',t,m,l):1.0 for m in range(n) if m!=l}, scal(-(n-1),G[l])), d1)
    return G

print("=== Part B: LP for condition (3.10) in 6.4; J varies, delta_1 = 1/(Cbar J)")
for n in (4,5,6,7):
    q0=(n-1)/(n-2)
    for Cbar in (100*n*n,):
        res=[]
        for J in (n, 2*n, 4*n, 8*n, 16*n, 16*n*n, 64*n*n, 128*n*n, 256*n*n):
            d1=1/(Cbar*J); kc=4*n/J; vp=8*n*d1; worst=-1e9
            for tight in ((1,2),(1,0)):          # i=1 tight; the other index with C=1 is 2 or l=0
                P=LP(); Ga=one_scale(P,n,'a',d1,tight); Gb=one_scale(P,n,'b',d1,tight)
                for m in range(n):
                    for l in range(n):
                        if m!=l: P.ge({('M','b',m,l):1.0,('M','a',m,l):-1.0},0)
                # (6.1): c_a in [t, t+6 n d1], c_b in [t+1/J, t+1/J+6 n d1], t free in [0,1]
                P.ge({('t',):1.0},0); P.le({('t',):1.0},1)
                P.ge({('c','a'):1.0,('t',):-1.0},0); P.le({('c','a'):1.0,('t',):-1.0},6*n*d1)
                P.ge({('c','b'):1.0,('t',):-1.0},1/J); P.le({('c','b'):1.0,('t',):-1.0},1/J+6*n*d1)
                P.ge(Ga[0], 1/(9*n))
                obj=add(scal(1/(n-2),Ga[0]), scal(-1/((n-1)*(n-2)), {('M','a',m,0):1.0 for m in range(1,n)}), {('M','a',1,0):-(2-q0)/(n-1)})
                st,val,_=P.solve(obj); assert st==0
                worst=max(worst, val + kc/(n-1)+(vp+n*d1)/(n-2))
            res.append((J, "%.5f"%worst))
        print("n",n,"max defect of (3.10) (must be <0), by J:", res)

print("=== Part C: LP for 6.1/6.3")
for n in (4,5,6,7):
    J=256*n*n; Cbar=100*n*n; d1=1/(Cbar*J); out={}
    for tight in ((1,2),(1,0)):
        P=LP(); Ga=one_scale(P,n,'a',d1,tight); Gb=one_scale(P,n,'b',d1,tight)
        for m in range(n):
            for l in range(n):
                if m!=l: P.ge({('M','b',m,l):1.0,('M','a',m,l):-1.0},0)
        P.ge({('t',):1.0},0); P.le({('t',):1.0},1)
        P.ge({('c','a'):1.0,('t',):-1.0},0); P.le({('c','a'):1.0,('t',):-1.0},6*n*d1)
        P.ge({('c','b'):1.0,('t',):-1.0},1/J); P.le({('c','b'):1.0,('t',):-1.0},1/J+6*n*d1)
        for name,obj,bound in (
            ("G_l(b)-G_l(a) <= 2/J", add(Gb[0],scal(-1,Ga[0])), 2/J),
            ("G_l(a)-G_l(b) <= 2 d1", add(Ga[0],scal(-1,Gb[0])), 2*d1),
            ("M_ml(b)-M_ml(a) <= 3/J", {('M','b',1,0):1.0,('M','a',1,0):-1.0}, 3/J),
            ("M^a <= x^a + n d1", add({('M','a',1,l):1.0 for l in range(n) if l!=1},{('x','a',1):-1.0}), n*d1),
            ("M^b <= M^a + 3n/J", add({('M','b',1,l):1.0 for l in range(n) if l!=1},{('M','a',1,l):-1.0 for l in range(n) if l!=1}), 3*n/J),
            ("M^a <= 5n", {('M','a',1,l):1.0 for l in range(n) if l!=1}, 5*n),
            ("|sum G - c| <= 2n d1", add(add(*[Ga[l] for l in range(n)]),{('c','a'):-1.0}), 2*n*d1),
            ("|sum G - c| <= 2n d1 (-)", scal(-1,add(add(*[Ga[l] for l in range(n)]),{('c','a'):-1.0})), 2*n*d1),
            ("d <= 2 d1", add({('c','a'):n-1.0},{('x','a',m):-1.0 for m in range(n)}), 2*d1)):
            st,val,_=P.solve(obj); assert st==0,(name,st)
            out[name]=max(out.get(name,-1e9), val/bound)
    print("n",n,{k:round(v,4) for k,v in out.items()}, "(ratios, must be <= 1)")

print("=== Part D: Lemma 6.6")
for n in (4,5,6,7,10):
    q0=(n-1)/(n-2); best=-1e9
    # variables y_m (m=1..n-1), C=c(r), xs_m = x_m(r_*), cs = c(r_*); units of c_3; C in [0, 9/c_3]
    for c3 in (1e-2,1e-3,1e-4):
        P=LP()
        for m in range(1,n):
            P.ge({('xs',m):1.0},0); P.le({('xs',m):1.0},4*n); P.le({('y',m):1.0},9/c3); P.ge({('y',m):1.0,('C',):-1/q0},0)
        P.ge({('cs',):1.0},0); P.le({('cs',):1.0},4); P.ge({('C',):1.0},0); P.le({('C',):1.0},9/c3)
        P.ge(add({('C',):1.0,('cs',):-1.0},{('y',m):-1/(n-2) for m in range(1,n)},{('xs',m):1/(n-2) for m in range(1,n)}),0)   # (3.11)
        st,val,_=P.solve({('y',1):q0,('C',):-1.0}); assert st==0
        best=max(best,val)
    print("n",n,"max (q0 y_m - c(r))/c_3 =",round(best,4)," (finite and independent of c_3: C_6(n))")
    # closing condition => (3.10) without exceptional index: G_l/(n-2) <= sum M/((n-1)(n-2)) - margin,  margin = delta_1/((n-1)(n-2))
