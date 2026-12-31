"""(8.2) in the proof of Lemma 8.1, homogeneous part (m_0 = 1, additive constants omitted), exact arithmetic.
All functions are piecewise linear in (x', x); for fixed direction the minimum over a region is attained at a vertex.
Vertices = intersections of pairs of the lines below (break lines and boundary lines); unbounded directions are checked by the slopes."""
from fractions import Fraction as F
from itertools import combinations
R = F(1001, 1000)                                   # x^- = x/1.001
def Ss(x): return max(F(6,10) + F(11,10)*x, F(14,10)*x)
def SE(x): return 2*Ss(x) - F(108,100)*x
def SV(x): return F(159998,100000)*x + F(98,100)
def val(xp, x, nu, S):
    xm = x/R
    G = max(F(0), F(495,1000)*xm - F(505,1000)*xp)
    S1 = S(xp) + (nu-2)*G
    S2 = S(xp) + F(101,100)*xp - F(10102002,10**7)*x + nu*G
    return min(S1, S2) - Ss(x) - F(5,100)*x
# lines a*xp + b*x = c
base = [(F(1),F(0),F(1)), (F(1),-1/R,F(0)), (F(495,1000)*-1*0+F(505,1000), -F(495,1000)/R, F(0)), (F(1),F(0),F(2)), (F(0),F(1),F(2)), (F(0),F(1),F(1)*R)]
def cross(l, k):
    d = l[0]*k[1]-l[1]*k[0]
    if d == 0: return None
    return ((l[2]*k[1]-l[1]*k[2])/d, (l[0]*k[2]-l[2]*k[0])/d)
for nu in (6, 4):
    for name, S in (("S_E", SE), ("S_V", SV)):
        top = F(21,10)*R if nu == 4 else F(400)      # nu = 4: x^- < 2.1; nu = 6: x up to 400 and the slope at infinity
        L = base + [(F(0),F(1),top)]
        # S1 = S2: (nu)G - (nu-2)G + 1.01 xp - 1.0102002 x = 0 with G = 0 or G > 0
        L += [(F(101,100), -F(10102002,10**7), F(0)), (F(101,100)-2*F(505,1000), 2*F(495,1000)/R-F(10102002,10**7), F(0))]
        pts = set()
        for l, k in combinations(L, 2):
            p = cross(l, k)
            if p and p[0] >= 1 and p[0] <= p[1]/R and p[1] <= top: pts.add(p)
        m = min((val(a, b, nu, S), a, b) for a, b in pts)
        g = min(val(1 + (b/R-1)*F(i,200), b, nu, S) for b in [R + (top-R)*F(j,400) for j in range(401)] for i in range(201))
        print("nu=%d %s: minimum of min(S1,S2) - S_*(x) - 0.05x = %.6f m_0 at x'=%.4f, x=%.4f (vertices: %d); grid: %.6f" % (nu, name, m[0], m[1], m[2], len(pts), g))
# slope at infinity for nu = 6: value/x for x' = t x, m_0 = 0
def val0(t, S0):
    xm = 1/R; G = max(F(0), F(495,1000)*xm-F(505,1000)*t)
    return min(S0*t + 4*G, S0*t + F(101,100)*t - F(10102002,10**7) + 6*G) - F(145,100)
for name, s0 in (("S_E", F(172,100)), ("S_V", F(159998,100000))):
    print("slope at infinity", name, "%.6f" % min(val0(F(i,10000)/R, s0) for i in range(10001)))
