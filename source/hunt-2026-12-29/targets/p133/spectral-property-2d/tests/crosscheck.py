"""Not part of the proof.  The first program with the delta of the second one, delta = 261/5120: the enclosures of (phi,f) must overlap with those in
out_sp2_second.txt (there the right side in (B') has the factor 20, so (phi,f) has the factor 400)."""
import os
import re
import sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, ".."))
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
import verify_sp2 as v

ctx.prec = 300
delta = fmpq(261, 5120)
beta = arb(fmpq(v.M0, 10**50)).union(arb(fmpq(v.M0+1, 10**50)))
print("delta =", delta)
q, dq, positive, S, steps, table = v.sweep(beta, delta, v.PROBLEMS)
v.tails_and_conclusion(q, S, delta)
second, bad = open(os.path.join(here, "..", "out_sp2_second.txt")).read(), len(v.FAILED)
for name, k, l, g in v.PROBLEMS[:3]:
    Winf, Xinf, IW, IX, _, _ = v.tail(S[name], k, l, g, q, delta)
    K = (IX-Xinf/Winf*IW)*(400 if name == "B" else 1)
    lo, hi = (Fr(x) for x in re.search(rf"\({name}'\) \(phi,f\) in \[(\S+), (\S+)\],", second).groups())
    unit = Fr(1, 10**8)*max(abs(lo), abs(hi))                      # the printed decimals are truncated
    lo, hi = lo-unit, hi+unit
    other = arb(fmpq(lo.numerator, lo.denominator)).union(arb(fmpq(hi.numerator, hi.denominator)))
    ok = K.overlaps(other)
    bad += not ok
    print(f"({name}) first program {K.str(10)}, second program {other.str(10)}: {'agree' if ok else 'DISAGREE'}")
print("problems:", bad)
sys.exit(1 if bad else 0)
