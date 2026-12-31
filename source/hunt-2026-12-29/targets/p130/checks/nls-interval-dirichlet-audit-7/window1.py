"""One number at a time: the interval in which all 154 inequalities of exponents.py stay true, if ONE of the numbers q, M, mu, g, s is changed and
every other number and every rounded decimal of the text is kept (so these windows are smaller than the windows of the method itself)."""
import re, sys
from fractions import Fraction as F
src=open('exponents.py').read()
cut=src.index('# asymptotic slopes nu=6')
end=src.index("chk('8.3', 's(0.02+0.03) = 0.005'")
end=src.index('\n',end)
src=src[:end]
src=src.replace('steps=4000','steps=60')
line=[l for l in src.split('\n') if l.startswith('q, M, mu, g, s =')][0]
base=dict(q=F(10)**8,M=F(10)**15,mu=F(1,1000),g=F(1,10**4),s=F(1,10))
def bad(**kw):
    v=dict(base); v.update(kw)
    code=src.replace(line,'q, M, mu, g, s = _Q, _M, _MU, _G, _S')
    ns=dict(_Q=v['q'],_M=v['M'],_MU=v['mu'],_G=v['g'],_S=v['s'])
    exec(code,ns)
    return [(r[0],r[1]) for r in ns['rows'] if not (r[2]>=0)]
print('base:',bad())
def edge(name,good,badv,it=28):
    lo,hi=F(good),F(badv)
    assert not bad(**{name:lo})
    b=bad(**{name:hi})
    if not b: return None,None
    for _ in range(it):
        mid=(lo+hi)/2
        b2=bad(**{name:mid})
        if b2: hi,b=mid,b2
        else: lo=mid
    return lo,b[:2]
for name,lo,hi in (('q',F(10)**7,F(10)**9),('M',F(10)**14,F(10)**17),('mu',F(1,10**5),F(1,50)),('g',F(1,10**9),F(1,100)),('s',F(1,1000),F(1,2))):
    a=edge(name,base[name],lo); b=edge(name,base[name],hi)
    print(name,': lower', None if a[0] is None else float(a[0]), a[1], '; upper', None if b[0] is None else float(b[0]), b[1])
