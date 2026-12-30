"""Exact exponents of X (epsilon -> 0) in Prop. 12 and in (7.26); every listed inequality must be strict."""
from fractions import Fraction as Q
def table(k):
    s = Q(1, 200*k); N1, N0, l, v = s, 1-2*s, s, 1-s; third = Q(1, 3)
    ineq = {
     "dispersion N0 < v": (N0, v), "Upsilon*l < v": (l, v), "l/v small": (l-v, 0),
     "(7.20) high part: 1/2-N0 < -1/3": (Q(1, 2)-N0, -third), "(7.20) M>N0/16: 1/2-N0/2 < 2s": (Q(1, 2)-N0/2, 2*s),
     "(d2) -2N0+2s < -1/3": (-2*N0+2*s, -third), "sum s_M X^{-3/10}: -3/5 < -1/2": (Q(-3, 5), Q(-1, 2)),
     "X^{-1/3+} <= X^{-3/10}": (-third, Q(-3, 10)), "(1-eta) term X^{-2/3} < X^{-1/2}": (Q(-2, 3), Q(-1, 2)),
     "S(0): -3 < -1/2": (Q(-3), Q(-1, 2)), "|v-u| low: 1/16-1/4 < -1/20": (Q(1, 16)-Q(1, 4), Q(-1, 20)),
     "|v-u| high: -1/16 < -1/20": (Q(-1, 16), Q(-1, 20)), "control J': 2k*N1-1/2 < -1/3": (2*k*N1-Q(1, 2), -third),
     "int h^2 J': -1/3+1/100 < -1/4": (-third+Q(1, 100), Q(-1, 4)), "weights: -s*m/2 <= -100 (m=200/s+..)": (-s*(200/s+1)/2, Q(-100)),
     "resonance: -N1/5 < 0": (-N1/5, 0), "nonres. transport: v-2N1 < v": (v-2*N1, v),
     "K' L-commutator M>=N0^(1/2): 1/2-N0/2-N0/2 < -1/3": (Q(1, 2)-N0, -third), "K' g high-high: 1/2-5N0/2 < -1/3": (Q(1, 2)-Q(5, 2)*N0, -third),
     "K' rho^{-1}: (1+k)/(40k) <= 1/20": (Q(1+k, 40*k)-Q(1, 10**9), Q(1, 20)),
     "K' control: 1/10+2kN1-1/2+1/100 < -1/3": (Q(1, 10)+2*k*N1-Q(1, 2)+Q(1, 100), -third), "K' int h^2 < -1/4": (-third, Q(-1, 4)),
     "K' K^{1/4}>=X, move J derivatives: 1/4-1<0": (Q(1, 4)-1, 0)}
    return ineq
bad = [(k, n) for k in range(1, 2001) for n, (a, b) in table(k).items() if not a < b]
print("violations for k=1..2000:", bad)
for n, (a, b) in table(1).items(): print("%-58s %10.5f < %10.5f  margin %.5f" % (n, float(a), float(b), float(b-a)))
