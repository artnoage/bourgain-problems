"""AST scan of the three programs: float constants, calls of float/math/numpy, and an instrumented run of verify_sp2_second.py in which every '/' is checked
(TypeError if an operand is a float or if both operands are int)."""
import ast,sys
D='../spectral-property-2d/'
for f in ('verify_sp2.py','verify_sp2_second.py','verify_unique.py'):
    t=ast.parse(open(D+f).read())
    fl=[(n.lineno,n.value) for n in ast.walk(t) if isinstance(n,ast.Constant) and isinstance(n.value,(float,complex))]
    names=sorted({n.id for n in ast.walk(t) if isinstance(n,ast.Name) and n.id in('float','round','complex','math','numpy','np','mpmath','eval','exec')})
    imps=[ast.unparse(n) for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))]
    asserts=[n.lineno for n in ast.walk(t) if isinstance(n,ast.Assert)]
    exc=[(n.lineno,ast.unparse(n.type) if n.type else None) for n in ast.walk(t) if isinstance(n,ast.ExceptHandler)]
    timeuse=[(n.lineno,ast.unparse(n)) for n in ast.walk(t) if isinstance(n,ast.Attribute) and ast.unparse(n).startswith('time.')]
    print(f,'float constants:',fl,'| names:',names,'| imports:',imps,'| asserts:',asserts,'| except:',exc,'| time:',timeuse)
class T(ast.NodeTransformer):
    def visit_BinOp(self,n):
        self.generic_visit(n)
        if isinstance(n.op,ast.Div):
            return ast.copy_location(ast.Call(ast.Name('_div',ast.Load()),[n.left,n.right],[]),n)
        return n
    def visit_AugAssign(self,n):
        self.generic_visit(n)
        assert not isinstance(n.op,ast.Div)
        return n
cnt=[0]
def _div(a,b):
    if isinstance(a,float) or isinstance(b,float) or (isinstance(a,int) and isinstance(b,int)):
        raise TypeError(f'true division {type(a)} {type(b)}')
    cnt[0]+=1
    return a/b
t=ast.fix_missing_locations(T().visit(ast.parse(open(D+'verify_sp2_second.py').read())))
g={'__name__':'prog','_div':_div}
exec(compile(t,'second','exec'),g)
rc=g['main']()
print('exit',rc,'divisions',cnt[0])
