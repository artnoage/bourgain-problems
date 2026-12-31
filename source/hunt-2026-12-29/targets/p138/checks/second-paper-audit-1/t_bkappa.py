# coefficient of I_n^2 in the paper's polynomial for (1/2pi) int |u|^{2r}, k=0 part, as a function of kappa, for small N (construction of Lemma 3.1, exact)
import sympy as sp, itertools, math
from sympy.utilities.iterables import partitions
def et_in_power(t,s):   # e_t as polynomial in s_1..s_t by Newton: sum e_t z^t = exp(sum (-1)^{j-1} s_j z^j/j)
    if t==0: return sp.Integer(1)
    e=[sp.Integer(1)]
    for q in range(1,t+1):
        e.append(sp.expand(sum((-1)**(j-1)*e[q-j]*s[j] for j in range(1,q+1))/q))
    return e[t]
def poly(r,N):
    L=2*N+1; I=sp.symbols('I0:%d'%L); kap=sp.Symbol('kappa'); tot=0
    # k=0: alpha=beta=m; m° has entries 0 or >=2; S has t elements outside W
    def rec(j,left):
        if j==L: yield (); return
        for v in [0]+list(range(2,left+1)):
            for rest in rec(j+1,left-v): yield (v,)+rest
    for mo in rec(0,r):
        t=r-sum(mo)
        if t<0: continue
        W=[j for j in range(L) if mo[j]>0]; out=[j for j in range(L) if mo[j]==0]
        if t>len(out): continue      # "do not occur"
        c=sp.Integer(math.factorial(r))**2
        for v in mo: c/=sp.Integer(math.factorial(v))**2
        s=[None]+[ (kap-sum(I[j] for j in W)) if q==1 else sum(I[j]**q for j in out) for q in range(1,t+1)]
        term=c*et_in_power(t,s)
        for j in W: term*=I[j]**mo[j]
        tot+=sp.expand(term)
    tot=sp.Poly(sp.expand(tot),*I)
    d=lambda mon: tot.coeff_monomial(mon)
    return [sp.factor(d(I[j]**2)) for j in range(L)], [d(I[j]) for j in range(L)]
for r in (2,3,4):
    for N in (1,2,3):
        a,b=poly(r,N); print('r=%d N=%d: coefficient of I_n^2: %s ; linear terms %s'%(r,N,sorted(set(map(str,a))),sorted(set(map(str,b)))),flush=True)
