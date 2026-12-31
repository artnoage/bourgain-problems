# explicit rational function of G for one octuple (sympy)
import sympy as sp
from check_order8 import tools
a,b,c=sp.symbols('a b c',positive=True)   # G = [[a,b],[b,c]]
class S:
    # rational functions with cancellation
    def __init__(s,x): s.x=sp.cancel(sp.sympify(x))
    def __add__(s,o): return S(s.x+o.x)
    def __sub__(s,o): return S(s.x-o.x)
    def __mul__(s,o): return S(s.x*(o.x if isinstance(o,S) else sp.Rational(o)))
    def __truediv__(s,o): return S(s.x/(o.x if isinstance(o,S) else sp.Rational(o)))
    def __eq__(s,o): return sp.simplify(s.x-o.x)==0
    def __ne__(s,o): return not s==o
G=[[S(a),S(b)],[S(b),S(c)]]
om,p4,p0,br=tools(G,S(0),S(1))
n=((0,0),(0,2),(1,1),(1,1)); m=((0,1),(0,1),(1,0),(1,2))
A=br(br(p4,2),3)(n,m); B=br(br(p0,2),3)(n,m)
f=sp.factor(sp.together((A/3+B/6).x))
print('coefficient (symmetrized, lambda=1):',f)
print('check at a=1,b=1/3,c=5/2:',f.subs({a:1,b:sp.Rational(1,3),c:sp.Rational(5,2)}))
