# Random / hill-climbing test of the combinatorial Lemma 6.2 of GAP-H3.md.
# Patterns are generated directly from the constraints (6.1),(6.2) and the definition of the types.
import random, sys
from fractions import Fraction as Fr
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def rand_pattern(j0, j1, s1, dens):
    # returns list of (b,e,r)
    pat = []
    b = j0 + (random.randint(0, 2) if random.random() < .3 else 0)
    prev_b = None
    while True:
        e = min(j1, b + s1 + int(random.expovariate(1 / dens)))
        if prev_b is None:
            r = random.choice([0, random.randint(0, b), b])
        else:
            r = random.choice([prev_b + 1, b, random.randint(prev_b + 1, b)])
        pat.append((b, e, r))
        if e >= j1: break
        prev_b = b
        gap = 1 + (random.randint(0, 3) if random.random() < .2 else 0)
        nb = e + gap
        if nb > j1: break
        b = nb
    return pat

def types(pat, j0, j1):
    # type of each step (j,j+1), j0<=j<j1
    t = {j: ('N', 0) for j in range(j0, j1)}
    K = len(pat)
    for k in range(K):
        b, e, r = pat[k]
        end = e if k == K - 1 else min(e, pat[k + 1][2])
        for j in range(b, end): 
            assert t[j][0] == 'N'; t[j] = ('S', k)
        if k >= 1:
            pe = pat[k - 1][1]
            if r <= pe:
                for j in range(r, pe + 1):
                    assert t[j][0] == 'N', (pat, j); t[j] = ('D', k)
    return t

def analyse(px, py, n, j0, r0):
    j1 = n - j0
    tx = types(px, j0, j1); ty0 = types(py, j0, j1)
    # reflect y: step (j,j+1) for y-levels <-> step (n-j-1,n-j)
    ty = {n - j - 1: v for j, v in ty0.items()}
    ends = [j0]
    for j in range(j0 + 1, j1):
        if tx[j] != tx[j - 1] or ty[j] != ty[j - 1]: ends.append(j)
    ends.append(j1)
    sg = Fr(0); G = 0; LN = 0; bad = 0; W0 = 0
    for i, i2 in zip(ends, ends[1:]):
        w = i2 - i; a, b = tx[i], ty[i]
        if a[0] == 'N' or b[0] == 'N': LN += w; continue
        if a[0] == 'D' or b[0] == 'D': sg += Fr(w, 2); G += w; continue
        rk = px[a[1]][2]; rl = py[b[1]][2]
        g = Fr(0)
        if rk >= r0: g = max(g, Fr(w - (i - rk), 4))
        if rl >= r0: g = max(g, Fr(w - (n - rl - i2), 4))
        if g >= Fr(w, 8): G += w; sg += g
        else:
            if rk < r0 and rl < r0:
                assert W0 == 0 and a[1] == 0 and b[1] == 0
                W0 = w
            else: bad += w; sg += g
    lossx = max(0, px[0][0] - px[0][2]) if px[0][2] >= r0 else 0
    lossy = max(0, py[0][0] - py[0][2]) if py[0][2] >= r0 else 0
    # check (6.4)
    for pat, t in ((px, tx),):
        for k in range(1, len(pat)):
            for j in range(pat[k][2], pat[k][0]): assert t[j][0] in 'DN'
    return sg, G, LN, bad, W0, lossx + lossy

def main():
    worst = Fr(0); arg = None; cnt = 0
    r0 = 2
    for trial in range(400000):
        n = random.randint(12, 80); j0 = random.randint(2, max(2, n // 32 + 2)); j1 = n - j0
        s1 = random.randint(2, 6); d = random.choice([.5, 2, 5, 15, 40])
        px = rand_pattern(j0, j1, s1, d); py = rand_pattern(j0, j1, s1, random.choice([.5, 2, 5, 15, 40]))
        sg, G, LN, bad, W0, loss = analyse(px, py, n, j0, r0)
        assert G + LN + bad + W0 == j1 - j0
        assert 8 * sg >= G
        # the explicit form proved in the text: bad <= 36(G+LN) + 12*(j0+alpha n)-type term (loss counts b1-r1)
        assert bad <= 36 * (G + LN) + 12 * loss, (px, py, n, j0)
        den = G + LN + loss
        if bad and den:
            q = Fr(bad, den)
            if q > worst: worst = q; arg = (px, py, n, j0, G, LN, bad, W0, loss)
        elif bad and not den: print('VIOLATION', px, py, n, j0); return
        cnt += 1
    print('patterns tested', cnt, 'worst bad/(G+LN+loss) =', float(worst)); print(arg)
main()
