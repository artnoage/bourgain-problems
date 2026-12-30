"""High precision check of the ends of lifted segments (output of seg4 with PRINTC=1).
PREV = last coin of the segment with smallest relative gap > 1e-5, FINAL = last coin.  The geodesic from PREV through FINAL is followed with
geohp.py up to the first event; PREV must have the same number r of real levels and the same cyclic word as the start coin.
usage: nearfold.py file"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import acb, acb_mat, ctx
from geohp import *
ctx.prec = 256


def coin(l):
    v = [float(x) for x in l.split()[1:]]
    return normalise(unitarise(acb_mat([[acb(v[8 * i + 2 * j], v[8 * i + 2 * j + 1]) for j in range(4)] for i in range(4)])))


def direction(A, B):
    """H, d with B = A exp(i d H), |H| = 1, for B near A"""
    X = dagger(A) * B
    one = acb_mat([[acb(1 if i == j else 0) for j in range(4)] for i in range(4)])
    E = X - one
    L, p = E, E
    for k in range(2, 80):
        p = midmat(p * E)
        L = L + p * acb(((-1) ** (k + 1)) / arb(k))
    H = midmat(L * acb(0, -1))
    H = midmat((H + dagger(H)) * acb(0.5))
    t = sum((H[i, i] for i in range(4)), acb(0)) / 4
    H = midmat(acb_mat([[H[i, j] - (t if i == j else 0) for j in range(4)] for i in range(4)]))
    n = sum((abs(H[i, j]) ** 2 for i in range(4) for j in range(4)), arb(0)).sqrt()
    return midmat(H * acb(1 / n)), n


def cyclic(a, b):
    return len(a) == len(b) and a in b + b


L = open(sys.argv[1]).read().split("\n")
tar = [x.strip().split(":")[0] for x in L if x.startswith("  target") and " : " in x]
pr = [x for x in L if x.startswith("  PREV")]
fi = [x for x in L if x.startswith("  FINAL")]
for k in range(len(pr)):
    try:
        A, B = coin(pr[k]), coin(fi[k])
        P = Pt(A)
        Q = Pt(B)
        H, n = direction(A, B)
        e = shoot(P, H)
        print("%-28s PREV r %d %s, FINAL r %s, distance %.2e; first event on the geodesic: %s at %.2e, relative gap %.1e, ratio-1 %.1e" % (tar[k] if k < len(tar) else "", P.r, word(P), getattr(Q, "r", "?"), float(n), e[0], float(e[1]), e[2] if e[2] is not None else 0, (e[3] - 1) if e[3] is not None else 0), flush=True)
    except Exception as x:
        print("segment", k, "failed:", x)
