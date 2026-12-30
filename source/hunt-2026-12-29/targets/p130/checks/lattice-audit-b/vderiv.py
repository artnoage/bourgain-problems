"""Test of the v-derivatives in Section 3.9 ((H1), (H4)) and of the size of y*, theta* for a three-site chain, first order normal form (K=1),
in 120-digit arithmetic, for extremely small amplitudes A (because e^{kappa/4} = A^{1/16} decays so slowly).

Sites 0,1,2;  V = 0;  b = (1,-1,1) or (1,1,1);  r = 2;
P = |q0|^2 (q0^2 q1bar^2 + cc) + |q2|^2 (q1^2 q2^2 + cc) + |q1|^4 (q1 q2bar + cc) + (q0 q1 q2)^2 + cc
xi_j ~ A.  Scales as in the text with underline xi = overline xi = A (constants dropped), kappa = 1/4, tau = nu/100.
The centre v0 is put as close to the resonances as (3.10) allows: 2 xi_0 b_0 - 2 xi_1 b_1 = 2 nu etc.
"""
import sys
from mpmath import mp, mpf, mpc, matrix, sqrt, exp, sin, cos, log10, pi, fabs
mp.dps = 120
n = 3
kap = mpf(1) / 4
# terms: coefficient, powers of J (half integers allowed), l :  c * prod J_j^{p_j} * 2 cos(l.theta)     (q = J^{1/2} e^{-i theta})
h = mpf(1) / 2
TERMS = [(1, (2, 1, 0), (2, -2, 0)), (1, (0, 1, 2), (0, 2, 2)), (1, (0, 2 + h, h), (0, 1, -1)), (1, (1, 1, 1), (2, 2, 2))]

def setup(A, b, x):
    e = A                       # overline xi^{r+1}/underline xi^2 with r=2
    mu = e ** ((1 - kap) / 2); nu = mu * A; I = e ** (kap / 4) * nu; tau = nu / 100
    return e, mu, nu, I, tau

def flowF(v, b, I, th0, y0, tfin):
    """time tfin map of F^(1) = sum c * prod (xi+I y)^p * 2 sin(l theta)/(l.v), by Taylor/RK (Gauss-free: high order extrapolated midpoint)"""
    xi = [v[j] / b[j] for j in range(n)]
    divs = [sum(l[j] * v[j] for j in range(n)) for (_, _, l) in TERMS]
    def f(x):
        th, y = x[:n], x[n:]
        J = [xi[j] + I * y[j] for j in range(n)]
        dth = [mpf(0)] * n; dy = [mpf(0)] * n
        for (c, p, l), dv in zip(TERMS, divs):
            m = c * J[0] ** p[0] * J[1] ** p[1] * J[2] ** p[2] * 2 / dv
            a = sum(l[j] * th[j] for j in range(n)); s, co = sin(a), cos(a)
            for k in range(n):
                if p[k]: dth[k] += m * p[k] / J[k] * s         # I^-1 dF/dy_k = p_k/J_k * ...
                if l[k]: dy[k] -= m * l[k] * co / I
        return dth + dy
    # Gragg-Bulirsch-Stoer over one step (vector field is tiny): sequence 2,4,...; converges to ~ 60 digits
    x0 = list(th0) + list(y0)
    T = []
    seq = [2 * k for k in range(1, 19)]
    for i, m in enumerate(seq):
        hh = tfin / m
        z0 = x0; z1 = [a + hh * b_ for a, b_ in zip(x0, f(x0))]
        for q in range(1, m):
            fz = f(z1); z2 = [a + 2 * hh * b_ for a, b_ in zip(z0, fz)]; z0, z1 = z1, z2
        fz = f(z1)
        S = [(a + c + hh * d) / 2 for a, c, d in zip(z1, z0, fz)]
        row = [S]
        for k in range(1, i + 1):
            r = mpf(seq[i]) ** 2 / mpf(seq[i - k]) ** 2
            row.append([a + (a - c) / (r - 1) for a, c in zip(row[k - 1], T[i - 1][k - 1])])
        T.append(row)
    err = max(fabs(a - c) for a, c in zip(T[-1][-1], T[-1][-2]))
    return T[-1][-1], err

def zeta(v, b, I, ys):
    """I^-1 d_{y_j} Z at y*, Z^(1) = twist term (P has no l=0 part here), second order part of Z is of higher order"""
    return [b[j] * I * ys[j] for j in range(n)]

def run(A, b):
    e, mu, nu, I, tau = setup(A, b, None)
    x = [mpf(1), mpf(1), mpf(1)]
    # put the point next to the resonances: b0 xi0 - b1 xi1 = nu (l=(2,-2,0) gives 2 nu); b1 xi1 + b2 xi2 = nu ; the others are of size A or nu
    if b[1] < 0:
        # l1=(2,-2,0): 2(xi0+xi1)  not small;  l2=(0,2,2): 2(-xi1+xi2) small
        xi1 = A * mpf('1.3'); xi2 = xi1 + nu; xi0 = A * mpf('1.7')
    else:
        xi1 = A * mpf('1.3'); xi0 = xi1 + nu; xi2 = xi1 - 2 * nu
    v0 = [b[0] * xi0, b[1] * xi1, b[2] * xi2]
    th0 = [mpf('0.3'), mpf('1.1'), mpf('2.5')]; y0 = [mpf(0)] * n
    base, err = flowF(v0, b, I, th0, y0, mpf(-1))
    d = tau * mpf(10) ** (-30)
    dth = [mpf(0)] * n; dz = [mpf(0)] * n; dys = [mpf(0)] * n
    z0 = zeta(v0, b, I, base[n:])
    for i in range(n):
        vp = list(v0); vp[i] += d; vm = list(v0); vm[i] -= d
        p, _ = flowF(vp, b, I, th0, y0, mpf(-1)); m, _ = flowF(vm, b, I, th0, y0, mpf(-1))
        zp = zeta(vp, b, I, p[n:]); zm = zeta(vm, b, I, m[n:])
        for j in range(n):
            dth[j] += fabs(p[j] - m[j]) / (2 * d); dz[j] += fabs(zp[j] - zm[j]) / (2 * d); dys[j] += fabs(p[n + j] - m[n + j]) / (2 * d)
    ystar = max(fabs(q) for q in base[n:]); tstar = max(fabs(base[j] - th0[j]) for j in range(n))
    q1 = max(dz); q4 = tau * max(dth); q5 = tau * max(dys)
    ek = e ** (kap / 4)
    f = lambda q: "%9.2e (exp %.3f)" % (float(q), float(log10(q) / log10(e)))
    print("A=1e%-5d b=%s  |y*| %s  |th*-th0| %s  (H1) sum|d_v zeta| %s  (H4) tau sum|d_v th*| %s  tau sum|d_v y*| %s   e^(k/4)=%.1e  ode err %.0e"
          % (int(log10(A)), [int(q) for q in b], f(ystar), f(tstar), f(q1), f(q4), f(q5), float(ek), float(err)))

print("kappa = 1/4: predicted bounds: exponent kappa/4 = 0.0625 for all columns; expected true exponents: y* 3k/4 = 0.1875 (from the coupling)")
for b in ([mpf(1), mpf(-1), mpf(1)], [mpf(1), mpf(1), mpf(1)]):
    for p in (8, 16, 32, 64):
        run(mpf(10) ** (-p), b)
