# Exact coefficients of the resonant terms of order six (part b^2 and part f2), periodic problem and odd functions.
# H = sum n^2|u_n|^2 + (b/2) avg|u|^4 + (f2/3) avg|u|^6 ,  {u_n, ubar_n} = -i ;  Z_6 = [ (1/2){P4nr,F} + P_6 ]_{D=0},  {H_2,F} = -P4nr.
# (A) coefficient of a sextic monomial u_i u_j u_k ubar_p ubar_q ubar_r in the periodic problem, part b^2 and part f2 (exact rational numbers).
# (B) restriction to odd functions u_{-n} = -u_n : coefficient of |u_1|^2 u_a u_b ubar_c ubar_d.
from fractions import Fraction as Fr
from itertools import permutations, product
from collections import Counter
def mult(c):                      # number of orderings of a multiset
    from math import factorial as f
    r=f(sum(c.values()))
    for v in c.values(): r//=f(v)
    return r
def p4(us,vs):                    # coefficient of the monomial u^us ubar^vs in (1/2) avg|u|^4 (b=1), momentum assumed
    return Fr(1,2)*mult(Counter(us))*mult(Counter(vs))
def p6(us,vs): return Fr(1,3)*mult(Counter(us))*mult(Counter(vs))
sq=lambda L: sum(x*x for x in L)
def z6_b2(us,vs):                 # b^2-part of the coefficient of u^us ubar^vs (|us|=|vs|=3, D=0) in (1/2){P4nr,F}
    # {G,F} = -i sum_n (dG/du_n dF/dubar_n - dG/dubar_n dF/du_n);  F monomial coefficient: P4nr has D=sq(us)-sq(vs);
    # {H_2, u^us ubar^vs} = -i(-1)... fixed by the convention i u' = dH/dubar : du/dt={u,H}; {H_2, X} = i D X  ->  F = -P4nr/(iD) = i P4nr/D
    us=Counter(us); vs=Counter(vs); tot=Fr(0)
    # G = u_n * (one u) * ubar ubar-type factors:  split us = {x} + {y,z}, vs = {p,q}+{r}: contraction n
    seen=set()
    U=sorted(us.elements()); V=sorted(vs.elements())
    # G contains u_n (contracted) , one u from U, two ubar from V ;  F contains ubar_n (contracted), two u from U, one ubar from V
    for i in range(3):
        for j in range(3):
            g_u=U[i]; f_v=V[j]
            g_v=[V[t] for t in range(3) if t!=j]; f_u=[U[t] for t in range(3) if t!=i]
            key=(g_u,f_v)
            if key in seen: continue
            seen.add(key)
            n=sum(g_v)-g_u
            if n+f_v!=sum(f_u): continue
            Gu=[n,g_u]; Gv=g_v; Fu=f_u; Fv=[n,f_v]
            DG=sq(Gu)-sq(Gv); DF=sq(Fu)-sq(Fv)
            assert DG+DF==0
            if DF==0: continue
            cG=p4(Gu,Gv)*Counter(Gu)[n]      # dG/du_n
            cF=p4(Fu,Fv)*Counter(Fv)[n]      # dF/dubar_n (without i/D)
            # term1: G has u_n, F has ubar_n: -i * cG * (i/DF) cF = cG cF/DF
            tot+=cG*cF/DF
            # term2: roles exchanged: F has u_n, G has ubar_n : +i * (dG/dubar_n)(dF/du_n) ; G'=(Fu,Fv), F'=(Gu,Gv)
            tot+=-(cF*cG)/DG
    return tot/2
# test of the convention on the periodic problem: resonant sextic monomials must cancel (integrability)
def res6(N):
    out=[]
    R=range(-N,N+1)
    from itertools import combinations_with_replacement as cwr
    byk={}
    for t in cwr(R,3): byk.setdefault((sum(t),sq(t)),[]).append(t)
    for v in byk.values():
        for i in range(len(v)):
            for j in range(len(v)):
                if i!=j: out.append((v[i],v[j]))
    return out
L=res6(7); bad=[x for x in L if z6_b2(*x)!=0 and Counter(x[0])!=Counter(x[1])]
print('periodic: nontrivial resonant sextic monomials with |n|<=7:',len(L),' with nonzero b^2-coefficient:',len(bad))
print('   (0 = integrability of the cubic equation; the f2-part is 1/3*mult*mult, e.g.',p6((1,2,11),(-1,5,10)),')')
def quad(q): return ((3*q+1)//2,(q-3)//2,(3*q-1)//2,(q+3)//2)      # a,b,c,d ; q odd
for q in (5,7,9,11,21,101):
    a,b_,c,d=quad(q); assert a*a+b_*b_==c*c+d*d and a+b_==c+d-2
    tot_b2=Fr(0); tot_f=Fr(0); pats=0
    seen=Counter()
    # all monomials of the periodic problem which become  u_1 ubar_1 u_a u_b ubar_c ubar_d  (times a sign) on odd functions
    mons=Counter()
    for s in product((1,-1),repeat=6):
        us=tuple(sorted((s[0]*1,s[1]*a,s[2]*b_))); vs=tuple(sorted((s[3]*1,s[4]*c,s[5]*d)))
        if sum(us)==sum(vs): mons[(us,vs)]=s[0]*s[1]*s[2]*s[3]*s[4]*s[5]
    for (us,vs),sg in mons.items():
        tot_b2+=sg*z6_b2(us,vs); tot_f+=sg*p6(us,vs)
    print('quadruple a,b;c,d =',(a,b_,c,d),' periodic monomials:',len(mons),'  coefficient in Z_6 on odd functions: b^2 *',tot_b2,' + f2 *',tot_f)
