"""Mechanical check (exact rationals) of the combinatorial and algebraic statements of Sections 4-6 of the note
on random trees: steps, (4.4), (4.5), (4.8), (4.9), F_psi in X, (5.6), (5.5), the identity for Sigma in Lemma 6.1.
The statuses are computed literally from the definitions.  This is a test of formulas, not a proof."""
import random, sys
from fractions import Fraction as Fr

def rnd_tree(rng, depth, mmax):
    par = [None]; ch = [[]]; lev = [0]
    frontier = [0]
    for d in range(depth):
        new = []
        for Q in frontier:
            k = 1 if Q == 0 else rng.randint(0, mmax)
            for _ in range(k):
                par.append(Q); ch.append([]); lev.append(d + 1); ch[Q].append(len(par) - 1); new.append(len(par) - 1)
        frontier = new
    # extra leaf Q^sharp at every non-leaf node except the virtual root
    sharp = {}
    for Q in range(1, len(par)):
        if ch[Q]:
            par.append(Q); ch.append([]); lev.append(lev[Q] + 1); ch[Q].append(len(par) - 1); sharp[len(par) - 1] = Q
    return par, ch, sharp

def path(par, Q):
    r = [Q]
    while par[r[-1]] is not None: r.append(par[r[-1]])
    return r[::-1]

def rnd_x(rng, par, ch, sharp, hdim, kap):
    """values in [-1,1]^hdim scaled by 1/2 (so |x|<=1 for hdim<=4 in the max norm times 1/2 ... we use the sup norm of
    the Euclidean length only through squares)"""
    x = [None] * len(par)
    for Q in range(len(par)):
        if par[Q] is None: x[Q] = tuple(Fr(0) for _ in range(hdim))
        elif Q in sharp: x[Q] = x[par[Q]]
        else:
            mode = rng.random()
            if mode < .45: s = kap * Fr(rng.randint(0, 100), 100)
            elif mode < .7: s = kap * Fr(rng.randint(100, 220), 100)
            else: s = Fr(rng.randint(1, 70), 100)
            x[Q] = tuple(s * Fr(rng.randint(-100, 100), 100) for _ in range(hdim))
    return x

def n2(v): return sum(t * t for t in v)
def add(a, b): return tuple(s + t for s, t in zip(a, b))
def sub(a, b): return tuple(s - t for s, t in zip(a, b))
def mul(c, a): return tuple(c * t for t in a)
def ip(a, b): return sum(s * t for s, t in zip(a, b))

def analyse(par, ch, x, kap):
    n = len(par); big = [n2(v) > kap * kap for v in x]; huge = [n2(v) > 4 * kap * kap for v in x]
    paths = [path(par, Q) for Q in range(n)]
    out = []
    for Q in range(n):
        o = False
        for a, Q1 in enumerate(paths[Q]):
            if huge[Q1] and all(big[R] for R in paths[Q][a:]): o = True
        out.append(o)
    crit = [bool(ch[Q]) and not out[Q] and any(huge[R] for R in ch[Q]) for Q in range(n)]
    busy = [out[Q] or crit[Q] for Q in range(n)]
    start = []; stepof = {}; ends = {}
    todo = [0]
    while todo:
        P = todo.pop(); start.append(P); E = []
        assert ch[P] and not out[P]
        if not crit[P]:
            E = list(ch[P])
            for c in ch[P]: assert c not in stepof; stepof[c] = P
        else:
            st = list(ch[P])
            while st:
                Q = st.pop(); assert Q not in stepof; stepof[Q] = P
                if par[Q] == P and not huge[Q]: E.append(Q); continue
                if not big[Q]: E.append(Q); continue
                assert out[Q]                       # strictly inside the step or a leaf reached while out
                if ch[Q]: st.extend(ch[Q])
                else: E.append(Q)
        ends[P] = E
        for e in E:
            if ch[e]:
                assert not out[e]
                todo.append(e)
    assert set(stepof) == set(range(1, n))
    for P in start: assert not huge[P]              # (4.4)
    for Q in range(n):                              # all children of a node lie in steps from the same start node
        assert len({stepof[c] for c in ch[Q]}) <= 1
    return dict(out=out, crit=crit, busy=busy, start=start, stepof=stepof, ends=ends, paths=paths)

BIG = False
def run(seed):
    rng = random.Random(seed); hdim = rng.choice([1, 2])
    par, ch, sharp = rnd_tree(rng, rng.randint(7, 9) if BIG else rng.randint(2, 5), 3 if BIG else rng.randint(1, 3)); n = len(par)
    q = 3; kaps = [Fr(1, 50), Fr(1, 80), Fr(1, 200)]; tau = Fr(1, 10)
    I = [[0, 1], [0, 1, 2], [0, 1]]                  # labels of the groups
    X = {(k, l): rnd_x(rng, par, ch, sharp, hdim, kaps[k]) for k in range(q) for l in I[k]}
    A = {kl: analyse(par, ch, X[kl], kaps[kl[0]]) for kl in X}
    leaves = [Q for Q in range(n) if not ch[Q]]
    cnt = dict(served=0, lost=0)
    Js = [(a, b, c) for a in I[0] for b in I[1] for c in I[2]]
    def lost(P, J, k): return any(A[(j, J[j])]['busy'][P] for j in range(q) if j != k)
    for J in Js:                                    # (4.5)
        for Q in range(1, n):
            s = 0
            for k in range(q):
                a = A[(k, J[k])]; P = a['stepof'][Q]
                if a['crit'][P] and not lost(P, J, k): s += 1
            assert s <= 1; cnt['served'] += s
    k = rng.randrange(q); l = rng.choice(I[k]); a = A[(k, l)]; x = X[(k, l)]; kap = kaps[k]
    start = a['start']; leafset = set(leaves)
    succ = {P: [e for e in a['ends'][P] if e not in leafset] for P in start}
    Lam = {P: [e for e in a['ends'][P] if e in leafset] for P in start}
    pm = {e: P for P in start for e in succ[P]}
    v = {w: tuple(Fr(rng.randint(-9, 9)) for _ in range(hdim)) for w in leaves}
    t = {P: sum((ip(x[w], v[w]) for w in Lam[P]), Fr(0)) for P in start}
    assert sum(t.values()) == sum(ip(x[w], v[w]) for w in leaves)      # (5.1)
    spath = {w: [R for R in a['paths'][w] if R in set(start)] for w in leaves}
    for w in leaves: assert w in Lam[spath[w][-1]]
    Jk = [J for J in Js if J[k] == l]
    lam = {J: {(w, i): tuple(Fr(rng.randint(-5, 5)) for _ in range(hdim)) for w in leaves for i in range(len(spath[w]))} for J in Jk}
    zero = tuple(Fr(0) for _ in range(hdim))
    def NJ(J):
        N = {P: zero for P in start}; L = {P: zero for P in start}
        for (w, i), y in lam[J].items():
            L[spath[w][i]] = add(L[spath[w][i]], y)
            for R in spath[w][:i + 1]: N[R] = add(N[R], y)
        for P in start:                              # (6.1)
            s = L[P]
            for c in succ[P]: s = add(s, N[c])
            assert s == N[P]
        return N, L
    dens = {P: {J: Fr(rng.randint(-3, 9), 5) for J in Jk} for P in start}
    pr = {J: Fr(1, len(Jk)) for J in Jk}
    for P in start:                                  # E a = 1
        m = sum(pr[J] * dens[P][J] for J in Jk)
        for J in Jk: dens[P][J] += 1 - m
    lhs = Fr(0); NL = {J: NJ(J) for J in Jk}
    for J in Jk:
        N, L = NL[J]
        psi = {}
        for P in start:
            lo = 1 - tau if lost(P, J, k) else -tau
            cnt['lost'] += lost(P, J, k)
            psi[P] = lo + (1 + tau - lo) * Fr(rng.randint(0, 20), 20)
        V = {0: zero}
        for P in start:
            for c in succ[P]: V[c] = None
        order = sorted(start, key=lambda P: len(a['paths'][P]))
        for P in order:
            for c in succ[P]: V[c] = add(V[P], mul(psi[P], sub(x[c], x[P])))
        F = [None] * n; F[0] = zero
        for Q in range(1, n):
            pass
        for Q in sorted(range(1, n), key=lambda Q: len(a['paths'][Q])):
            P = a['stepof'][Q]
            F[Q] = add(F[par[Q]], mul(1 - psi[P], sub(x[Q], x[par[Q]])))
            assert F[Q] == add(sub(x[P], V[P]), mul(1 - psi[P], sub(x[Q], x[P])))   # (4.8)
        eta2 = max(n2(V[P]) for P in start)
        for P in start: assert F[P] == sub(x[P], V[P])
        # (4.9), tested in the squared form with eta := max |V| (only the two "small" cases)
        for Q in range(1, n):
            P = a['stepof'][Q]; served = a['crit'][P] and not lost(P, J, k)
            if not served or n2(x[Q]) <= 4 * kap * kap:
                bound = float(10 * kap + 2 * tau) + float(eta2) ** .5
                assert float(n2(F[Q])) ** .5 <= bound + 1e-12
        g = {P: t[P] + sum((ip(sub(x[c], x[P]), N[c]) for c in succ[P]), Fr(0)) for P in start}
        # (5.6)
        left = sum((ip(V[spath[w][i]], y) for (w, i), y in lam[J].items()), Fr(0))
        assert left == sum(psi[P] * (g[P] - t[P]) for P in start)
        # maximum over the controls for fixed lambda = sum (t-g) + sum A_J
        best = Fr(0); AJ = Fr(0)
        for P in start:
            lo = 1 - tau if lost(P, J, k) else -tau
            best += t[P] + max(-lo * g[P], -(1 + tau) * g[P])
            AJ += tau * abs(g[P]) if lost(P, J, k) else (1 + tau) * max(g[P], 0) + tau * max(-g[P], 0)
        assert best == sum(t[P] - g[P] for P in start) + AJ
        lhs += pr[J] * sum(dens[P][J] * g[P] for P in start)
    # the identity for Sigma in Lemma 6.1
    Sig = Fr(0)
    for P in start:
        if P == 0: continue
        w1 = zero
        for J in Jk:
            N, L = NL[J]
            w1 = add(w1, mul(pr[J] * (dens[pm[P]][J] - dens[P][J]), N[P]))
            w1 = add(w1, mul(pr[J] * dens[P][J], L[P]))
        Sig += ip(x[P], w1)
    assert lhs == sum(t.values()) + Sig
    return n, len(start), cnt

if __name__ == '__main__':
    tot = [0, 0, 0, 0]; M = int(sys.argv[1]); BIG = len(sys.argv) > 2
    for s in range(M):
        n, st, c = run(s); tot[0] += n; tot[1] += st; tot[2] += c['served']; tot[3] += c['lost']
    print('random instances', M, 'nodes', tot[0], 'start nodes', tot[1], 'served pairs (Q,J)', tot[2], 'lost pairs (P,J)', tot[3], ': all assertions true')
