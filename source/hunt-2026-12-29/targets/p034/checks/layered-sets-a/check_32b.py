"""Steps 1-3 of 3.2 with larger d (k = 2, 3), thresholds theta_2, theta_3 with theta_2*theta_3*d > 1, so that the final classes are large.
Also the cube argument of the second derivation on the final product."""
import itertools, math, random
from collections import defaultdict
import importlib, io, contextlib
random.seed(29)
with contextlib.redirect_stdout(io.StringIO()):
    import check_33
from check_33 import basis, add, mul, comb, overlap, red

def nzf(q): return (lambda x: x != 0) if q is None else (lambda x: x % q != 0)

def run(H, Hp, q, mods, c, cp, u, th2, th3, sampler=None):
    k = len(c); d = len(H); nz = nzf(q)
    val = lambda n: comb(list(n.values()), [Hp[j] for j in n], mods) if n else tuple([0] * len(mods))
    solp = {}
    if k == 2:
        for js in itertools.permutations(range(d), 2): solp.setdefault(comb(cp, [Hp[j] for j in js], mods), js)
    else:
        for js in itertools.permutations(range(d), k): solp.setdefault(comb(cp, [Hp[j] for j in js], mods), js)
    Om = {}
    for hs in itertools.permutations(range(d), k):
        s = comb([1] + [-x for x in c], [u] + [H[i] for i in hs], mods)
        if s in solp: Om[hs] = solp[s]
    eta1 = len(Om) / d ** k
    if eta1 < .02: return None
    Az = defaultdict(dict)
    for hs, js in Om.items():
        for i in range(k):
            z = mul(c[i], comb([1] + [-c[a] for a in range(k) if a != i], [u] + [H[hs[a]] for a in range(k) if a != i], mods), mods)
            n = {j: -c[i] * cp[b] for b, j in enumerate(js)}
            assert add(z, val(n), mods) == H[hs[i]]
            Az[z][hs[i]] = n
    U = set(); classes = []; J = 0
    while True:
        z, new = max(((z, [h for h in D if h not in U]) for z, D in Az.items()), key=lambda t: len(t[1]))
        if len(new) < eta1 / (4 * k) * d: break
        classes.append((new, z, {h: Az[z][h] for h in new}, 0, 0)); U |= set(new); J += 1
    assert J <= 4 * k / eta1 and sum(all(h in U for h in hs) for hs in Om) >= .75 * eta1 * d ** k - 1e-9
    nu = math.ceil(math.log(1 / th3) / th2); final = []; stack = classes[:]; yes = 0
    while stack:
        C, z, n, y, no = stack.pop(); assert y <= k and no <= nu
        pop = None
        if len(C) > th3 * d:
            cnt = defaultdict(int)
            for h in C:
                for ge in n[h].items(): cnt[ge] += 1
            for ge, t in cnt.items():
                if t >= th2 * len(C): pop = ge; break
        if pop is None: final.append((C, z, n)); continue
        g, e = pop; yes += 1
        Cy = [h for h in C if n[h].get(g) == e]; Cn = [h for h in C if n[h].get(g) != e]
        zy = add(z, mul(e, Hp[g], mods), mods); ny = {}
        for h in Cy: m = dict(n[h]); del m[g]; ny[h] = m; assert add(zy, val(m), mods) == H[h]
        stack.append((Cy, zy, ny, y + 1, no))
        if Cn: assert len(Cn) <= (1 - th2) * len(C) + 1e-9; stack.append((Cn, z, {h: n[h] for h in Cn}, y, no + 1))
    assert len(final) <= J * (k + nu + 1) ** (k + 1) and sorted(h for C, _, _ in final for h in C) == sorted(U)
    cl = {h: i for i, (C, _, _) in enumerate(final) for h in C}
    cnt = defaultdict(list)
    for hs in Om:
        if all(h in cl and len(final[cl[h]][0]) > th3 * d for h in hs): cnt[tuple(cl[h] for h in hs)].append(hs)
    if not cnt: return dict(eta1=eta1, J=J, note='only small classes')
    res = []
    for key, L in sorted(cnt.items(), key=lambda t: -len(t[1])):
        size = math.prod(len(final[i][0]) for i in key); good = 0
        zst = comb([1] + [-x for x in c], [u] + [final[i][1] for i in key], mods)
        def total(hs):
            tot = defaultdict(int)
            for b, j in enumerate(Om[hs]): tot[j] += cp[b]
            for a in range(k):
                for g, e in final[key[a]][2][hs[a]].items(): tot[g] += c[a] * e
            return tot
        nst = total(random.choice(L)); assert val(nst) == zst
        Nst = {g for g, x in nst.items() if nz(x)}
        first = set()
        for hs in L:
            t = total(hs); assert val(t) == zst
            assert all(not nz(t.get(g, 0) - nst.get(g, 0)) for g in set(t) | set(nst))
            sup = [set(final[key[a]][2][hs[a]]) for a in range(k)]
            if all(sup) and all(not (sup[a] & sup[b]) for a in range(k) for b in range(a)) and all(not (s & Nst) for s in sup):
                good += 1; first.add(hs[0]); assert k == len(Nst) + sum(map(len, sup)) and all(len(s) == 1 for s in sup)
        # cubes (second derivation)
        Ls = set(L); cg = ct = 0
        for _ in range(4000):
            h0 = [random.choice(final[i][0]) for i in key]; h1 = [random.choice(final[i][0]) for i in key]
            pts = [tuple(h0)] + [tuple(h0[:i] + [h1[i]] + h0[i + 1:]) for i in range(k)]
            if not all(p in Ls for p in pts): continue
            ct += 1
            sup = [set(final[key[a]][2][h[a]]) for a in range(k) for h in (h0, h1)]
            if all(sup) and all(not (sup[a] & sup[b]) for a in range(2 * k) for b in range(a)):
                cg += 1; assert all(len(s) == 1 for s in sup)
                N0 = {j: cp[b] for b, j in enumerate(Om[pts[0]])}
                for i in range(k):
                    Ni = {j: cp[b] for b, j in enumerate(Om[pts[i + 1]])}
                    M = defaultdict(int)
                    for g, e in final[key[i]][2][h1[i]].items(): M[g] += e
                    for g, e in final[key[i]][2][h0[i]].items(): M[g] -= e
                    assert all(not nz(Ni.get(g, 0) - N0.get(g, 0) + c[i] * M.get(g, 0)) for g in range(d))
                    A = sum(1 for g in M if nz(N0.get(g, 0))); B = sum(1 for g in M if nz(Ni.get(g, 0))); assert A == B == 1 and len(M) == 2
        ovl = len(first)
        res.append((round(len(L) / size, 2), round(good / size, 2), len(Nst), [len(final[i][0]) for i in key], ct, cg, ovl))
    ov = overlap(H, Hp, mods)
    for r in res: assert r[6] <= 2 * ov          # each sign class of first coordinates gives an overlap
    return dict(eta1=round(eta1, 3), J=J, splits=yes, final=len(final), products=len(res), best=res[0], ov=ov)

tot = 0; nontriv = 0
for q in (2, 3, 4, None):
    for k, d, th2, th3 in ((2, 120, .15, .1), (2, 90, .2, .1), (3, 24, .3, .2)):
        for C in (1, 2, 3):
            for rep in range(4):
                n = d + 6; mods = [q or 0] * n; Hp = basis(n, d); new = basis(n, 6, d)
                z = []
                for i in range(C):
                    v = red([0] * n, mods)
                    for g in random.sample(Hp, random.randint(0, 2 if k == 3 else 1)): v = add(v, mul(random.choice((1, -1)), g, mods), mods)
                    if random.random() < .5: v = add(v, random.choice(new), mods)
                    z.append(v)
                perm = list(range(d)); random.shuffle(perm); sg = random.choice((1, -1)); H = []
                for i in range(d):
                    h = add(z[i % C], mul(sg, Hp[perm[i]], mods), mods)
                    while h in H: h = add(h, random.choice(new + Hp), mods)
                    H.append(h)
                c = [1, -1, 1][:k]; cp = [-sg * x for x in c]
                cand = set()
                for t in itertools.product(range(C), repeat=k):
                    cand.add(comb(c, [z[i] for i in t], mods))
                # shift u by differences of elements of H' too: produces nonempty N*
                extra = set()
                for w in list(cand)[:3]:
                    extra.add(add(w, add(random.choice(Hp), mul(-1, random.choice(Hp), mods), mods), mods))
                for u in list(cand)[:4] + list(extra)[:1]:
                    r = run(H, Hp, q, mods, c, cp, u, th2, th3); tot += 1
                    if r and 'best' in r:
                        nontriv += r['best'][1] > 0
                        if rep == 0: print(f"type {q} k={k} d={d} C={C}: {r}")
print("runs:", tot, " with good tuples:", nontriv, "- all assertions hold")
print("columns of 'best': density of Omega in P, proportion of good tuples, |N*|, class sizes, cubes with all vertices in Omega (of 4000), of these with disjoint nonempty supports, number of first coordinates found")
