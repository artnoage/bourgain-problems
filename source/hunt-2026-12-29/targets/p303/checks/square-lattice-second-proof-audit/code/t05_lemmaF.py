"""Own enumeration for Lemma F. An index is of kind D (double: 0<t<1), A (single rho: t>0), B (single rho': t<1), E (empty: no condition).
Integers (M>=0, m_b, mu, m_1..m_4) with (3.9).  M>0: P = B cap Pi, finite volume <=> cl Pi inside cl B (all vertices).
M=0: finite volume <=> L bounded and min(|t|^2,|t-1|^2) <= 2 on L.  All decisions in exact rational arithmetic."""
import itertools, sys, collections
from fractions import Fraction as Fr
T = 60                                   # artificial bound: a vertex with |t_i| = T means 'unbounded'

def nsq(t): return 2*t[0]*t[0]+Fr(1, 2)*sum(x*x for x in t[1:])
def nsq1(t): return 2*(t[0]-1)**2+Fr(1, 2)*sum((x-1)**2 for x in t[1:])

def bounds(kinds):
    lo = [Fr(0)]; hi = [Fr(1)]
    for k in kinds:
        lo.append(Fr(0) if k in 'DA' else Fr(-T)); hi.append(Fr(1) if k in 'DB' else Fr(T))
    return lo, hi

def verts(lo, hi, eqs, ineqs):
    """vertices of {lo<=t<=hi, a.t+b=0 for eqs, a.t+b>=0 for ineqs}; brute force over faces of the box"""
    n = len(lo); out = set(); ne = len(eqs)
    for k in range(ne, ne+len(ineqs)+1):
        for tight in itertools.combinations(range(len(ineqs)), k-ne):
            E = eqs+[ineqs[i] for i in tight]
            for free in itertools.combinations(range(n), k):
                fixed = [i for i in range(n) if i not in free]
                # solve E restricted to free coordinates; matrix k x k
                Mx = [[e[0][i] for i in free] for e in E]
                for ch in itertools.product((0, 1), repeat=len(fixed)):
                    val = {i: (lo[i] if c == 0 else hi[i]) for i, c in zip(fixed, ch)}
                    rhs = [-(e[1]+sum(e[0][i]*val[i] for i in fixed)) for e in E]
                    s = solve(Mx, rhs)
                    if s is None: continue
                    t = [None]*n
                    for i in fixed: t[i] = val[i]
                    for i, x in zip(free, s): t[i] = x
                    if all(lo[i] <= t[i] <= hi[i] for i in range(n)) and all(sum(a*x for a, x in zip(e[0], t))+e[1] >= 0 for e in ineqs):
                        out.add(tuple(t))
    return list(out)

def solve(A, b):
    k = len(A)
    if k == 0: return []
    W = [list(r)+[x] for r, x in zip(A, b)]
    for c in range(k):
        p = next((r for r in range(c, k) if W[r][c] != 0), None)
        if p is None: return None
        W[c], W[p] = W[p], W[c]
        W[c] = [x/W[c][c] for x in W[c]]
        for r in range(k):
            if r != c and W[r][c] != 0: W[r] = [x-W[r][c]*y for x, y in zip(W[r], W[c])]
    return [W[r][k] for r in range(k)]

def analyse(kinds, M, mb, mu, m):
    """None if P empty; else (finite?, facets) with facets = {(i,side)} for indices that carry walls"""
    lo, hi = bounds(kinds); n = 5
    if M > 0:
        tau = [Fr(mu, M)]+[Fr(x, M) for x in m]; r2 = Fr(2, M*M)
        wt = [2, Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 2)]
        tn = sum(c*x*x for c, x in zip(wt, tau))
        # 2 lambda_2 = r2 - |t-tau|^2 + |t|^2 - 2 ; 2 lambda_1 = r2 - |t-tau|^2 + |t-1|^2 - 2
        l2 = ([2*c*x for c, x in zip(wt, tau)], r2-tn-2)
        l1 = ([2*c*(x-1) for c, x in zip(wt, tau)], r2-tn-2+4)
        V = verts(lo, hi, [], [l1, l2])
        if not V: return None
        cen = [sum(v[i] for v in V)/len(V) for i in range(n)]
        f = lambda e, t: sum(a*x for a, x in zip(e[0], t))+e[1]
        inside = all(lo[i] < cen[i] < hi[i] for i in range(n)) and f(l1, cen) > 0 and f(l2, cen) > 0
        if not inside: return None
        dist = lambda t: sum(c*(x-y)**2 for c, x, y in zip(wt, t, tau))
        fin = all(dist(v) <= r2 for v in V)
        if not fin: return (False, None)     # (P may be empty or of infinite volume)
        fac = set()
        for i in range(1, 5):
            for side, bd in ((1, Fr(0)), (2, Fr(1))):
                if (side == 1 and kinds[i-1] in 'DA') or (side == 2 and kinds[i-1] in 'DB'):
                    W = [v for v in V if v[i] == bd]
                    if not W: continue
                    c = [sum(v[j] for v in W)/len(W) for j in range(n)]
                    if all(lo[j] < c[j] < hi[j] for j in range(n) if j != i) and f(l1, c) > 0 and f(l2, c) > 0: fac.add((i, side))
        return (True, fac)
    else:
        eq = ([Fr(4*mu)]+[Fr(x) for x in m], Fr(-2*mb))
        h = ([Fr(4)]+[Fr(1)]*4, Fr(-4)); hm = ([-x for x in h[0]], -h[1])      # h>=0 <=> |t-1|^2 <= |t|^2
        V0 = verts(lo, hi, [eq], [])
        if not V0: return None
        cen = [sum(v[i] for v in V0)/len(V0) for i in range(n)]
        if not all(lo[i] < cen[i] < hi[i] for i in range(n)): return None
        if any(abs(x) == T for v in V0 for x in v): return (False, None)
        ok = all(nsq1(v) <= 2 for v in verts(lo, hi, [eq], [h])) and all(nsq(v) <= 2 for v in verts(lo, hi, [eq], [hm]))
        if not ok: return (False, None)
        fac = set()
        for i in range(1, 5):
            for side, bd in ((1, Fr(0)), (2, Fr(1))):
                if (side == 1 and kinds[i-1] in 'DA') or (side == 2 and kinds[i-1] in 'DB'):
                    W = [v for v in V0 if v[i] == bd]
                    if not W: continue
                    c = [sum(v[j] for v in W)/len(W) for j in range(n)]
                    if all(lo[j] < c[j] < hi[j] for j in range(n) if j != i): fac.add((i, side))
        return (True, fac)

def run(Mmax, K, kindlist, muK=None):
    tot = 0; fin = []; viol = []
    for kinds in kindlist:
        groups = [list(g) for _, g in itertools.groupby(range(4), key=lambda i: kinds[i])]
        for M in range(0, Mmax+1):
            rng = range(-K, M+K+1)
            for m in itertools.product(rng, repeat=4):
                if any(m[g[j]] > m[g[j+1]] for g in groups for j in range(len(g)-1)): continue      # symmetric indices sorted
                if M == 0 and [x for x in m if x] and [x for x in m if x][0] < 0 and False: continue
                s = sum(x*x for x in m)
                if s % 4: continue
                for mu in range(-(muK or K), M+(muK or K)+1):
                    num = 4*mu*mu+s-4*M*M-4
                    if M > 0:
                        if num % (4*M): continue
                        mbs = [num//(4*M)]
                    else:
                        if num: continue
                        mbs = range(-12, 13)
                    for mb in mbs:
                        r = analyse(kinds, M, mb, mu, m)
                        tot += 1
                        if r is None or not r[0]: continue
                        fin.append((kinds, M, mb, mu, m, sorted(r[1])))
                        nof = [i+1 for i in range(4) if kinds[i] == 'D' and not any(f[0] == i+1 for f in r[1])]
                        if 'D' not in kinds or nof: viol.append((kinds, M, mb, mu, m, sorted(r[1]), nof))
    return tot, fin, viol

if __name__ == '__main__':
    Mmax = int(sys.argv[1]); K = int(sys.argv[2])
    kl = [''.join('D'*d+'A'*a+'B'*b+'E'*e) for d in range(5) for a in range(3) for b in range(3) for e in range(2) if d+a+b+e == 4 and not (e and a+b == 0)]
    extra = ['DDDE']            # excluded by (3.6); run separately to see what happens there
    if len(sys.argv) > 3: kl = [kl[int(sys.argv[3])]] if int(sys.argv[3]) < len(kl) else (extra if int(sys.argv[3]) == len(kl) else [])
    for k in kl:
        tot, fin, viol = run(Mmax, K, [k])
        print('%s patterns %6d finite volume %3d violations of Lemma F %d  M of finite cases %s' % (k, tot, len(fin), len(viol), dict(collections.Counter(f[1] for f in fin))), flush=True)
        for v in viol[:6]: print('   VIOLATION', v)
        for f in fin[:60]:
            noI = [i+1 for i in range(4) if not any(g[0] == i+1 for g in f[5])]
            print('    ', f[:5], 'facets', f[5], 'indices without facet', noI)
