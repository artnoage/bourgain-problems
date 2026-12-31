# scan of all scale inequalities (Section 3 and their uses in 7.1, 7.7, 8.1, 9) with exact rationals on a grid of lambda and i
from fractions import Fraction as F
s=F(1,10**5)
def sig(i): return s*(2-F(1,i+1))
def phi(x): return min(F(4,10)*x, F(11,30)+x/30, F(55,100))
def eta(i,lam,l): return l[i]*phi(lam/l[i])+sig(i)*min(lam,F(55,10)*l[i])
I=60; lam0=F(1)          # scale invariant: ell_0=lambda_0=1
l=[lam0*F(101,100)**i for i in range(I+2)]
def inner(i,lam): return lam<=F(46,10)*l[i]
def tau(i,lam): return F(106,100)*l[i]-2*eta(i,lam,l) if inner(i,lam) else F(0)
def ups(i,lam): return tau(i,lam)+2*eta(i,lam,l)
# grid: 1 .. 12, including all break points
pts=set(1+F(j,40) for j in range(0,441))
for i in range(0,I+2):
    for c in (F(1),F(101,100),F(46,10),F(55,10)):
        for e in (F(-1,10**6),F(0),F(1,10**6)): pts.add(c*l[i]+e)
pts=sorted(p for p in pts if p>=1)
mn={}
def upd(k,v):
    if k not in mn or v<mn[k]: mn[k]=v
for i in range(0,I):
    D=l[i+1]-l[i]
    for lam in pts:
        e=eta(i,lam,l); e1=eta(i+1,lam,l)
        upd('0.40002lam-eta',F(40002,100000)*lam-e); upd('0.5502l-eta',F(5502,10000)*l[i]-e); upd('eta monotone in i',e1-e)
        if i==0: upd('eta_0-0.4lam0',e-F(4,10))
        if inner(i,lam):
            upd('tau/l-0.0198',tau(i,lam)/l[i]-F(198,10000)); upd('tau_{i+1}-tau_i',tau(i+1,lam)-tau(i,lam))
        upd('ups/l-1.04',ups(i,lam)/l[i]-F(104,100)); upd('1.1004-ups/l',F(11004,10000)-ups(i,lam)/l[i])
        for i2 in (i+1,i+2,i+5,i+20,I):
            if i2<=I: upd('(ups_{i\'}-ups_i)/l_i-0.007',(ups(i2,lam)-ups(i,lam))/l[i]-F(7,1000))
        # Lemma 4.1 increments
        if lam>=l[i+1]: upd('6 legs: 6(eta_{i+1}-eta_i)-2.2D',6*(e1-e)-F(22,10)*D)
        if lam>=F(55,10)*l[i+1]: upd('4 legs: 4(...)-2.2D',4*(e1-e)-F(22,10)*D)
        upd('sigma part',(e1-e)-(sig(i+1)-sig(i))*min(lam,F(55,10)*l[i]))
        # new inner modes: exponent of sqrt(varsigma_{i+1})/R^(i)
        if inner(i+1,lam) and not inner(i,lam): upd('new inner: 1.06l_{i+1}-2eta_i (per l_i)',(F(106,100)*l[i+1]-2*e)/l[i])
        if not inner(i+1,lam): upd('outer ratio exponent/l_i',2*(e1-e)/l[i])
    # (3.4) slopes
    for a,b in zip(pts,pts[1:]):
        d=(b-2*eta(i,b,l))-(a-2*eta(i,a,l))
        upd('slope beta-0.1999',d/(b-a)-F(1999,10000)); upd('1-slope beta',1-d/(b-a))
    upd('beta/lam-0.1999',min((x-2*eta(i,x,l))/x for x in pts)-F(1999,10000))
for k,v in mn.items(): print(('OK  ' if v>=0 else 'FAIL'),k,float(v))
