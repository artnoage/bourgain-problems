# Own numerical tools for the square lattice walk near a critical level of type A_2.
# M_C(z) = int (1 - z D(k) C)^(-1) dk.  The k_2-integral is done by residues, the k_1-integral is a period:
#   M = (1/2 pi i) oint dX/X ( R1(X) + R2(X)/S(X) ),   S^2 = b^2 - 4ac,   Y p_C = a Y^2 + b Y + c.
from flint import acb, arb, acb_mat, acb_poly, ctx
import math, cmath
ctx.prec = 260
I = acb(0, 1)
PI = arb.pi()

def mat(rows): return acb_mat([[acb(x) for x in r] for r in rows])
def eye(n): return acb_mat([[acb(1 if i == j else 0) for j in range(n)] for i in range(n)])
def herm(A):
    return acb_mat([[A[j, i].conjugate() for j in range(A.nrows())] for i in range(A.ncols())])
def scal(c, A): return A*c
def mid(x): return complex(x)
def norm(A): return max(abs(complex(A[i, j])) for i in range(A.nrows()) for j in range(A.ncols()))

def coin(a, T):
    """normal form: C phi = phi, C = phi phi^* + (T+i)(T-i)^(-1) on phi^perp (basis f1,f2,f0); T: 3x3 list"""
    a = arb(a); b = (1 - a*a).sqrt(); r = 1/arb(2).sqrt()
    phi = [a*r, a*r, b*r, b*r]
    f1 = [r, -r, arb(0), arb(0)]; f2 = [arb(0), arb(0), r, -r]; f0 = [b*r, b*r, -a*r, -a*r]
    Fm = mat([[f1[i], f2[i], f0[i]] for i in range(4)])     # 4x3
    Tm = mat(T)
    V = (Tm + eye(3)*I)*((Tm - eye(3)*I).inv())
    P = mat([[phi[i]*phi[j] for j in range(4)] for i in range(4)])
    return P + Fm*V*Fm.transpose()

def normal_T(vs, v1, v2, tau, T00, x, y):
    """T with re T_2 = vs v v^T"""
    t = vs*v1*v2
    T11, T22 = vs*v1*v1, vs*v2*v2
    c1, c2 = acb(x[0], y[0]), acb(x[1], y[1])
    return [[acb(T11), acb(t, tau), c1], [acb(t, -tau), acb(T22), c2], [c1.conjugate(), c2.conjugate(), acb(T00)]]

YS, W3 = [], []
def setprec(p):
    global PI
    ctx.prec = p
    PI = arb.pi()
    YS[:] = [acb(arb(17)/10)*acb(arb(2*j)/3).exp_pi_i() for j in range(3)]
    W3[:] = [[1/(YS[j]**m)/3 for j in range(3)] for m in range(3)]
setprec(260)
def data(C, z, X):
    """returns a,b,c and n0,n1,n2 (4x4 matrices) at X"""
    dets, adjs = [], []
    for Y in YS:
        D = [z*X, z/X, z*Y, z/Y]
        B = acb_mat([[(acb(1) if i == j else acb(0)) - D[i]*C[i, j] for j in range(4)] for i in range(4)])
        d = B.det()
        dets.append(d*Y); adjs.append(B.inv()*(d*Y))
    co = [sum((W3[m][j]*dets[j] for j in range(3)), acb(0)) for m in range(3)]
    nn = [adjs[0]*W3[m][0] + adjs[1]*W3[m][1] + adjs[2]*W3[m][2] for m in range(3)]
    return co[2], co[1], co[0], nn[0], nn[1], nn[2]

def R12(C, z, X):
    a, b, c, n0, n1, n2 = data(C, z, X)
    A = n0*(1/(2*c)); B = n2*(1/(2*a))
    return A + B, (A + B)*b - n1, b*b - 4*a*c

def quartic(C, z):
    """coefficients of X^2 (b^2-4ac), a polynomial of degree 4 in X"""
    n = 6
    xs = [acb(arb(12)/10)*acb(arb(2*j)/n).exp_pi_i() for j in range(n)]
    vals = []
    for X in xs:
        dets = []
        for Y in YS:
            D = [z*X, z/X, z*Y, z/Y]
            B = acb_mat([[(acb(1) if i == j else acb(0)) - D[i]*C[i, j] for j in range(4)] for i in range(4)])
            dets.append(B.det()*Y)
        co = [sum((W3[m][j]*dets[j] for j in range(3)), acb(0)) for m in range(3)]
        vals.append(X*X*(co[1]*co[1] - 4*co[2]*co[0]))
    cf = [sum((vals[j]/(xs[j]**m) for j in range(n)), acb(0))/n for m in range(n)]
    return cf[:5]

def poly_roots(cf):
    """roots (as midpoints) via mpmath, then Newton in acb"""
    import mpmath as mp
    mp.mp.dps = 90
    c = [mp.mpc(mp.mpf(x.real.mid().str(80, radius=False)), mp.mpf(x.imag.mid().str(80, radius=False))) for x in cf]
    r = mp.polyroots(c[::-1], maxsteps=2000, extraprec=400)
    out = []
    for q in r:
        q = acb(arb(mp.nstr(q.real, 80)), arb(mp.nstr(q.imag, 80)))
        out.append(newton(cf, q))
    return out
def midp(x): return acb(x.real.mid(), x.imag.mid())
def newton(cf, x, it=8):
    for _ in range(it):
        p = cf[4]; d = acb(0)
        for k in (3, 2, 1, 0):
            d = d*x + p; p = p*x + cf[k]
        if d.contains(0): return x
        x = midp(x - p/d)
    return x

def M_direct(C, z, n=400, rad=1):
    """trapezoidal rule on |X| = rad for |z| < 1 (S continued along the circle, start: |Y_-|<1<|Y_+|)"""
    tot = acb_mat(4, 4); prev = None; first = None
    for k in range(n):
        X = acb(rad)*acb(arb(2*k)/n).exp_pi_i()
        R1, R2, disc = R12(C, z, X)
        S = midp(disc).sqrt() if True else None
        if prev is None:
            a, b, c, *_ = data(C, z, X)
            ym = (-b - S)/(2*a); yp = (-b + S)/(2*a)
            if abs(complex(ym)) > abs(complex(yp)): S = -S
        else:
            if abs(complex(S - prev)) > abs(complex(S + prev)): S = -S
        prev = S
        if first is None: first = S
        tot = tot + R1 + R2*(1/S)
    return tot*(acb(1)/n), first
