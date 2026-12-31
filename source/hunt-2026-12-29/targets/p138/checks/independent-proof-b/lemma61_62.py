# Random exact tests of Lemma 6.1 (6.1), (6.2) and of the coefficientwise claim in the proof of Lemma 6.2.
# Arithmetic is rational except for square roots in the domain conditions; there we work with squares of rationals.
from fractions import Fraction as Fr
import random, itertools, math
random.seed(4)

def monos(L, deg):
    out = []
    for m in itertools.product(range(deg + 1), repeat=L):
        if 1 <= sum(m) <= deg:
            out.append(m)
    return out

def test61(L, deg, trials):
    worst = {'6.1': 0.0, '6.2off': 0.0, '6.2diag': 0.0}
    M = monos(L, deg)
    for _ in range(trials):
        br = [Fr(1 + random.choice([0, 1, 3, 10, 50, 1000])) for _ in range(L)]   # <n>
        Xh = [Fr(1, random.choice([1, 2, 7, 50, 1000])) for _ in range(L)]         # hat X_n
        # random sparse series
        f = {m: Fr(random.randint(-9, 9), 1) for m in random.sample(M, min(len(M), random.randint(1, 12)))}
        # scale the coefficients so that they have comparable effect
        for m in f:
            s = Fr(1)
            for n in range(L):
                s *= Xh[n] ** m[n]
            f[m] = f[m] / s * Fr(random.choice([1, 3, 10, 30]))
        # sup of hat f^nu over the domain sum sqrt(X/Xh) <= 3/4 (all coefficients >=0, monotone): maximise on a grid of the simplex
        def fh(nu, r):  # r_n = sqrt(X_n/Xh_n)
            t = 0.0
            for m, c in f.items():
                w = float(br[nu]) if m[nu] == 1 else 1.0
                p = abs(float(c)) * w
                for n in range(L):
                    p *= (float(Xh[n]) * r[n] ** 2) ** m[n]
                t += p
            return t
        G = 8
        eps = 0.0
        for c in itertools.product(range(G + 1), repeat=L):
            if sum(c) == G:
                r = [0.75 * x / G for x in c]
                for nu in range(L):
                    eps = max(eps, fh(nu, r))
        # eps is a LOWER bound of the true sup, so the test is stronger than the lemma.
        if eps == 0:
            continue
        # point X*
        sq = [random.random() for _ in range(L)]
        s = sum(sq)
        sq = [min(0.125, 0.125 * x / s) for x in sq]     # sqrt(w_n), sum <= 1/8, so w_n<=1/64
        Xs = [random.choice([-1, 1]) * sq[n] ** 2 * float(Xh[n]) / float(br[n]) for n in range(L)]
        def d1(l):
            t = 0.0
            for m, c in f.items():
                if m[l] == 0: continue
                p = float(c) * m[l]
                for n in range(L):
                    e = m[n] - (n == l)
                    p *= Xs[n] ** e
                t += p
            return abs(t)
        def d2(l, n0):
            t = 0.0
            for m, c in f.items():
                e = list(m)
                p = float(c) * e[l]; e[l] -= 1
                if e[l] < 0: continue
                p *= e[n0]; e[n0] -= 1
                if e[n0] < 0: continue
                for n in range(L):
                    p *= Xs[n] ** e[n]
                t += p
            return abs(t)
        for l in range(L):
            worst['6.1'] = max(worst['6.1'], d1(l) / (2 ** 7 * eps / float(br[l] * Xh[l])))
            for n in range(L):
                b = 2 ** 9 * eps / float(Xh[l] * Xh[n])
                if l != n:
                    worst['6.2off'] = max(worst['6.2off'], d2(l, n) / (b / float(max(br[l], br[n]))))
                else:
                    worst['6.2diag'] = max(worst['6.2diag'], d2(l, n) / b)
    return worst

print('Lemma 6.1(b): max of (left side)/(right side), must be <= 1')
print(' L=2', test61(2, 5, 3000))
print(' L=3', test61(3, 4, 1500))

# Lemma 6.2: coefficientwise in X:  [d_l f]^nu re-expanded at X° (nu != l)  <=  d_l fhat^nu (X^sharp + X)
def polyshift(f, X0):
    out = {}
    for m, c in f.items():
        for j in itertools.product(*[range(a + 1) for a in m]):
            p = c
            for n, (a, b) in enumerate(zip(m, j)):
                p *= math.comb(a, b) * X0[n] ** (a - b)
            out[j] = out.get(j, Fr(0)) + p
    return out

def dl(f, l):
    return {tuple(a - (n == l) for n, a in enumerate(m)): c * m[l] for m, c in f.items() if m[l] > 0}

bad = 0; cnt = 0
for _ in range(3000):
    L = random.choice([2, 3])
    M = monos(L, 4)
    f = {m: Fr(random.randint(-9, 9)) for m in random.sample(M, random.randint(1, 8))}
    br = [Fr(random.choice([1, 2, 5, 11, 100])) for _ in range(L)]
    X0 = [Fr(random.choice([0, 0, 1, 2, 3]), random.choice([1, 5, 50])) for _ in range(L)]
    l = random.randrange(L)
    nu = random.choice([n for n in range(L) if n != l])
    new = polyshift(dl(f, l), X0)
    wt = lambda m: br[nu] if m[nu] == 1 else Fr(1)
    lhs = {m: abs(c) * wt(m) for m, c in new.items()}
    # remove the constant term on neither side: the claim includes it
    fh = {m: abs(c) * wt(m) for m, c in f.items()}
    Xs = [X0[n] * (br[nu] if n == nu else 1) for n in range(L)]
    rhs = polyshift(dl(fh, l), Xs)
    for m, c in lhs.items():
        cnt += 1
        if c > rhs.get(m, Fr(0)):
            bad += 1
print('Lemma 6.2, coefficientwise majorant: coefficients tested %d, violations %d' % (cnt, bad))
