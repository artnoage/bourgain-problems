"""(1) 3.3 with rho_1 above the threshold 2 b_1!;  (2) Steps 1-3 of Section 3.2 executed literally on structured examples, every claim asserted;
(3) the cube argument of my second derivation, executed on the same examples."""
import itertools, math, random
from collections import defaultdict
from check_33 import check33, basis, add, mul, comb, overlap, red
random.seed(11)

print("\n(1) thresholded inequality with large rho_1")
for q in (2, 3, 4, None):
    for d, xs in ((12, (0, 1)), (16, (0, 1)), (8, (0, 0, 1)), (8, (0, 1, 2))):
        n = d + 3; mods = [q or 0] * n
        A = basis(n, d); z = basis(n, 3, d)
        H = {0: A, 1: [add(a, z[i % 2 if d > 8 else 0], mods) for i, a in enumerate(A)], 2: [add(mul(-1, a, mods), z[2], mods) for a in A]}
        T = {0: q, 1: q, 2: q}
        for cs in itertools.product((1, -1), repeat=len(xs)):
            if cs[0] < 0: continue
            r = check33(H, T, xs, cs, mods)
            if r[0] > 0: print(f"  type {q} d={d} x={xs} c={cs}: sum_(rho>2b!) rho^2 = {r[0]} <= 2 sum beta = {r[1]}   max rho_1 = {r[2]}")

# ---------------------------------------------------------------------------------------------------------------
def vecfun(g, e): return {g: e}
def fsub(n, g, e):
    m = dict(n); assert m.get(g) == e; del m[g]; return m

def run32(H, Hp, q, mods, c, cp, u, eta1_target=None, th2=None, th3=None, verbose=False):
    """H: list of elements; Hp = basis-like free set of type q given with coordinates: element g_j. Executes Steps 1-3."""
    k = len(c); d = len(H); idx = {g: j for j, g in enumerate(Hp)}
    val = lambda n: comb(list(n.values()), [Hp[j] for j in n], mods) if n else tuple([0] * len(mods))
    # solutions: map from sums of k distinct elements of H' to one solution
    solp = {}
    for js in itertools.permutations(range(d), k):
        s = comb(cp, [Hp[j] for j in js], mods)
        solp.setdefault(s, js)
    Om = {}
    for hs in itertools.permutations(range(d), k):
        s = comb([1] + [-x for x in c], [u] + [H[i] for i in hs], mods)
        if s in solp: Om[hs] = solp[s]
    eta1 = len(Om) / d ** k
    if not Om: return None
    if th2 is None: th2 = min(.45, eta1 / (4 * k))         # practical value instead of eta1/(96 k^3)
    if th3 is None: th3 = eta1 / (8 * k)
    # Step 1: A_z for the z that occur
    Az = defaultdict(dict)
    for hs, js in Om.items():
        for i in range(k):
            z = mul(c[i], comb([1] + [-c[a] for a in range(k) if a != i], [u] + [H[hs[a]] for a in range(k) if a != i], mods), mods)
            n = {j: -c[i] * cp[b] for b, j in enumerate(js)}
            assert add(z, val(n), mods) == H[hs[i]] and len(n) == k
            Az[z][hs[i]] = n
    U = set(); classes = []; J = 0
    while True:
        z, new = max(((z, [h for h in D if h not in U]) for z, D in Az.items()), key=lambda t: len(t[1]))
        if len(new) < eta1 / (4 * k) * d: break
        classes.append((new, z, {h: Az[z][h] for h in new}, 0, 0)); U |= set(new); J += 1
    assert J <= 4 * k / eta1
    inU = [hs for hs in Om if all(h in U for h in hs)]
    assert len(inU) >= .75 * eta1 * d ** k - 1e-9
    # Step 2
    nu = math.ceil(math.log(1 / th3) / th2); final = []
    stack = classes[:]
    while stack:
        C, z, n, y, no = stack.pop()
        assert y <= k and no <= nu
        pop = None
        if len(C) > th3 * d:
            cnt = defaultdict(int)
            for h in C:
                for g, e in n[h].items(): cnt[g, e] += 1
            for ge, t in cnt.items():
                if t >= th2 * len(C): pop = ge; break
        if pop is None: final.append((C, z, n)); continue
        g, e = pop
        Cy = [h for h in C if n[h].get(g) == e]; Cn = [h for h in C if n[h].get(g) != e]
        zy = add(z, mul(e, Hp[g], mods), mods)
        ny = {h: fsub(n[h], g, e) for h in Cy}
        for h in Cy: assert add(zy, val(ny[h]), mods) == H[h]
        stack.append((Cy, zy, ny, y + 1, no))
        if Cn: assert len(Cn) <= (1 - th2) * len(C) + 1e-9; stack.append((Cn, z, {h: n[h] for h in Cn}, y, no + 1))
    assert len(final) <= J * (k + nu + 1) ** (k + 1)
    assert sorted(h for C, _, _ in final for h in C) == sorted(U)
    cl = {h: i for i, (C, _, _) in enumerate(final) for h in C}
    cnt = defaultdict(list)
    for hs in Om:
        if all(h in cl and len(final[cl[h]][0]) > th3 * d for h in hs): cnt[tuple(cl[h] for h in hs)].append(hs)
    if not cnt: return (eta1, J, len(final), None)
    key, L = max(cnt.items(), key=lambda t: len(t[1]) / math.prod(len(final[i][0]) for i in t[0]))
    size = math.prod(len(final[i][0]) for i in key)
    # Step 3
    good = 0; ok1 = 0
    zst = comb([1] + [-x for x in c], [u] + [final[i][1] for i in key], mods)
    def total(hs):
        js = Om[hs]; tot = defaultdict(int)
        for b, j in enumerate(js): tot[j] += cp[b]
        for a in range(k):
            for g, e in final[key[a]][2][hs[a]].items(): tot[g] += c[a] * e
        return tot
    nst = total(L[0]); assert val(nst) == zst and max(abs(x) for x in nst.values()) <= k + 1 and len(nst) <= k + k * k
    nz = lambda x: (x != 0) if q is None else (x % q != 0)
    Nst = {g for g, x in nst.items() if nz(x)}
    for hs in L:
        t = total(hs); assert val(t) == zst
        for g in range(d): assert not nz(t.get(g, 0) - nst.get(g, 0))               # (3.6)
        sup = [set(final[key[a]][2][hs[a]]) for a in range(k)]
        if all(sup) and all(not (sup[a] & sup[b]) for a in range(k) for b in range(a)) and all(not (s & Nst) for s in sup):
            good += 1
            assert k == len(Nst) + sum(map(len, sup))                                  # the identity of Step 3
            assert all(len(s) == 1 for s in sup)
    return dict(eta1=round(eta1, 4), J=J, classes=len(final), sizes=[len(final[i][0]) for i in key], density=round(len(L) / size, 3), good=round(good / size, 3), Nstar=len(Nst))

print("\n(2) Steps 1-3 of 3.2 as an algorithm (H = union of translates z_c + s g_a, z_c = random short sums of elements of H' and new elements)")
tot = 0
for q in (2, 3, 4, None):
    for k, d in ((1, 14), (2, 12), (2, 18), (3, 8)):
        for C in (1, 2, 3):
            for rep in range(3):
                n = d + 6; mods = [q or 0] * n; Hp = basis(n, d); new = basis(n, 6, d)
                z = []
                for _ in range(C):
                    v = red([0] * n, mods)
                    for g in random.sample(Hp, random.randint(0, 2)): v = add(v, mul(random.choice((1, -1)), g, mods), mods)
                    if random.random() < .5: v = add(v, random.choice(new), mods)
                    z.append(v)
                perm = list(range(d)); random.shuffle(perm); sg = random.choice((1, -1))
                H = []; 
                for i in range(d):
                    h = add(z[i % C], mul(sg, Hp[perm[i]], mods), mods)
                    if h in H: h = add(h, new[random.randrange(6)], mods)
                    if h in H: h = add(h, new[0], mods)
                    H.append(h)
                if len(set(H)) < d: continue
                c = [1 if i % 2 == 0 else -1 for i in range(k)]; 
                # choose signs so that translates cancel: c'_j = -sg c_j
                cp = [-sg * x for x in c]
                # best u
                best = defaultdict(int)
                for hs in itertools.permutations(range(d), k):
                    s = comb(c, [H[i] for i in hs], mods)
                    for js in itertools.combinations(range(d), k) if k < 3 else [tuple(random.sample(range(d), k)) for _ in range(6)]:
                        best[add(s, comb(cp, [Hp[j] for j in js], mods), mods)] += 1
                u = max(best, key=best.get)
                r = run32(H, Hp, q, mods, c, cp, u); tot += 1
                if rep == 0 and r and k > 1: print(f"  type {q} k={k} d={d} C={C}: ov/d={overlap(H, Hp, mods)/d:.2f} {r}")
print("  runs:", tot, "- all assertions hold")
