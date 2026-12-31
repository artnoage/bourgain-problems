# (22.3): sup over B>=e^{20(a+1)}, m=2^i, of |w(0)|_a/(eps e^{10a}) with the bounds (22.2); must be <= 14.
from mpmath import mp, mpf, exp, sqrt, log, ceil
mp.dps = 50
worst = 0
for a in [mpf(x) for x in ("0.0001", "0.01", "0.1", "0.3", "0.5", "1", "2", "3")]:
    B0 = int(ceil(exp(20 * (a + 1))))
    for B in (B0, B0 + 1, 10 * B0, 10 ** 6 * B0):
        for m in (4, 8, 16, 32, 64, 256, 1024):          # (in the text m=2^i with i>=B; here more is tested)
            for s in (m + 2 * B + 1, m + 5):               # the true s, and a small fictitious s
                lB = log(mpf(B))
                tot = sum(sqrt(2) * exp(a * nu) for nu in (1, 3, 5, 7, 2, 4, 6, 8, 10))
                tot += sum(sqrt(2) * exp(-i * lB / 2 + a * (10 * i + 2 * c + 2)) for i in range(1, m + 1) for c in range(5))
                tot += exp(-s * lB / 20 + a * s)
                worst = max(worst, tot / exp(10 * a))
print("max of |w(0)|_a/(eps e^{10a}) =", mp.nstr(worst, 8), " (bound in (22.3): 14)")
# flow of chi: |w|_a <= c_3=(3/(8|lam|))^{1/2} gives |Phi(w)|_a <= 2|w|_a : comparison equation y' = |lam| y^3
for lam in (mpf(1) / 10, mpf(1), mpf(7)):
    c3 = sqrt(3 / (8 * lam))
    print("lam", lam, " y(1)/y(0) at y(0)=c_3:", mp.nstr(1 / sqrt(1 - 2 * lam * c3 ** 2), 8))
