# comparison of the bounds of check_sign.py with the integers printed in Jin's Appendix A.2
import re, importlib.util, sys
from fractions import Fraction as Fr
src=open('check_sign.py').read()
def run(code):
    ns={'__name__':'x'}; exec(compile(code,'cs','exec'),ns)
    pi=ns['pi_interval'](); k,n=Fr(2,25),32
    rows=[ns['bounds'](ns['I'](Fr(i,n),Fr(i+1,n)),pi,k) for i in range(n)]
    f=[min(c) for c in zip(*[r[0] for r in rows])]; C=[min(c) for c in zip(*[r[1] for r in rows])]
    return f+C
jin=[3000709,436800,1161580,1270399,1842508,2267660,276305,442908,465296,279102,347197]
a=run(src)
assert 'dz = 2 * pi - 6, sigma * Fr(1, 2), 6 * pi - Fr(56, 3)' in src
src2=src.replace('dz = 2 * pi - 6, sigma * Fr(1, 2), 6 * pi - Fr(56, 3)','dz = 2 * pi - 6, sigma * Fr(1, 2), (8 * pi - Fr(74, 3)) - (2 * pi - 6)')
b=run(src2)
print('paper form :',[int(x*10**6) for x in a])
print('second form:',[int(x*10**6) for x in b])
print('Jin        :',jin)
print('max diff paper-Jin', max(abs(float(x)-y/1e6) for x,y in zip(a,jin)))
