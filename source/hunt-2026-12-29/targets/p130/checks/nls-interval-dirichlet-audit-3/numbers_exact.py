#!/usr/bin/env python3
"""Exact check (rational arithmetic) of the numbers of Section 5 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md and of the places in Sections 6-8 where
they are used.  All quantities are powers of 2; the exponents are affine functions of

   o = m_0,  a = m_{n-1},  x = m_n,  y = m_{n+1},  t = m_{n'} (n' < n),  al = -log2 A.

Constraints:  o >= 10^30 (= M_0^2),  a >= o,  1.001 a <= x <= 1.001 a + 1,  1.001 x <= y <= 1.001 x + 1,  o <= t <= a,
              0.99 o + 2 <= al <= 0.99 o + 3.
A claim  L >= 0  is PROVED for all these values by Fourier-Motzkin elimination of {constraints, L < 0}  (exact).
Claims without a, t are also proved for n = 0 (x = o): marked n>=0; claims with a or t are for n >= 1.
The reserve is min L/x over the recession cone (all additive constants dropped), computed exactly from the extreme rays.
Claims which contain constants C(f,M), C(q) need a positive reserve ("m_0 large").
"""
from fractions import Fraction as F
from itertools import combinations
import sys

def f(z): return F(z) if not isinstance(z, str) else F(z)

s = F(1, 10); q = F(10**8); mu = F(1, 1000); g = F(1, 10000)
M0 = F(10**15)
VARS = ['o', 'a', 'x', 'y', 't', 'al']

class Lin:
    def __init__(self, c=None, k=0): self.c = dict(c or {}); self.k = F(k)
    def __add__(self, u):
        if not isinstance(u, Lin): return Lin(self.c, self.k + F(u))
        d = dict(self.c)
        for v, z in u.c.items(): d[v] = d.get(v, F(0)) + z
        return Lin(d, self.k + u.k)
    __radd__ = __add__
    def __mul__(self, r): r = F(r); return Lin({v: z*r for v, z in self.c.items()}, self.k*r)
    __rmul__ = __mul__
    def __neg__(self): return self*(-1)
    def __sub__(self, u): return self + (-u if isinstance(u, Lin) else -F(u))
    def __rsub__(self, u): return (-self) + u
    def vec(self): return tuple(self.c.get(v, F(0)) for v in VARS), self.k

o, a, x, y, t, al = (Lin({v: F(1)}) for v in VARS)

BASE = [o - 10**30, a - o, x - F('1.001')*a, F('1.001')*a + 1 - x, y - F('1.001')*x, F('1.001')*x + 1 - y,
        t - o, a - t, al - F('0.99')*o - 2, F('0.99')*o + 3 - al]
# n = 0: x = o, no generation before
BASE0 = [o - 10**30, x - o, o - x, y - F('1.001')*x, F('1.001')*x + 1 - y, al - F('0.99')*o - 2, F('0.99')*o + 3 - al]

def fm(cons):
    """cons: list of (vec, const, strict) meaning vec.v + const >= 0 (> 0 if strict). Returns True if infeasible."""
    cons = set(cons)
    for i in range(len(VARS)):
        pos = [c for c in cons if c[0][i] > 0]; neg = [c for c in cons if c[0][i] < 0]
        new = {c for c in cons if c[0][i] == 0}
        for p in pos:
            for n in neg:
                lp, ln = -n[0][i], p[0][i]
                v = tuple(lp*u + ln*w for u, w in zip(p[0], n[0])); k = lp*p[1] + ln*n[1]
                m = max([abs(z) for z in v] + [F(0)])
                if m > 0: v = tuple(z/m for z in v); k = k/m
                new.add((v, k, p[2] or n[2]))
        # drop dominated constraints with the same vector
        best = {}
        for v, k, st in new:
            key = v
            if key not in best or k < best[key][0] or (k == best[key][0] and st): best[key] = (k, st)
        cons = {(v, k, st) for v, (k, st) in best.items()}
    return any((k < 0) or (k == 0 and st) for v, k, st in cons if all(z == 0 for z in v))

def solve_ray(rows, n):
    """1-dim null space of the rows (exact) or None"""
    A = [list(r) for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; z = A[r][c]; A[r] = [u/z for u in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: z = A[i][c]; A[i] = [u - z*w for u, w in zip(A[i], A[r])]
        piv.append(c); r += 1
    if r != n - 1: return None
    free = next(c for c in range(n) if c not in piv); v = [F(0)]*n; v[free] = F(1)
    for i, c in enumerate(piv): v[c] = -A[i][free]
    return v

def rays(cons):
    vs = [c.vec()[0] for c in cons]; used = [i for i in range(len(VARS)) if any(v[i] != 0 for v in vs)]
    W = [tuple(v[i] for i in used) for v in vs]; W.append(tuple(F(1) if VARS[i] == 'o' else F(0) for i in used))
    W = [w for w in dict.fromkeys(W) if any(w)]
    out = set()
    for sub in combinations(W, len(used) - 1):
        v = solve_ray(sub, len(used))
        if v is None: continue
        for sg in (1, -1):
            u = [sg*z for z in v]
            if all(sum(p*r for p, r in zip(w, u)) >= 0 for w in W):
                xx = u[used.index(VARS.index('x'))]
                if xx > 0:
                    full = [F(0)]*len(VARS)
                    for i, z in zip(used, u): full[i] = z/xx
                    out.add(tuple(full))
    return out

rows = []; bad = 0
def claim(name, L, extra=(), base=BASE, need=None):
    """L: Lin or list of Lin (all must be >= 0)"""
    global bad
    Ls = L if isinstance(L, (list, tuple)) else [L]
    cons = list(base) + list(extra)
    ok = True; res = None
    R = rays(cons)
    for l in Ls:
        cc = [c.vec() + (False,) for c in cons] + [(-l).vec() + (True,)]
        ok = ok and fm(cc)
        m = min(sum(l.c.get(v, F(0))*r[i] for i, v in enumerate(VARS)) for r in R)
        res = m if res is None else min(res, m)
    uses_prev = any(l.c.get(v, F(0)) != 0 for l in Ls+list(extra) for v in ('a', 't'))
    tag = "n=0 " if base is BASE0 else ("n>=1" if uses_prev else "n>=0")
    if base is BASE and not uses_prev:                                  # the same claim for n = 0 (x = m_0)
        cons0 = list(BASE0) + list(extra); R0 = rays(cons0)
        for l in Ls:
            ok = ok and fm([c.vec() + (False,) for c in cons0] + [(-l).vec() + (True,)])
            for r in R0: res = min(res, sum(l.c.get(v, F(0))*r[i] for i, v in enumerate(VARS)))
    if need is not None: ok = ok and res >= need
    if not ok: bad += 1
    rows.append((ok, tag+" "+name, res, need))

def show(z):
    return '-' if z is None else f"{float(z):.6g}"

Sst = lambda X: [F('0.6')*o + F('1.1')*X, F('1.4')*X]            # S_*(X) = max of these
SV = lambda X: F('1.59998')*X + F('0.98')*o
UPS = lambda X: F(1, 10**6)*X
LG100 = F('6.65'); LGe = F('1.4427')                              # upper bounds of log2(100), log2(e)
assert 2**665 > 100**100
E_UP = F('2.7182819'); fct = [F(1)]
for k_ in range(1, 14): fct.append(fct[-1]*k_)
assert sum(1/z for z in fct) + 1/(13*fct[13]) < E_UP and E_UP**10000 < F(2)**14427    # e < 2.7182819 < 2^{1.4427}

# --------------------------------------------------------------------------------------------- 5.1
claim("(5.1) A_0 empty: A < 2^{-0.99 m_0}", al - F('0.99')*o)
claim("Delta_n >= mu m_n; m_n - m_{n-1} >= (mu/2) m_n", [y - x - mu*x, x - a - mu/2*x])
claim("(5.2) Y_n^30 (C ..)^C <= Upsilon_n: left for (C 2^n m_n)^C", UPS(x) - 30*F(3)/q*x, need=F(1, 10**7))
claim("Upsilon_n <= 2^{0.001 Delta_n}", F('0.001')*(y - x) - UPS(x))
claim("crossing of S_*: 0.6 m_0 + 1.1 x = 1.4 x at x = 2 m_0", F('0.6')*o + F('1.1')*2*o - F('2.8')*o)
# --------------------------------------------------------------------------------------------- 5.2
claim("A_n in A_n' (0.99 m_n <= m_n - 1)", F('0.01')*x - 1)
claim("A_n in Lambda_n^c", (F('1.01') + g)*x - F('0.99')*x)
claim("close units in [u^-, u^+], |j|^q <= 2^{2e-7 m}", [F('1.6')*x - (F('1.0102') + F(2, 10**7))*x, (F('1.0102') - F('1.01'))*x])
claim("(5.6) far part: -1.01 m_n + 0.1 m_{n'} <= -0.9 m_n", -F('0.9')*x + F('1.01')*x - F('0.1')*t)
claim("(5.6) far part: 0.1 (m_n - m_{n'}) >= 0.05 mu m_n", F('0.1')*(x - t) - F('0.05')*mu*x)
claim("(5.6) sum: 3e-8 m_n + 4 - 5e-6 m_n <= -4", F('5')*F(1, 10**6)*x - 3/q*x - 8)
# --------------------------------------------------------------------------------------------- 5.3
claim("(5.8)=> J >= 8 u for close modes: g m_n >= log2 80", g*x - F('6.4'))
claim("L5.1 2g m_{n+1} <= 0.21 Delta_n", F('0.21')*(y - x) - 2*g*y)
claim("L5.1 Y_{n+1}^{1/16} <= Y_n^{0.19}", F('0.19')*x - y*F(1, 16))
claim("L5.1 exponents of u_n/u_{n+1} <= 1.6 Delta_n", [F('1.6')*(y - x) - (F('1.01') + 2*g)*(y - x), F('1.6')*(y - x) - F('1.01')*(y - x) - 2*g*y])
claim("L5.1 total 0.17 Delta_n: 0.16 Delta_n + Upsilon_n", F('0.17')*(y - x) - F('0.16')*(y - x) - UPS(x))
claim("L5.1 C(1+Y_{n+1}) <= Upsilon_n", UPS(x) - 3/q*y - 40, need=F(9, 10**7))
claim("L5.1 (i): |alpha|, rho, far->close small (coefficients)", [F('0.02')*x - 10, s*F('1.0102')*(y - x) - 10, s/2*g*x - 10, s*g*y - 10])
# --------------------------------------------------------------------------------------------- 5.4
claim("5.4 Y_{n-1} >= Y_n^{0.2} > crossing point", a - F('0.2')*x)
claim("L5.2(a)(ii): sum for nu: -4e-6 m_nu", F('0.01')*(x - t) - 3/q*x - F(4, 10**6)*x - 3)
claim("L5.2(a)(4.12): 2 Y_l 2^{-1.6(m_l-m_n')} <= 1", F('1.6')*(x - t) - 3/q*x - 1)
claim("L5.2(a)(4.12): Y_l^8 2^{-1.6(m_l-m_n')} <= 1", F('1.6')*(x - t) - 24/q*x)
claim("L5.3 100 * 2^{(g+2e-7)m} <= 2^{2 g m}", 2*g*x - (g + F(2, 10**7))*x - LG100)
claim("L5.3 R_j <= c_3 (g m_n + log2 100 >= 80)", g*x - 80)
# --------------------------------------------------------------------------------------------- 5.5
claim("(5.12) 100*2^{-0.3 m_n} <= A^{1/4} (1/C)", F('0.3')*x - LG100 - al*F(1, 4) - 100)
claim("(5.12) units: 2^{-1.6m} <= 2^{-0.6m} Y^{-q/3}", F('1.6')*x - F('0.6')*x - F(3)/3*x)
claim("(5.12) sum: 2^{-0.03 x}C(f) <= A^{1/50}", F('0.03')*x - al*F(1, 50) - 10**6)
claim("(5.13) n>=1: 2 Q_n u <= A^{1/2} j^{-q/3}/2", [F('0.6')*x - 2 - F(1, 20)*(x - a) - al*F(1, 2), F('0.6')*x - 2 - F(1, 20)*mu*o - al*F(1, 2)])
claim("(5.13) n=0", F('0.6')*x - 2 - F(1, 20)*mu*o - al*F(1, 2), base=BASE0)
# --------------------------------------------------------------------------------------------- 5.6
LET = F('0.495')
u2 = F('1.0102002')
# (a), x = m_0
for nm, ex in (("(1)", 4*LET*x), ("(2)", 6*LET*x - u2*x), ("(3)", 4*LET*x)):
    claim("L5.6(a) e=0 case %s: >= 1.95 x" % nm, ex - F('1.95')*x - 100, base=BASE0, need=F('0.009'))
claim("L5.6(a) s-level: reserve against Upsilon_0", s*(6*LET*x - u2*x - F('1.95')*x) - UPS(x) - 10, base=BASE0)
# (b), x = m_n, a = m_{n-1}
for nm, ex in (("(1)", 6*LET*a), ("(2)", 6*LET*a - u2*x), ("(3)", 4*LET*a)):
    claim("L5.6(b) |k|>=6 case %s: >= 1.95 x" % nm, ex - F('1.95')*x - 100)
    claim("L5.6(b) |k|>=6 case %s: >= S_*+0.03x" % nm, [ex - S - F('0.03')*x - 100 for S in Sst(x)])
small = [F('2.1')*o - a]         # n-1 < n_2 (closed version)
claim("L5.6(b) |k|=4: x <= 2.103 m_0", F('2.103')*o - x, extra=small)
for nm, ex in (("(1)", 4*LET*a), ("(2)", 4*LET*a + F('0.99')*o - u2*x), ("(3)", 2*LET*a + F('0.99')*o)):
    claim("L5.6(b) |k|=4 case %s: >= 0.99m_0+0.967x" % nm, ex - F('0.99')*o - F('0.967')*x + 10, extra=small)
    claim("L5.6(b) |k|=4 case %s: >= S_*+0.03x" % nm, [ex - S - F('0.03')*x - 100 for S in Sst(x)], extra=small)
    claim("L5.6(b) |k|=4 case %s: s-level" % nm, [s*(ex - S - F('0.03')*x) - UPS(x) - 100 for S in Sst(x)], extra=small)
claim("L5.6(b) e!=0: 1.98 x^- >= S_*+0.2x", [4*LET*a - S - F('0.2')*x - 100 for S in Sst(x)])
# (c), x = m_l, a = m_{l-1}
tgt = lambda e0: SV(x) + (F('1.6')*x if e0 else Lin())
claim("L5.6(c) e!=0: 1.6x+0.99m_0 >= S_V, s-level minus Upsilon", s*(F('1.6')*x + F('0.99')*o - tgt(False)) - UPS(x) - 100)
claim("      ... and with Upsilon^2", s*(F('1.6')*x + F('0.99')*o - tgt(False)) - 2*UPS(x) - 100)
claim("L5.6(c) e={1,2}: 3.2x >= 1.6x+0.99m_0", F('1.6')*x - F('0.99')*o)
claim("L5.6(c) e=0, w_4 >= Y^{0.2}, s-level", s*(F('3.2')*x + F('0.99')*o - tgt(True)) - UPS(x) - 100)
claim("L5.6(c) e=0, middle range: 0.8x+6x^- >= 3.2x+0.99m_0", F('0.8')*x + 6*a - F('3.2')*x - F('0.99')*o - 100)
claim("L5.6(c) e=0, low range: 0.1x+6x^- >= 3.2x+0.99m_0", F('0.1')*x + 6*a - F('3.2')*x - F('0.99')*o - 100)
claim("L5.6(c) 1 letter with r^q >= Y_l^{q/2}: Y_{l-1} >= Y_l^{0.7}", a - F('0.7')*x)
# (d), x = m_l, a = m_{l-1}
claim("L5.6(d) 2^{-m_{l-1}/4} <= zeta^2 = 2^{-0.2 m_l}", a*F(1, 4) - F('0.2')*x)
claim("L5.6(d) zeta <= u^- of S_{0,n0}, m_{n0} <= m_l/100", F('0.1')*x - F('1.6')*t, extra=[F(1, 100)*x - t])
claim("L5.6(d) A^{1/25} C <= A^{1/27}", al*(F(1, 25) - F(1, 27)) - 10**6)
# --------------------------------------------------------------------------------------------- uses: Section 6
SE = [2*S - F('1.08')*x for S in Sst(x)]     # S_E = max of these
def claim_max(name, maxlist, rhs, **kw):
    """max(maxlist) >= rhs: split into the two cases x <= 2m_0, x >= 2 m_0"""
    global bad
    e = list(kw.pop('extra', []))
    claim(name + " [x<=2m_0]", maxlist[0] - rhs, extra=e + [2*o - x], **kw)
    claim(name + " [x>=2m_0]", maxlist[1] - rhs, extra=e + [x - 2*o], **kw)
for r in (F('1.72')*x, F('1.6')*x + F('0.24')*o, F('2.32')*o): claim_max("(6.6) S_E", SE, r)
claim_max("(6.6) S_* - 1.032x >= 0.368x", [S - F('1.032')*x for S in Sst(x)], F('0.368')*x)
claim("(6.6) S_V >= S_* + 0.18x", [SV(x) - S - F('0.18')*x for S in Sst(x)])
claim("(6.10) M-free part: (1-mu/8) m_{n+1} <= 1.0009 m_n + 1", F('1.0009')*x + 1 - (1 - mu/8)*y)
claim("L6.4(b) far actions: 2^{-1.006m} C <= chi_{n+1}/4", F('1.006')*x - (1 - mu/8)*y - 100)
claim("L6.4(b) #Lambda (10^5/Q)^s <= 1/2: n>=1", s*F(1, 20)*(x - a) - 3/q*x - 10)
claim("L6.4(b) #Lambda (10^5/Q)^s <= 1/2: n=0", s*F(1, 20)*mu*o - 3/q*x - 10, base=BASE0)
claim("L6.4(b) C#Lambda (u^+D)^s <= chi^s", s*F('1.006')*x - 3/q*x - s*((1 - mu/8)*y + 1) - 100)
claim("(6.13): S_* - 0.03x - (1-mu/8)y >= S_* - 1.032x (s-level, factor 4)", s*(F('1.032')*x - F('0.03')*x - (1 - mu/8)*y) - 3)
claim("6.5 E_n: 2S_* - 1.062x >= S_E (s-level, one Upsilon)", s*(F('1.08') - F('1.062'))*x - UPS(x) - 100)
# --------------------------------------------------------------------------------------------- M-dependent
def forall_M(name, fn):
    """fn(M) >= 0 for all M >= 10^15; fn affine in M (checked) -> value at M0 and slope"""
    global bad
    v0, v1, v2 = fn(M0), fn(M0 + 1), fn(M0 + 2)
    ok = (v2 - v1 == v1 - v0) and v0 >= 0 and v1 - v0 >= 0
    if not ok: bad += 1
    rows.append((ok, name + "  [affine in M, all M>=10^15]", v0/M0, None))
forall_M("(5.4) (1.01+g)/(M-q) <= 1.1/M", lambda M: F('1.1')*(M - q) - (F('1.01') + g)*M)
forall_M("(5.4) 1.1/M <= 3/(16 q)", lambda M: 3*M/(16*q) - F('1.1'))
forall_M("(5.4) 1.1 q/M <= 2e-7", lambda M: F(2, 10**7)*M - F('1.1')*q)
forall_M("(5.6) a_i/p <= i^{-M/2}: (3/q)(M-q)/2 >= 0.1", lambda M: 3/q*(M - q)/2 - F('0.1'))
forall_M("L5.2(a): 10q(3/(16q) - 1.1/M) >= 1.6", lambda M: (10*q*3/(16*q) - F('1.6'))*M - 11*q)
rows.append((F('0.196') < F('0.59')/3 < F('0.197'), "0.196 < 0.59/3 < 0.197", None, None))
rows.append((F(16)/3*F('1.6') + 1 <= 10, "L5.2(a) slope: 1.6*16/3 + 1 = 9.5333 <= 10", 10 - F(16)/3*F('1.6') - 1, None))
rows.append((all(F(1, 2**(n+1)) - F(1, 2**(n+2)) == 32*F(1, 2**(n+7)) for n in range(200)), "sigma_n - sigma_{n+1} = 32 delta_n", None, None))
rows.append((F(19, 20)/4/2 > F(1, 10) and F(21, 20)*2/2 < F('1.1'), "0.1 a <= J <= 1.1 a from (5.8)", None, None))
rows.append((F(19, 160)*100 > 8 and F(21, 20)*100 < 200, "L5.3: 8 u~ <= J <= 200 u~ (J/u~ in [11.875,105])", None, None))

w = max(len(r[1]) for r in rows)
for ok, name, res, need in rows:
    print(("ok  " if ok else "FAIL"), name.ljust(w), "reserve/x =", show(res))
bad = sum(not r[0] for r in rows)
print(f"\n{len(rows)} checks, {bad} failures")
sys.exit(bad > 0)
