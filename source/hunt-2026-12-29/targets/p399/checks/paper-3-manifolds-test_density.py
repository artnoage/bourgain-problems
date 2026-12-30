"""Adversarial test of Lemma 8.7: random patterns satisfying Lemma 8.1 and Lemma 8.2(c); windows, g(W), G, L, bad windows.
Checks (i) total length of bad windows other than W0 <= 36(G+L)+12(j0+an) [paper: j1-j0 <= 37(G+L)+12(j0+an)+w0],
(ii) sum g >= n/1300 - (L+an+j0), (iii) the partial claims about the classes."""
import random, sys
def gen(n, j0, an, NK, q0, rnd, mode):
    j1 = n-j0
    b = []; e = []; r = []
    cur = j0+rnd.randint(0, min(an, 3) if mode else an)
    budget = an-(cur-j0)
    while True:
        b.append(cur)
        lo = min(cur+NK, j1)
        L = rnd.choice([NK, NK, 2*NK, 5*NK, n//20, n//5, n])
        ee = min(j1, max(lo, cur+rnd.randint(NK, max(NK, L))))
        e.append(ee)
        k = len(b)
        if k == 1: r.append(rnd.choice([0, rnd.randint(0, cur), cur, rnd.randint(0, min(q0, cur))]))
        else:
            lo_r = b[-2]+1
            r.append(rnd.choice([lo_r, cur, rnd.randint(lo_r, cur), max(lo_r, min(cur, e[-2]+1)), max(lo_r, min(cur, e[-2])), max(lo_r,cur-rnd.randint(0,NK))]))
        if ee >= j1: break
        gap = rnd.choice([0, 0, 0, 1, rnd.randint(0, max(0, budget//4))])
        gap = min(gap, budget)
        nxt = ee+1+gap
        if nxt > j1 or (budget-gap >= j1-ee and rnd.random() < .2): break
        budget -= gap; cur = nxt
    return b, e, r
def types(b, e, r, j0, j1):
    K = len(b); t = {}
    for k in range(K):
        end = e[k] if k == K-1 else min(e[k], r[k+1])
        for j in range(b[k], end): t[j] = ('F', k+1)
        if k >= 1 and r[k] <= e[k-1]:
            for j in range(r[k], e[k-1]+1):
                assert j not in t, "overlap"
                t[j] = ('D', k+1)
    return [t.get(j, ('0', 0)) for j in range(j0, j1)]
def analyse(n, j0, an, q0, px, py):
    j1 = n-j0
    tx = types(*px, j0, j1); th = types(*py, j0, j1)
    ty = th[::-1]   # step (j,j+1) of y-levels -> step (n-j-1, n-j)
    # check order of reflection: step j (from j to j+1) of x corresponds to y-level step n-j-1
    b, e, r = px; bh, eh, rh = py
    # windows: cut where x-type or y-type interval changes. Intervals of constant type may be adjacent with same type '0' only
    W = []; i = 0; m = j1-j0
    while i < m:
        k = i
        while k < m and tx[k] == tx[i] and ty[k] == ty[i]: k += 1
        W.append((j0+i, j0+k, tx[i], ty[i])); i = k
    L = sum(1 for a, c in zip(tx, ty) if a[0] == '0' or c[0] == '0')
    sg = 0.0; G = 0; bad = 0; w0 = 0
    for (i, ip, a, c) in W:
        w = ip-i
        if a[0] == '0' or c[0] == '0': continue
        if a[0] == 'D' or c[0] == 'D': sg += w/2; G += w; continue
        k, l = a[1], c[1]; rk = r[k-1]; rl = rh[l-1]
        assert i >= rk and n-ip >= rl
        cand = [0]
        if rk >= q0: cand.append(w-(i-rk))
        if rl >= q0: cand.append(w-(n-ip-rl))
        gg = max(cand)/4
        if a == ('F', 1) and c == ('F', 1) and rk < q0 and rl < q0 and w >= .75*(j1-j0): gg = n/20
        sg += gg
        isbad = (rk < q0 or w < 2*(i-rk)) and (rl < q0 or w < 2*(n-ip-rl))
        if isbad:
            if rk < q0 and rl < q0:
                assert k == 1 and l == 1; w0 += w
            else: bad += w
        else: G += w
    return len(W), L, sg, G, bad, w0
def main(seed, trials):
    rnd = random.Random(seed); worst = 0; worst2 = 1e9; wi = None; cnt = 0; maxw = 0
    for t in range(trials):
        n = rnd.choice([200, 400, 1000, 3000]); q0 = rnd.choice([2, 3, 5]); j0 = rnd.randint(q0+1, max(q0+1, n//32)); NK = rnd.choice([4, 4, 5, 8, 20])
        an = rnd.choice([0, 1, n//200, n//50, n//10, n//4])
        px = gen(n, j0, an, NK, q0, rnd, rnd.random() < .5); py = gen(n, j0, an, NK, q0, rnd, rnd.random() < .5)
        # r_k >= ... for k>=2 automatically > b_{k-1} >= j0 >= q0
        m, L, sg, G, bad, w0 = analyse(n, j0, an, q0, px, py)
        assert m <= 3*len(px[0])+3*len(py[0])
        j1 = n-j0
        assert L+G+bad+w0 == j1-j0
        lhs = bad; rhs = 36*(G+L)+12*(j0+an)
        assert lhs <= rhs, (n, j0, an, px, py)
        if G+L+j0+an > 0: q = bad/(G+L+j0+an); 
        if q > worst: worst = q; wi = (n, j0, an, NK, q0, px, py, L, G, bad, w0)
        s = sg-(n/1300-(L+an+j0)); assert s >= -1e-9; cnt += 1
        # with optimisation one could also compare sum g with n
        if sg+L+an+j0 < worst2*n/1000: worst2 = (sg+L+an+j0)/n*1000
    print("patterns", cnt, " max bad/(G+L+j0+an) =", round(worst, 3), " min (sum g + L + an + j0)/n =", worst2/1000)
    print("worst:", wi)
main(int(sys.argv[1]) if len(sys.argv) > 1 else 0, int(sys.argv[2]) if len(sys.argv) > 2 else 40000)
