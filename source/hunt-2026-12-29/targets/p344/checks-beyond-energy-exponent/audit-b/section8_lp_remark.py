"""Section 8, remark on linear programming ("For q >= 1.62 (that is p >= 3.24) there are solutions", n = 4).
This sentence stood in the version that was audited; in the published version the example below stands in its place.

The text does not give the linear programme.  Test with one explicit profile, the focusing example of [N, Section 8]:
      x_m = (n-1) tau,   c = n tau,   M_ml = tau  (m != l),     at every scale (tau = size of the step).
(1) It satisfies the one-scale inequalities of Lemma 4.3 at the exponent q (three of them with equality).
(2) The flow of 6.4 at the exponent q, with E = alpha^(2q)|U|, exponent w of the product, main indices m != l, k pruned
    waves, started at a scale of this profile and stopped shortly after it.  By LP duality
        sup_{kappa<=0} min_m [ gamma_m kappa_m - w sum kappa + a_m ] = min { sum p_m a_m : p_m>=0, sum p_m=1, p_m gamma_m>=w },
        a_m = q x_m - c_m M_ml,   (gamma_m,c_m) = (q,q-1) for an unpruned, (2,1) for a pruned wave,
    so (3.10) holds iff this minimum is < c.
(3) If it holds, (3.11) gives  n >= w (n-1)^2,  a contradiction iff w > n/(n-1)^2.  So the profile is excluded by such a flow iff
    q < q_k(w) for some w in ( n/(n-1)^2 , 1/(n-2) ).
"""
from fractions import Fraction as F
import itertools, math

def best(n, q, w, k):
    """min over admissible weights of sum p_m a_m, divided by tau (exact); None if there are no admissible weights."""
    gam = [2]*k + [q]*(n-1-k)
    cc = [1]*k + [q-1]*(n-1-k)
    low = [w/g for g in gam]
    rest = 1 - sum(low)
    if rest < 0:
        return None
    a = [q*(n-1) - c for c in cc]
    return sum(l*x for l, x in zip(low, a)) + rest*min(a)

def threshold(n, w, k):
    lo, hi = F(1), F(2)
    for _ in range(60):
        mid = (lo+hi)/2
        b = best(n, mid, w, k)
        if b is None or b < n:
            lo = mid
        else:
            hi = mid
    return float(lo)

for n in (4, 5, 6, 7, 8):
    q0, qc = F(n-1, n-2), F(n+1, n-1)
    # (1) one-scale inequalities, tau = 1
    x, c, M = n-1, n, 1
    assert c <= q0*x and F(n*x, n-1) == c and F((n-1)*x - M, n-2) == c and x == (n-1)*M
    wmax, wmin = F(1, n-2), F(n, (n-1)**2)
    assert wmin < wmax
    row = []
    for k in range(0, n):
        row.append((round(threshold(n, wmax, k), 4), round(threshold(n, wmin, k), 4)))
    unif = F(n*n-2*n+3, n*n-3*n+3)
    # uniform weights 1/(n-1), one pruned wave, as in 6.4
    chk = unif*(n-1) - F(1, n-1)*((n-2)*(unif-1)+1)
    assert chk == n
    print("n=%d q0=%.4f qc=%.4f | q_k at w=1/(n-2), at w=n/(n-1)^2: %s | k=1, weights 1/(n-1): %s=%.4f"
          % (n, q0, qc, "; ".join("k=%d: %s, %s" % (k, *r) for k, r in enumerate(row)), unif, unif))
    # (4) flow of a single wave (Lemma 5.2) at the exponent q, all M_D = tau: it can be started iff q x - c <= (q-1) M, i.e. q <= q0.
    for q in (q0, q0 + F(1, 1000), qc):
        assert (q*x - c <= (q-1)*M) == (q <= q0)
    # (5) flow of 6.5: needs a closing scale, sum_{m != l} M_ml > (n-1) G_l; here there is equality.
    assert (n-1)*M == (n-1)*((n-1)*x - (n-2)*c)
print("""
(4) and (5): the flow of a single wave cannot be started at this profile for q > q0, and no scale is closing (assertions passed).
k=0 is the flow without pruning.  At w=1/(n-2) it gives q0 (range of [N]); k=n-1 gives the critical exponent.
n=4, one pruned wave (6.2-6.4): the profile is a solution for q >= 1.5903 (p >= 3.181), whatever w and the weights are;
with two pruned waves for q >= 1.6334.  So "there are solutions for q >= 1.62" is true for the inequalities with one pruned wave.""")
