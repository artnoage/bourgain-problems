"""Moves a coin of geohp.py away from the walls inside its component U_0: random geodesics up to the first event (256 bits); on each of them the point
with the largest smallest distance between neighbouring real levels is taken if this distance grows.  All moves stay before the first event, so the end
point lies in the same U_0.  Prints the end point as 32 decimal numbers (variable COIN of seg4), information on stderr.
usage: walkout.py seed special eps index nshots"""
import sys, random
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import ctx, arb
from geohp import haar, herm, special, normalise, unitarise, midmat, expi, Pt, shoot, word
ctx.prec = 256
seed, sp, eps, c, n = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = random.Random(1000003 * seed + 7919 * sp + 104729 * c + 11)
C = haar(rng) if sp == 0 else normalise(unitarise(midmat(special(sp) * expi(herm(rng), eps))))


def mingap(P):
    L = sorted(float(P.z[i].arg().mid()) for i in range(16) if P.kind[i] in "se")
    return min((L[(k + 1) % len(L)] - L[k]) % 6.283185307179586 for k in range(len(L)))


P = Pt(C)
r0, w0, g0 = P.r, word(P), mingap(P)
g, rg = g0, random.Random(77 + c)
for sh in range(n):
    H = herm(rg)
    e = shoot(P, H)
    best = None
    for f in (0.05, 0.12, 0.25, 0.4, 0.55, 0.7, 0.85):
        Q = Pt(midmat(P.C * expi(H, (e[1] * arb(f)).mid())))
        if Q.ok and Q.r == r0:
            m = mingap(Q)
            if m > g and (best is None or m > best[0]):
                best = (m, Q)
    if best:
        g, P = best[0], Pt(normalise(unitarise(best[1].C)))
w = word(P)
assert P.r == r0 and len(w) == len(w0) and w in w0 + w0
print("coin %d r %d: smallest distance of neighbouring letters %.2e -> %.2e after %d shots" % (c, r0, g0, g, n), file=sys.stderr)
print(" ".join("%.17g %.17g" % (float(P.C[i, j].real.mid()), float(P.C[i, j].imag.mid())) for i in range(4) for j in range(4)))
