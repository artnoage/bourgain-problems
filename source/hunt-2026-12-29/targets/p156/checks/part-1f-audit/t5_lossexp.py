"""T5. Lower bound ||F^l_{gamma,pi}|| >= c rho_l^{L_l} for |gamma|=1 with the explicit exponents of the second derivation,
   L_1 = d(n+1)^2 (n=M_*),  L_2 = L_3 = d(1+n(n+1)) (n=1, resp. n=M_*-1).
Random parameters on many scales; gamma adapted: Q = normalised product of d factors (xi-w_g) [w_g chosen such that E(w_g,.) is as small as
possible for the given pi] or (Y-y_g) or generic linear factors.  ||.|| = sup over 120 points of [0,1] + integers p=0..nd (the norm used in the derivation).
Printed: the largest observed value of log||F|| / log rho  (must stay below L_l; lower example: d(2-1/M_*) for l=1)."""
from pots import *
import mpmath as m, random, sys
mp.dps = 190
random.seed(11)
def res(Q, E):
    """Sylvester determinant with formal degrees len(Q)-1, len(E)-1; Q,E = coefficient lists, lowest first"""
    n1, n2 = len(Q)-1, len(E)-1
    N = n1+n2
    A = m.matrix(N, N)
    q, e = Q[::-1], E[::-1]
    for i in range(n2):
        for j in range(n1+1): A[i, i+j] = q[j]
    for i in range(n1):
        for j in range(n2+1): A[n2+i, i+j] = e[j]
    return m.det(A)
def fam(l, Ms, pi, P):
    P0, P1, P2, P3 = P
    if l == 1:
        tau, t, s, al, be = pi; E = [mpf(0)]*(Ms+1); E[0] = t*P0-al*P2-be*P3; E[1] += -s*P1; E[Ms] += tau*P0; return E
    if l == 2:
        t, s, al, be = pi; return [t*P0-al*P2-be*P3, -s*P1]
    tau, s = pi; E = [mpf(0)]*Ms; E[0] += -s*P1; E[Ms-1] += tau*P0; return E
def rho(l, pi):
    a = [abs(x) for x in pi]
    if l == 1: return min(a[0], a[2], max(a[1], a[3], a[4]))
    if l == 2: return min(a[1], max(a[0], a[2], a[3]))
    return min(a)
def pmul(A, B):  # polynomials in (Y,xi) as dict
    C_ = {}
    for (i, j), x in A.items():
        for (k, l), y in B.items(): C_[(i+k, j+l)] = C_.get((i+k, j+l), 0)+x*y
    return C_
def run(nm, l, d, ntr):
    P, Ms = POT[nm]
    n = {1: Ms, 2: 1, 3: Ms-1}[l]
    pts = [mpf(i)/9+mpf('0.0137') for i in range(9)]
    out = []
    for io in ((1, 1), (1, 0)):
        PS = [PsiF2(P, io, y) for y in pts]; sc = [max(abs(q[i]) for q in PS) for i in range(4)]
        PS = [[q[i]/sc[i] for i in range(4)] for q in PS]
        for tr in range(ntr):
            eps = mpf(10)**(-random.choice([4, 6]))
            np_ = {1: 5, 2: 4, 3: 2}[l]
            pi = [random.choice([-1, 1])*eps**mpf(random.choice([0, 0, 0.25, 0.5, 0.75, 1, 1, 1.5, 2, 3])) for _ in range(np_)]
            if l in (1, 2) and random.random() < 0.7:   # alpha=beta=0 is the worst direction
                pi[-1] = pi[-2] = mpf(0)
            # adapted w: tau w^Ms + t = 0 (l=1), w=0 or infinity (l=2), any (l=3)
            ws = []
            if l == 1:
                w0 = m.mpc(-pi[1]/pi[0])**(mpf(1)/Ms) if pi[1] != 0 else mpf(0); ws = [w0, w0, w0, mpf(0), eps**random.choice([-1, -.5, .5, 1])]
            elif l == 2: ws = [mpf(0), eps**random.choice([1, 2, 3]), eps**(-1), None]
            else: ws = [m.mpc(pi[1]/pi[0])**(mpf(1)/(Ms-1)), mpf(0), None]
            if l == 1 and random.random() < 0.5:      # exact tuning tau = -t/w^Ms on a scale w
                w = eps**mpf(random.choice([-1, -.75, -.5, -1/3., -.25, .25, 1/3., .5, 1])); t_ = pi[1] if pi[1] != 0 else mpf(1)
                if abs(t_/w**Ms) <= 1: pi[1] = t_; pi[0] = -t_/w**Ms; ws = [w]
            mx = max(abs(x) for x in pi); pi = [x/mx for x in pi]
            r = rho(l, pi)
            if r == 0 or r > mpf('0.05'): continue
            Q = {(0, 0): mpf(1)}
            for g in range(d):
                u = random.random()
                if u < .8:
                    w = random.choice(ws); F_ = {(0, 0): mpf(1)} if w is None else {(0, 1): mpf(1), (0, 0): -w}
                elif u < .9: F_ = {(1, 0): mpf(1), (0, 0): -mpf(random.random())}
                else: F_ = {(1, 0): mpf(random.gauss(0, 1)), (0, 1): mpf(random.gauss(0, 1)), (0, 0): mpf(random.gauss(0, 1))}
                Q = pmul(Q, F_)
            mxq = max(abs(x) for x in Q.values())
            nor = mpf(0)
            for y, PP in zip(pts, PS):
                E = fam(l, Ms, pi, PP)
                for p in (0, 1, n*d):
                    q = [mpf(0)]*(d+1)
                    for (i, j), x in Q.items(): q[j] += x/mxq*(y+p)**i
                    nor = max(nor, abs(res(q, E)))
            if nor < mpf(10)**-180: out.append((float('inf'), pi, Q)); continue
            out.append((float(m.log(nor)/m.log(r)), [m.nstr(x, 3) for x in pi], {k: m.nstr(x/mxq, 3) for k, x in Q.items()}))
    out.sort(key=lambda t: -t[0])
    L = d*(n+1)**2 if l == 1 else d*(1+n*(n+1))
    print('%-22s l=%d d=%d n=%d: samples %d, largest exponent %.3f  (bound L=%d, lower example %s)  at pi=%s' % (nm, l, d, n, len(out), out[0][0], L, '%.3f' % (d*(2-1./Ms)) if l == 1 else str(d), out[0][1])); sys.stdout.flush()
if __name__ == '__main__':
    for nm in ('P3  M=2 c=0', 'P4  M=2 c!=0', 'P5  M=3 c=0', 'P6  M=3 c!=0', 'P7  M=4 c=0'):
        for l in (1, 2, 3):
            for d in (1, 2, 3): run(nm, l, d, 400)
