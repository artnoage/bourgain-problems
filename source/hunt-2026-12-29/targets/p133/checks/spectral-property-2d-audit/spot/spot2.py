"""Spot check (not a proof) of the second program: its polynomials against an independent 90-digit Taylor solution.
 1. |B Vt - G| <= eps_V, |g - g~| <= eps_g at random points of every step (function tables);
 2. y''+(m/r)y' - Vt y <= 0 for all supersolutions at random points, C^1 matching at the grid points;
 3. |-(chi''+(m/r)chi') + Vt chi - g| <= e1/2^F for the functions chi (function particular), and int r^m g chi compared with quadrature;
 4. Lemma 12 at random r >= 24."""
import sys, random
sys.path.insert(0, '../run0')
import mpmath as mp
import verify_sp2_second as v
from fractions import Fraction as Fr
mp.mp.dps = 90
random.seed(7)
beta = (mp.mpf(v.M0)+mp.mpf(1)/2)/mp.mpf(10)**50
seg = []
r, a0, a1, h = mp.mpf(0), beta, mp.mpf(0), mp.mpf(1)/16
while r < 40:
    a, sq, F = [a0, a1], [], []
    for n in range(78):
        sq.append(mp.fsum(a[i]*a[n-i] for i in range(n+1)))
        F.append(a[n]-mp.fsum(a[i]*sq[n-i] for i in range(n+1)))
        a.append(F[n]/((n+2)**2) if r == 0 else (r*F[n]+(F[n-1] if n else 0)-(n+1)**2*a[n+1])/(r*(n+1)*(n+2)))
    seg.append(a)
    a0, a1 = mp.polyval(a[::-1], h), mp.polyval([k*a[k] for k in range(len(a)-1, 0, -1)], h)
    r += h
def Q(x):
    k = int(x*16); a, t = seg[k], x-mp.mpf(k)/16
    return mp.polyval(a[::-1], t), mp.polyval([k*a[k] for k in range(len(a)-1, 0, -1)], t)
dl = mp.mpf(v.A_)/v.B_
def Vt(k, x):
    q, d = Q(x); return (k*q*x*d-dl*mp.exp(-x))/(1-dl)
def g_(name, x):
    q, d = Q(x); return q if name == "gA" else 27*q+34*x*d+7*x*x*(q-q**3)
tab, q24, em, ep = v.tables()
one = mp.mpf(2)**v.F
P = lambda c, t: mp.polyval([mp.mpf(x) for x in reversed(c)], t)/one
D1 = lambda c, t: mp.polyval([n*mp.mpf(c[n]) for n in range(len(c)-1, 0, -1)], t)/one
D2 = lambda c, t: mp.polyval([n*(n-1)*mp.mpf(c[n]) for n in range(len(c)-1, 1, -1)], t)/one
bad, worst = 0, 0
for s, j, G in tab:
    for _ in range(3):
        t = mp.mpf(random.randint(0, 10**6))/10**6; x = (s+t)/mp.mpf(2)**j
        for key, val in ((1, v.B*Vt(1, x)), (3, v.B*Vt(3, x)), ("gA", g_("gA", x)), ("gB", g_("gB", x))):
            c, e = G[key]; ratio = abs(P(c, t)-val)*one/e
            worst = max(worst, ratio); bad += ratio > 1
print("1. tables: violations", bad, " largest |error|/bound", mp.nstr(worst, 5))
rec = []
orig = v.linear_step
def spy(s, j, m, c0, c1, G, sigma, g):
    c, N = orig(s, j, m, c0, c1, G, sigma, g); rec.append((s, j, m, c, N, sigma, g is not None, c0, c1)); return c, N
v.linear_step = spy
bad = 0; count = 0; mx = -mp.inf; e1bad = 0; e1w = 0; jump = 0
for name, k, l, gname, r0 in v.PROBLEMS:
    rec.clear(); v.verify_problem(tab, q24, em, ep, name, k, l, gname, r0)
    m = 2*l+1
    sup = [z for z in rec if z[5] != 0]; par = [z for z in rec if z[5] == 0]
    for s, j, mm, c, N, sg, hasg, c0, c1 in sup:
        assert mm == m
        for _ in range(3):
            t = mp.mpf(random.randint(1, 10**6))/10**6; x = (s+t)/mp.mpf(2)**j
            y, dy, ddy = P(c, t), D1(c, t)*mp.mpf(2)**j, D2(c, t)*mp.mpf(4)**j
            val = ddy+m/x*dy-Vt(k, x)*y
            bad += val > 0 or y <= 0; mx = max(mx, val/y); count += 1
    for A, B in zip(sup, sup[1:]):
        if Fr(A[0]+1, 1 << A[1]) == Fr(B[0], 1 << B[1]) and Fr(B[0], 1 << B[1]) != r0:
            jump = max(jump, abs(P(A[3], 1)-P(B[3], 0)), abs(D1(A[3], 1)*mp.mpf(2)**A[1]-D1(B[3], 0)*mp.mpf(2)**B[1]))
    if gname:
        last = par[-len(tab):]                                      # the final chi
        G = {(s, j): g for s, j, g in tab}
        tot = mp.mpf(0)
        for s, j, mm, c, N, sg, hasg, c0, c1 in last:
            assert hasg
            poly, err = G[(s, j)][k]; gt, eg = G[(s, j)][gname]
            e1 = v.ceil_div(N+err*v.norm(c), v.B*v.ONE)+eg
            for _ in range(3):
                t = mp.mpf(random.randint(1, 10**6))/10**6; x = (s+t)/mp.mpf(2)**j
                y, dy, ddy = P(c, t), D1(c, t)*mp.mpf(2)**j, D2(c, t)*mp.mpf(4)**j
                d = -(ddy+m/x*dy)+Vt(k, x)*y-g_(gname, x)
                ratio = abs(d)*one/e1; e1w = max(e1w, ratio); e1bad += ratio > 1
            with mp.workdps(30):
                tot += mp.quad(lambda t: ((s+t)/mp.mpf(2)**j)**m*g_(gname, (s+t)/mp.mpf(2)**j)*P(c, t), [0, 1], maxdegree=4)/mp.mpf(2)**j
        print("  ", name, "int_0^24 r^m g chi by quadrature:", mp.nstr(tot, 12))
print("2. supersolutions: violations", bad, "of", count, " max of (y''+(m/r)y'-Vt y)/y =", mp.nstr(mx, 5), " largest jump in C^1 matching", mp.nstr(jump, 3))
print("3. defects: violations", e1bad, " largest |defect|/bound", mp.nstr(e1w, 5))

# 4. Lemma 12: the continuations to r >= 24, checked at random points of [24,38]
R=24
def cont_check(name,k,l,gname,r0):
    m=2*l+1; rec.clear(); v.verify_problem(tab,q24,em,ep,name,k,l,gname,r0)
    sup=[z for z in rec if z[5]!=0]; s,j,mm,c,N,sg,hasg,c0,c1=sup[-1]
    y,dy=P(c,1),D1(c,1)*mp.mpf(2)**j
    vR=mp.mpf(((k*(R+1)*q24*q24+Fr(v.A_,v.B_)*em)/(1-Fr(v.A_,v.B_))).numerator)/((k*(R+1)*q24*q24+Fr(v.A_,v.B_)*em)/(1-Fr(v.A_,v.B_))).denominator
    out=[]
    for _ in range(200):
        x=24+mp.mpf(random.randint(0,14*10**6))/10**6; E=mp.exp(-(x-R))
        assert abs(Vt(k,x))<=vR*E
        if l==0:
            th=2*vR; Y,d,dd=y*(1+th*(1-E)),y*th*E,-y*th*E
        else:
            th=2*vR*(abs(y)+R*abs(dy)); al=(th-dy)*R/(2*l); pw=(R/x)**(2*l)
            Y,d,dd=y+th*(1-E)-al*(1-pw), th*E-2*l*al*pw/x, -th*E+2*l*(2*l+1)*al*pw/x**2
        out.append((dd+m/x*d-Vt(k,x)*Y)/Y*mp.exp(x-R)); assert Y>0
    print("4.",name,"max of e^{r-R}(y''+(m/r)y'-Vt y)/y on r>=24:",mp.nstr(max(out),5),"min y ok")
import io,contextlib
for p in v.PROBLEMS:
    b=io.StringIO()
    with contextlib.redirect_stdout(b): 
        pass
    cont_check(*p)
