"""The second proof of T(2,2k,eta) (AUDIT-LAYERED-SETS-A.md, Section 6) executed as an algorithm: (A) dense product of classes by Cauchy-Schwarz,
(B) density increment with threshold kappa, (C) cubes. Every inequality and identity of the text is asserted (exact rationals for densities)."""
import itertools, math, random, sys, io, contextlib
from collections import defaultdict
from fractions import Fraction as Fr
random.seed(11)
with contextlib.redirect_stdout(io.StringIO()):
    import check_33
from check_33 import basis, add, mul, comb, overlap, red

def nzf(q): return (lambda x: x != 0) if q is None else (lambda x: x % q != 0)

def second_proof(H, Hp, q, mods, c, cp, u, kappa, cubes=3000):
    k = len(c); d = len(H); nz = nzf(q)
    val = lambda n: comb(list(n.values()), [Hp[j] for j in n], mods) if n else tuple([0] * len(mods))
    sol = {}
    for js in itertools.permutations(range(d), k): sol.setdefault(comb(cp, [Hp[j] for j in js], mods), js)
    Om = {}
    for hs in itertools.permutations(range(d), k):
        s = comb([1] + [-x for x in c], [u] + [H[i] for i in hs], mods)
        if s in sol: Om[hs] = sol[s]
    if not Om: return None
    N = {y: {j: cp[b] for b, j in enumerate(js)} for y, js in Om.items()}
    for y in Om: assert add(comb(c, [H[i] for i in y], mods), val(N[y]), mods) == red(u, mods)          # (S1)
    eta1 = Fr(len(Om), d ** k); delta = eta1
    C = [set(range(d)) for _ in range(k)]; z = [None] * k; nn = [None] * k
    dens = lambda D: Fr(sum(all(y[i] in D[i] for i in range(k)) for y in Om), math.prod(len(x) for x in D))
    # (A)
    for i in range(k):
        inside = [y for y in Om if all(y[a] in C[a] for a in range(k))]
        sec = defaultdict(set)
        for y in inside: sec[y[:i] + y[i + 1:]].add(y[i])
        w = defaultdict(int)
        for y in inside: w[y[i]] += 1
        size = math.prod(len(x) for x in C)
        best = max(sec, key=lambda yp: sum(w[h] for h in sec[yp]))
        quot = Fr(sum(w[h] for h in sec[best]), size)
        # the average over y' (computed exactly) is d^{-1} sum w^2 >= density^2
        others = size // d
        avg = Fr(sum(sum(w[h] for h in S) for S in sec.values()), size * others)
        assert avg == sum(Fr(x, others) ** 2 for x in w.values()) / d and avg >= Fr(len(inside), size) ** 2 and quot >= avg
        yp = best; C[i] = set(sec[yp]); full = list(yp[:i]) + [None] + list(yp[i:])
        z[i] = mul(c[i], comb([1] + [-c[a] for a in range(k) if a != i], [u] + [H[full[a]] for a in range(k) if a != i], mods), mods)
        nn[i] = {}
        for h in C[i]:
            y = tuple(h if a == i else full[a] for a in range(k)); nn[i][h] = {j: -c[i] * e for j, e in N[y].items()}
            assert add(z[i], val(nn[i][h]), mods) == H[h]
        delta = delta ** 2
        assert Fr(len(C[i]), d) >= delta and dens(C) >= delta
    deltak = delta; assert deltak == eta1 ** (2 ** k)
    sizeA = [len(x) for x in C]
    # (B)
    yes = [0] * k; no = 0; start = dens(C); cur = start; lower = Fr(1)
    while True:
        found = None
        for i in range(k):
            cnt = defaultdict(int)
            for h in C[i]:
                for ge in nn[i][h].items(): cnt[ge] += 1
            for ge, t in cnt.items():
                if Fr(t, len(C[i])) >= kappa: found = (i, ge, Fr(t, len(C[i]))); break
            if found: break
        if not found: break
        i, (g, e), t = found
        Y = {h for h in C[i] if nn[i][h].get(g) == e}; Z = C[i] - Y
        DY = C[:i] + [Y] + C[i + 1:]
        if dens(DY) >= cur / 2:
            yes[i] += 1; assert yes[i] <= k and Fr(len(Y), len(C[i])) >= kappa
            C[i] = Y; z[i] = add(z[i], mul(e, Hp[g], mods), mods); nn[i] = {h: {j: x for j, x in nn[i][h].items() if j != g} for h in Y}
            lower *= Fr(1, 2)
        else:
            no += 1; assert t < 1 and Fr(len(Z), len(C[i])) >= cur / 2
            DZ = C[:i] + [Z] + C[i + 1:]; new = dens(DZ)
            assert new >= cur * (1 - t / 2) / (1 - t) >= cur * (1 + t / 2) >= cur * (1 + Fr(kappa) / 2)
            C[i] = Z; nn[i] = {h: nn[i][h] for h in Z}; lower *= 1 + Fr(kappa) / 2
        for h in C[i]: assert add(z[i], val(nn[i][h]), mods) == H[h]
        cur = dens(C); assert cur >= start * lower and cur >= Fr(1, 2 ** (k * k)) * deltak
    dstar = Fr(1, 2 ** (k * k)) * deltak
    R = math.log(1 / dstar) / math.log(1 + kappa / 2); assert no <= R + 1e-9 and sum(yes) <= k * k
    # (C)
    Cl = [sorted(x) for x in C]; ct = good = 0; first = defaultdict(set)
    for _ in range(cubes):
        h0 = [random.choice(x) for x in Cl]; h1 = [random.choice(x) for x in Cl]
        pts = [tuple((h0, h1)[w[i]][i] for i in range(k)) for w in itertools.product((0, 1), repeat=k)]
        if not all(p in Om for p in pts): continue
        ct += 1
        S = [set(nn[i][h[i]]) for i in range(k) for h in (h0, h1)]
        if not all(S) or any(S[a] & S[b] for a in range(2 * k) for b in range(a)): continue
        good += 1; N0 = N[tuple(h0)]
        for i in range(k):
            Ni = N[tuple(h0[:i] + [h1[i]] + h0[i + 1:])]
            M = defaultdict(int)
            for g, e in nn[i][h1[i]].items(): M[g] += e
            for g, e in nn[i][h0[i]].items(): M[g] -= e
            f = {g: Ni.get(g, 0) - N0.get(g, 0) + c[i] * M.get(g, 0) for g in set(Ni) | set(N0) | set(M)}
            assert not any(val(f)) and max(map(abs, f.values())) <= 3 and not any(nz(x) for x in f.values())     # (S3)
            A0 = sum(nz(N0.get(g, 0)) for g in M); A1 = sum(nz(Ni.get(g, 0)) for g in M)
            assert A0 == A1 == 1 and len(M) == 2
        assert all(len(s) == 1 for s in S)
        (g, e), = nn[0][h0[0]].items(); assert H[h0[0]] == add(z[0], mul(e, Hp[g], mods), mods); first[e].add(h0[0])
    ovl = max((len(x) for x in first.values()), default=0)
    ov = overlap(H, Hp, mods); assert ovl <= ov
    return dict(eta1=round(float(eta1), 3), A=sizeA, densA=round(float(start), 2), yes=sum(yes), no=no, B=[len(x) for x in C], densB=round(float(cur), 2), cubes=ct, good=good, found=ovl, ov=ov)

if __name__ == "__main__":
    tot = nontriv = steps_no = steps_yes = 0
    for q in (2, 3, 4, 5, 6, 8, None):
        for k, d, kappa in ((2, 60, .12), (2, 40, .2), (3, 16, .3)):
            for Cn in (1, 2, 3, 4):
                for rep in range(4):
                    n = d + 6; mods = [q or 0] * n; Hp = basis(n, d); new = basis(n, 6, d); zz = []
                    for i in range(Cn):
                        v = red([0] * n, mods)
                        for g in random.sample(Hp, random.randint(0, k)): v = add(v, mul(random.choice((1, -1)), g, mods), mods)
                        if random.random() < .5: v = add(v, random.choice(new), mods)
                        zz.append(v)
                    perm = list(range(d)); random.shuffle(perm); sg = random.choice((1, -1)); H = []
                    for i in range(d):
                        h = add(zz[i % Cn] if rep % 2 == 0 else zz[min(int(random.expovariate(1)), Cn - 1)], mul(sg, Hp[perm[i]], mods), mods)
                        while h in H: h = add(h, random.choice(new + Hp), mods)
                        H.append(h)
                    c = [1, -1, 1][:k] if rep < 2 else [1] * k; cp = [-sg * x for x in c]
                    cand = sorted({comb(c, [zz[i] for i in t], mods) for t in itertools.product(range(Cn), repeat=k)})
                    random.shuffle(cand)
                    for u in cand[:3]:
                        r = second_proof(H, Hp, q, mods, c, cp, u, Fr(kappa).limit_denominator(100)); 
                        if r is None: continue
                        tot += 1; nontriv += r['good'] > 0; steps_no += r['no']; steps_yes += r['yes']
                        if rep == 0 and u == cand[0]: print(f"type {q} k={k} d={d} C={Cn}: {r}", flush=True)
    print("runs:", tot, " with good cubes:", nontriv, " yes steps:", steps_yes, " no steps:", steps_no, "- all assertions hold")
