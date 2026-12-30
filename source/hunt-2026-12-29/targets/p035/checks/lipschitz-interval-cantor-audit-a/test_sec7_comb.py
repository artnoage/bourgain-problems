"""Purely combinatorial test of the rules (R1)-(R3), of (7.9), (7.10), (7.12) of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md, Section 7.3.
The windows at one node beta are the leaves of an R-adic forest of intervals (with steps where only the node, not the
interval, changes).  The quiet windows, the set K of the reference windows, the mild windows and the windows with a large
short window are ARBITRARY random sets (roots quiet and in K, quiet => mild).  A value Z(t_i;W) is represented by the
symbol (i, ref W): by (7.8) this is all that matters.  Here every combination of the frozen types K, L occurs.
usage: python test_sec7_comb.py seed runs"""
import sys, random
from collections import Counter

seed, runs = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
cnt = Counter()


def instance():
    R = rng.choice([2, 2, 2, 3])
    steps = []
    nR = rng.randint(1, 5 if R == 2 else 3)
    for _ in range(nR):
        steps += ['S'] * rng.choice([0, 0, 1, 2]) + ['R']
    steps += ['S'] * rng.choice([0, 1])
    lens = [1]
    for s in steps:
        lens.append(lens[-1] * (R if s == 'R' else 1))
    T = len(steps)
    p = lens[-1] * rng.choice([1, 2])
    pq, pk, pm, pg = (rng.choice([.05, .2, .5, .8]) for _ in range(4))
    quiet, K, mild, big = set(), set(), set(), set()
    for lev in range(T + 1):
        for a in range(p // lens[lev]):
            w = (lev, a)
            if lev == T or rng.random() < pq:
                quiet.add(w)
            if lev == T or rng.random() < pk:
                K.add(w)
            if w in quiet or rng.random() < pm:
                mild.add(w)
            if rng.random() < pg:
                big.add(w)
    anc = lambda w: [(lev, w[1] * lens[w[0]] // lens[lev]) for lev in range(w[0], T + 1)]
    ref = {}; P = {}; Pm = {}
    for lev in range(T + 1):
        for a in range(p // lens[lev]):
            w = (lev, a); an = anc(w)
            ref[w] = next(x for x in an if x in K)
            P[w] = next(x for x in an if x in quiet)
            if w in quiet and lev < T:
                Pm[w] = next(x for x in an[1:] if x in quiet)
    Kp = {w for w in Pm if ref[w] != ref[Pm[w]]}
    sub = lambda w, v: v in anc(w)
    ws = [(0, a) for a in range(p)]
    dirty = {w: any(q in K or q in Kp for q in anc(w)
                    if q[1] * lens[q[0]] == w[1] or (q[1] + 1) * lens[q[0]] == w[1] + 1) for w in ws}
    loud = {w: w not in mild and w in big for w in ws}

    def Lpair(w, v):
        for x, y in ((w, v), (v, w)):
            if loud[x] and (y in mild or y not in big):
                return True
        return loud[w] and loud[v] and any((q in anc(w)) != (q in anc(v)) for q in set(anc(w)) | set(anc(v)) if q in quiet)
    fr = {w: 'K' if w not in quiet and ref[w] != ref[P[w]] else ('L' if loud[w] and ref[w] == ref[P[w]] else None) for w in ws}
    corr = {w: fr[w] is None for w in ws}; tilde = {w: w for w in ws}
    ntil = Counter()
    for i in range(p - 1):
        w, v = ws[i], ws[i + 1]
        if ref[w] != ref[v]:
            if not sub(w, ref[v]):
                corr[v] = True; cnt['R1'] += 1; assert dirty[v]
            else:
                corr[w] = True; tilde[w] = v; ntil[w] += 1; cnt['R2'] += 1
                assert dirty[w] and not sub(v, ref[w])
        else:
            if fr[w] == 'K' != fr[v]:
                assert dirty[v]
            if fr[v] == 'K' != fr[w]:
                assert dirty[w]
            if fr[w] == 'K' == fr[v]:
                assert P[w] == P[v]
            if P[w] != P[v] and fr[w] and fr[v]:
                cnt['R3 ' + fr[w] + fr[v]] += 1
                if fr[v] == 'L':
                    corr[v] = True
                else:
                    corr[w] = True; tilde[w] = v; ntil[w] += 1
    assert not ntil or max(ntil.values()) == 1
    # symbols: ('Z', i, ref) or ('A', previous symbol, i, P): one step of the strip W^i with the weight a(P)
    Y = [('Z', 0, ref[ws[0]])]
    for i, w in enumerate(ws):
        Y.append(('Z', i + 1, ref[tilde[w]]) if corr[w] else ('A', Y[-1], i, P[w]))
    for i, w in enumerate(ws):
        if not corr[w]:                                                             # (7.10)
            j = i
            while j > 0 and not corr[ws[j - 1]]:
                j -= 1
            grp = ws[j:i + 1]
            assert all(fr[g] for g in grp) and len({P[g] for g in grp}) == 1 and len({ref[g] for g in grp}) == 1
            y = Y[i + 1]
            for g in range(i, j - 1, -1):
                assert y[0] == 'A' and y[2] == g and y[3] == P[w]
                y = y[1]
            assert y == ('Z', j, ref[ws[j]])
            cnt['(7.10)'] += 1
        elif not dirty[w]:                                                          # (7.12)
            Q = ref[w]
            assert ref[P[w]] == Q and Y[i + 1] == ('Z', i + 1, Q) and tilde[w] == w
            N = Y[i] == ('Z', i, Q) and (not loud[w] or (i > 0 and Lpair(ws[i - 1], w)))
            M = False
            if i > 0 and not corr[ws[i - 1]]:
                j = i - 1
                while j > 0 and not corr[ws[j - 1]]:
                    j -= 1
                M = Lpair(ws[i - 1], w) and all(ref[g] == Q for g in ws[j:i]) and ref[P[ws[i - 1]]] == Q
            assert N or M
            cnt['(7.12) N' if N else '(7.12) M'] += 1


for _ in range(runs):
    instance()
print('seed', seed, 'runs', runs, 'ok', dict(cnt))
