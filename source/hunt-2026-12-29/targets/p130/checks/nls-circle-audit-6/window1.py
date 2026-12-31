# One-at-a-time windows: for which values of a single number do all inequalities of exponents.py (as written in the text, i.e. with its
# rounded decimals) remain true, if the other numbers keep their values?  Exact rational arithmetic, bisection on the end points.
from fractions import Fraction as F
import re,io,contextlib
src=open('exponents.py',encoding='utf-8').read()
def run(**kw):
    t=src
    for name,val in kw.items():
        pat={'q':r'^q\s*=.*$','M':r'^M\s*=.*$','mu':r'^mu\s*=.*$','g':r'^g\s*=.*$','s':r'^s\s*=.*$','kap':r'^kap\s*=.*$','ups':r'^ups\s*=.*$'}[name]
        t,n=re.subn(pat,f'{name} = F({val.numerator},{val.denominator})',t,count=1,flags=re.M); assert n==1
    ns={'__name__':'x'}
    with contextlib.redirect_stdout(io.StringIO()):
        try: exec(compile(t,'e','exec'),ns)
        except SystemExit: pass
    return [(r[0],r[1],r[2]) for r in ns['rows'] if not (r[2]>0 or (r[2]==0))]
base={'q':F(10)**8,'M':F(10)**15,'mu':F(1,1000),'g':F(1,10**4),'s':F(1,10),'kap':F(1,25),'ups':F(1,10**5)}
assert not run()
for p,b in base.items():
    out=[]
    for direction in (-1,1):
        fac=F(1)
        good=b; bad=None
        step=F(11,10) if direction>0 else F(10,11)
        x=b
        for _ in range(400):
            x=x*step
            if run(**{p:x}): bad=x; break
            good=x
        if bad is None: out.append(('no limit found up to',float(x),'')); continue
        for _ in range(18):
            mid=(good+bad)/2
            if run(**{p:mid}): bad=mid
            else: good=mid
        v=run(**{p:bad}); v.sort(key=lambda r:r[2])
        out.append((float(good),v[-1][0]+': '+v[-1][1],len(v)))
    print(f'{p:4s} value {float(b):.4g}: from {out[0][0]} [{out[0][1]}]  to {out[1][0]} [{out[1][1]}]')
