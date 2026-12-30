"""Not part of the proof.  Runs the first program with the constant delta of the deposit [Per] (doi 10.5281/zenodo.25619369) and compares with
the values printed there for d = 2.  In [Per] the operator is A = (1-delta)(-Lap)+V-delta e^{-r} and the weights are divided by Q(0)
(u(0) = Q(0)^2 = 4.867...), so that  (phi,f) here = (1-delta) Q(0)^2 K there."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
import verify_sp2 as v

p, q = float.fromhex("0x1.0624dd2f1a9fbp-10").as_integer_ratio()
delta = fmpq(p, q)
ctx.prec = 300
beta = arb(fmpq(v.M0, 10**50)).union(arb(fmpq(v.M0+1, 10**50)))
factor = (1-arb(delta))*beta**2


def ball(lo, hi):
    lo, hi = Fr(lo), Fr(hi)
    return arb(fmpq(lo.numerator, lo.denominator)).union(arb(fmpq(hi.numerator, hi.denominator)))


# printed in [Per], results for d = 2 (rounded to the digits shown there: one unit of the last digit is added on both sides)
u = Fr(1, 10**8)
K_A = ball(Fr("-0.13375358")-u, Fr("-0.13375358")+u)
K_C = ball(Fr("-0.63054992")-u, Fr("-0.63054989")+u)
K11 = ball(Fr("0.20815612")-u, Fr("0.20815615")+u)
K12 = ball(Fr("-0.92097607")-u, Fr("-0.92097604")+u)
K22 = ball(Fr("2.6305801")-10*u, Fr("2.6305803")+10*u)
C = arb(fmpq(7, 20))
theirs = {"A": factor*K_A, "B": factor*(K11+2*C*K12+C*C*K22), "C": factor*K_C}

print(f"delta = {p}/{q} = {float(delta.p)/float(delta.q):.6e},  Q(0)^2 = {(beta**2).str(15)}")
q0, dq0, positive, S, steps, table = v.sweep(beta, delta, v.PROBLEMS)
v.tails_and_conclusion(q0, S, delta)
bad = len(v.FAILED)
for name in ("A", "B", "C"):
    z = S[name]
    # the same number again, without the (negligible) part r > 24, for the comparison
    l = {"A": 0, "B": 0, "C": 1}[name]
    lim = (lambda y, dy: v.R*dy) if l == 0 else (lambda y, dy: y+arb(v.R)*dy/(2*l))
    K = z["IX"]-lim(z["X"], z["dX"])/lim(z["W"], z["dW"])*z["IW"]
    bad += not K.overlaps(theirs[name])
    print(f"({name}) here (r <= 24) {K.str(10)};   [Per] {theirs[name].str(10)};   difference {(K-theirs[name]).str(3)}")
print("problems:", bad)
sys.exit(1 if bad else 0)
