"""Second derivation of Lemma 8.7: each bad window W != W0 lies in I_W with |I_W cap U+| >= |I_W|/9."""
import random, sys
from importlib import util
spec = util.spec_from_file_location("td", "test_density.py")
src = open("test_density.py").read().rsplit("main(int", 1)[0]
ns = {}; exec(compile(src, "td", "exec"), ns)
gen, types = ns["gen"], ns["types"]
def run(seed, trials):
    rnd = random.Random(seed); worst = 1.0; nb = 0; worst_tot = 0
    for _ in range(trials):
        n = rnd.choice([200, 400, 1000]); q0 = rnd.choice([2, 3, 5]); j0 = rnd.randint(q0+1, max(q0+1, n//32)); NK = rnd.choice([4, 5, 8, 20])
        an = rnd.choice([0, 1, n//200, n//50, n//10, n//4]); j1 = n-j0
        b, e, r = gen(n, j0, an, NK, q0, rnd, rnd.random() < .5); bh, eh, rh = gen(n, j0, an, NK, q0, rnd, rnd.random() < .5)
        tx = types(b, e, r, j0, j1); ty = types(bh, eh, rh, j0, j1)[::-1]
        U = [False]*n
        for s in range(0, j0+an): U[s] = True; U[n-1-s] = True
        W = []; i = 0; m = j1-j0
        while i < m:
            k = i
            while k < m and tx[k] == tx[i] and ty[k] == ty[i]: k += 1
            W.append((j0+i, j0+k, tx[i], ty[i])); i = k
        bad = []; GL = 0; w0 = 0
        for (i, ip, a, c) in W:
            w = ip-i
            isbad = False
            if a[0] == 'F' and c[0] == 'F':
                rk = r[a[1]-1]; rl = rh[c[1]-1]
                isbad = (rk < q0 or w < 2*(i-rk)) and (rl < q0 or w < 2*(n-ip-rl))
                if isbad:
                    if rk < q0 and rl < q0: w0 += w; continue
                    bad.append((i, ip, rk, rl))
            if not isbad:
                GL += w
                for s in range(i, ip): U[s] = True
        for (i, ip, rk, rl) in bad:
            best = 0
            if rk >= q0: I = (rk, ip); f1 = sum(U[I[0]:I[1]])/(I[1]-I[0]); assert f1 >= 1/9, (i, ip, rk, f1); worst = min(worst, f1)
            if rl >= q0: I = (i, n-rl); f2 = sum(U[I[0]:I[1]])/(I[1]-I[0]); assert f2 >= 1/9, (i, ip, rl, f2); worst = min(worst, f2)
            nb += 1
        tot = sum(ip-i for i, ip, _, _ in bad)
        assert tot <= 18*(GL+2*(j0+an))
        assert j1-j0 == tot+GL+w0
        worst_tot = max(worst_tot, tot/(GL+2*(j0+an)))
    print("bad windows tested", nb, " min density of U+ in I_W:", round(worst, 4), " (claim >= 0.1111);  max bad/|U+| =", round(worst_tot, 3))
run(int(sys.argv[1]), int(sys.argv[2]))
