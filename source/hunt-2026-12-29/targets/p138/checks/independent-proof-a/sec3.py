# Exact rational check of Section 3 (homogeneous in lambda_0, so lambda_0 = 1 here).
from fractions import Fraction as F
import itertools
sst = F(1, 10**5)
def ell(i): return F(101, 100)**i if i >= 0 else F(1)
L = [ell(i) for i in range(0, 900)]
def sig(i): return sst*(2-F(1, i+1))
def phi(x): return min(F(4,10)*x, F(11,30)+x/30, F(55,100))
assert F(4,10)*1 == F(11,30)+F(1,30) and F(11,30)+F(55,10)/30 == F(55,100) and phi(F(46,10)) == F(52,100)
def eta(i, lam): return L[i]*phi(lam/L[i]) + sig(i)*min(lam, F(55,10)*L[i])
def inner(i, lam): return lam <= F(46,10)*L[i]
# one-sided evaluation: side = 0 at the point itself, side=+1 limit from the right (outer branch at lam=4.6 l)
def tau(i, lam, side=0):
    inn = lam < F(46,10)*L[i] or (lam == F(46,10)*L[i] and side == 0)
    return F(106,100)*L[i]-2*eta(i, lam) if inn else F(0)
def ups(i, lam, side=0): return tau(i, lam, side)+2*eta(i, lam)
def is_inner(i, lam, side): return lam < F(46,10)*L[i] or (lam == F(46,10)*L[i] and side == 0)

I = list(range(0, 60))+[80, 100, 150, 200, 300, 500, 800]
def brk(*idx):
    s = {F(1)}
    for i in idx:
        for c in (F(1), F(46,10), F(55,10)):
            s.add(c*L[i])
    s.add(100*max(s)); s.add(10**6*max(s))
    return sorted(x for x in s if x >= 1)

ok = {k: True for k in ("3.1a","3.1b","3.1c","3.1mon","3.2a","3.2b","3.2c","3.3a","3.3b","3.3c","3.3d","3.4a","3.4b","3.4c")}
mins = {}
def upd(name, val):
    mins[name] = min(mins.get(name, val), val)
for i in I:
    li = L[i]
    B = brk(i)
    for lam in B:
        e = eta(i, lam)
        ok["3.1a"] &= e <= F(40002,100000)*lam
        ok["3.1b"] &= e <= F(5502,10000)*li
        if i == 0: ok["3.1c"] &= e >= F(4,10)
        for side in (0, 1):
            if is_inner(i, lam, side):
                ok["3.2a"] &= tau(i, lam, side) >= F(198,10000)*li
                upd("tau/l", tau(i, lam, side)/li)
            u = ups(i, lam, side)
            ok["3.3a"] &= F(104,100)*li <= u <= F(11004,10000)*li
            upd("ups/l", u/li); upd("-ups/l", -u/li)
        ok["3.4a"] &= lam-2*e >= F(1999,10000)*lam
    for a, b in zip(B, B[1:]):          # slopes of beta_i on every linear piece
        s = (b-2*eta(i,b)-(a-2*eta(i,a)))/(b-a)
        ok["3.4b"] &= F(1999,10000) <= s <= 1
        upd("beta slope", s)
    # i -> i+1
    B = brk(i, i+1)
    for lam in B:
        ok["3.1mon"] &= eta(i+1, lam) >= eta(i, lam)
        if inner(i, lam):
            ok["3.2b"] &= tau(i+1, lam) >= tau(i, lam)
            lhs = 2*(eta(i+1,lam)-eta(i,lam)); D = L[i+1]-L[i]
            ok["3.2c"] &= lhs <= F(22,30)*D+sst*lam <= F(74,100)*D
    for j in [i+1, i+2, i+3, i+5, i+10, i+30, i+90]:
        if j >= len(L): continue
        for lam in brk(i, j):
            for side in (0, 1):
                d = ups(j, lam, side)-ups(i, lam, side)
                ok["3.3b"] &= d >= F(7,1000)*li
                upd("ups diff/l", d/li)
                # third case displayed in the text: outer at i, inner at j
                if not is_inner(i, lam, side) and is_inner(j, lam, side):
                    ok["3.3c"] &= 2*eta(i,lam) <= F(22,30)*li+F(92,300)*L[j]+F(3,10000)*li
    ok["3.3d"] &= 2*F(104,100)*li-F(16,10) >= F(4,10)      # X^(i') <= e^{-0.4 l0} X^(-1)
print(ok, all(ok.values()))
print({k: float(v) for k, v in mins.items()})
# numerical constants used later
c = {}
c["-4.4+2.06+2.201"] = F(-44,10)+F(206,100)+F(2201,1000)
c["-4.4-0.13 vs -4.4*1.01"] = (F(-44,10)-F(13,100)) - F(-44,10)*F(101,100)
c["-4.53+0.08+4.444"] = F(-453,100)+F(8,100)+F(4444,1000)
c["-4.53+2*2.2008"] = F(-453,100)+2*F(22008,10000)
c["-4.53+2.2008+2.32"] = F(-453,100)+F(22008,10000)+F(232,100)
c["-2.32+2.12"] = F(-232,100)+F(212,100)
c["2.02+0.006-2.06"] = F(202,100)+F(6,1000)-F(206,100)
c["2.201-2.339"] = F(2201,1000)-F(2339,1000)
c["-2.34+2.12"] = F(-234,100)+F(212,100)
c["-4.7+3.2"] = F(-47,10)+F(32,10)
c["0.0275 = 5.5*0.005"] = F(55,10)*F(5,1000)-F(275,10000)
c["-1.06*1.01+2 eta(4.646)"] = -F(106,100)*F(101,100)+2*(F(11,30)+F(4646,1000)/30)+2*2*sst*F(4646,1000)
print({k: (str(v), float(v)) for k, v in c.items()})
