import os
import sympy as sp
from sympy import Rational as Q
import importlib.util, sys, io, contextlib
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lemma7_exact.py')).read().split("run('bound')")[0]
exec(src)
e=(p-5)/(2*(p-1))
rows=region(e,'bound')
res=[]
for name,ex in rows:
    v0=sp.together(sp.simplify(sp.expand(ex).subs(q,0)))
    if v0==0: continue
    num,den=sp.fraction(v0)
    P=sp.Poly(sp.expand(num),p)
    if P.degree()==0: 
        continue
    rts=[r for r in sp.Poly(P,p).nroots(n=20) if abs(sp.im(r))<1e-12 and sp.re(r)>Q(21,4)]
    # smallest p >= 21/4 where sign changes from pos to neg
    rts=sorted([float(sp.re(r)) for r in rts])
    good=[r for r in rts if v0.subs(p,r+1e-6)<0]
    if good: res.append((good[0],name))
res.sort()
for r in res[:25]: print(r)
