"""Independent check of the exponents in Lemma 8.1.

Scale-free version (all quantities are log2 divided by x = m_n; additive constants and powers of r are dropped, they are
covered by (5.2)).  Unknowns:
   xm = m_{n-1}/x,  xp = m_{n'}/x,  la = log2(A)/x,  and for every k-letter  l_j = M*log2<j>/x >= 0.
We maximise
   E = -2.385 xp + U' - u_n(h) + sum_{six k-letters} f_j
over everything, where U' <= min over k-letter modes of u_{n'}(j) and U' <= -1.2 xp is the unit of supp(m) at n',
h is a mode of supp k with minimal unit at n, and f_j is the log of the size of the letter of S_{n'} in the letters of S_n.
Momentum: if h occurs once there is another k-mode h' with <h'> >= <h>/r, i.e. l_{h'} >= l_h (scale free).
If h occurs twice we take h' = h.

The maximum over all type combinations is computed by linear programming (each function is linear on a type cell).
No case distinction from the text is used.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog

qM = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-7     # q/M
nk = int(sys.argv[2]) if len(sys.argv) > 2 else 6          # number of k-letters
g = 1e-4
mu = 1e-3
bnd = 1.2 + g
cu = 1.2 + 2 * g

# variables: xm, xp, la, U, l_1..l_nk
NV = 4 + nk
iXM, iXP, iLA, iU = 0, 1, 2, 3
X = -1  # constant index marker


def lin(**kw):
    v = np.zeros(NV + 1)
    for k, c in kw.items():
        if k == 'const':
            v[NV] += c
        elif k.startswith('l_'):
            v[4 + int(k[2:])] += c
        else:
            v[{'xm': iXM, 'xp': iXP, 'la': iLA, 'U': iU}[k]] += c
    return v


def letter(j, tp, t):
    """returns (list of 'expr <= 0' constraints, u_{n'}, u_n, f) for a letter with type tp at n', t at n"""
    cons = []
    L = f'l_{j}'
    a = lin(la=1, **{L: -1})
    # activity: weak at n-1
    cons.append(a - lin(xm=-0.99))            # a <= -0.99 xm
    # dynamic at n': log2<j> <= 3 xp/q  <=> l <= 3 xp * M/q
    cons.append(lin(**{L: 1}) - lin(xp=3 / qM))
    # type at n'
    thr_p = lin(xp=-bnd, **{L: -qM})
    if tp == 'c':
        cons.append(thr_p - a)
        up = lin(xp=-cu, **{L: -qM})
    else:
        cons.append(a - thr_p)
        if tp == 'q':
            up = lin(xp=-1.2, **{L: -qM})
            cons.append(lin(xp=-2.4) - up)
        else:
            up = lin(xp=-2.4)
            cons.append(lin(xp=-1.2, **{L: -qM}) - up)
    thr = lin(const=-bnd, **{L: -qM})
    if t == 'c':
        cons.append(thr - a)
        u = lin(const=-cu, **{L: -qM})
    else:
        cons.append(a - thr)
        if t == 'q':
            u = lin(const=-1.2, **{L: -qM})
            cons.append(lin(const=-2.4) - u)
        else:
            u = lin(const=-2.4)
            cons.append(lin(const=-1.2, **{L: -qM}) - u)
    if tp == 'c' and t == 'c':
        f = lin()
    elif tp == 'c':
        return None
    elif t == 'c':
        f = 0.5 * (a - up)
    else:
        f = 0.5 * (u - up)
    return cons, up, u, f


TYPES = [(tp, t) for tp in 'cqf' for t in 'cqf']
base = []
base.append(lin(xm=1) - lin(const=1 / (1 + mu)))      # xm <= 1/(1+mu)  (m_n >= (1+mu) m_{n-1})
base.append(lin(const=1 / (1 + mu)) - lin(xm=1))      # xm >= 1/(1+mu)  (up to the additive constant)
base.append(lin(xp=1) - lin(xm=1))                    # xp <= xm
base.append(lin(xp=-1))                               # xp >= 0
base.append(lin(la=1))                                # A <= 1
base.append(lin(xp=-0.99) - lin(la=1))                # log A >= -0.99 m_0 >= -0.99 xp
base.append(lin(U=1) - lin(xp=-1.2))                  # U <= u^+_{n'}
for j in range(nk):
    base.append(-lin(**{f'l_{j}': 1}))

best = (-1e9,)
count = feas = 0
for th in TYPES:
    for th1 in TYPES:
        for rest in itertools.combinations_with_replacement(TYPES, nk - 2):
            ty = (th, th1) + rest
            cons = list(base)
            ok = True
            ups = []
            fs = lin()
            for j, (tp, t) in enumerate(ty):
                r = letter(j, tp, t)
                if r is None:
                    ok = False
                    break
                c, up, u, f = r
                cons += c
                cons.append(lin(U=1) - up)
                fs = fs + f
                if j == 0:
                    uh = u
            if not ok:
                continue
            count += 1
            cons.append(lin(l_0=1) - lin(l_1=1))      # momentum
            obj = lin(xp=-2.385, U=1) - uh + fs
            A = np.array([c[:NV] for c in cons])
            b = np.array([-c[NV] for c in cons])
            # scale the l variables: l = 1e7 * l'
            sc = np.ones(NV)
            sc[4:] = 1e2
            res = linprog(-obj[:NV] * sc, A_ub=A * sc, b_ub=b, bounds=[(None, None)] * NV, method='highs')
            if res.status == 0:
                feas += 1
                val = -res.fun + obj[NV]
                if val > best[0]:
                    best = (val, ty, res.x * sc)
            elif res.status == 3:
                print('unbounded', ty)
print('type combinations', count, 'feasible', feas)
print('max of E/x  =', best[0], ' types', best[1])
print('  xm,xp,la,U =', best[2][:4], ' l =', best[2][4:])
print('text: -1.75383; needed: < -1.753')
