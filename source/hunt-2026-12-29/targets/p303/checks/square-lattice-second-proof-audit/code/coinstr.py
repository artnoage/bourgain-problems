"""prints the coin (seed, special, eps, index) of geohp.py as 32 decimal numbers for the variable COIN of seg3/seg4"""
import sys, random
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import ctx
from geohp import haar, herm, special, normalise, unitarise, midmat, expi
ctx.prec = 256
seed, sp, eps, c = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = random.Random(1000003 * seed + 7919 * sp + 104729 * c + 11)
C = haar(rng) if sp == 0 else normalise(unitarise(midmat(special(sp) * expi(herm(rng), eps))))
print(" ".join("%.17g %.17g" % (float(C[i, j].real.mid()), float(C[i, j].imag.mid())) for i in range(4) for j in range(4)))
