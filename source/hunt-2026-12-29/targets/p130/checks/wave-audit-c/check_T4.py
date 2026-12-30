# Theorem 4, assertion (vi) as worded: |q'_j| <= 4 j^(-3/2) and | |q'_j|^2/I_j - 1 | <= C|mu|^(1/15).
# With I_j >= (1/2) exp(-2 r h(j)) the second statement gives, for mu -> 0,
#     j^(3/2) |q'_j| >= j^(3/2) 2^(-1/2) exp(-r h(j)).
# If the right hand side exceeds 4 for some j, the first statement is false and has to be
# replaced by |q'_j| <= R_1 j^(-3/2), which is what Appendix B.3 proves.
import math


def G(th):
    return lambda j: j ** th


def L(sig):
    return lambda j: math.log(math.exp(2 * sig) + j) ** sig


cases = [("G theta=0.5", G(0.5), (0.05, 0.1, 0.5, 2.0)),
         ("G theta=0.9", G(0.9), (0.01, 0.1, 0.5)),
         ("L sigma=1.5", L(1.5), (0.2, 0.5, 1.0)),
         ("L sigma=2.0", L(2.0), (0.05, 0.1, 0.2, 0.5))]
for name, h, rs in cases:
    for r in rs:
        best, jb = -1e9, 0
        x = 0.0
        while x < 30 * math.log(10):
            j = max(1, round(math.exp(x)))
            val = 1.5 * math.log(j) - r * h(j) - 0.5 * math.log(2)
            if val > best:
                best, jb = val, j
            x += 0.01
        lower = math.exp(best)
        print(f"{name}  r={r:<5} max_j j^(3/2) 2^(-1/2) e^(-r h(j)) = {lower:10.3g} at j={jb:.3g}   "
              f"{'violates 4 j^(-3/2)' if lower > 4 else 'no contradiction'}")
j = 900
print(f"example theta=1/2, r=0.1, j=900: sqrt(I_j) >= {2 ** -0.5 * math.exp(-0.1 * j ** 0.5):.4f}, 4 j^(-3/2) = {4 * j ** -1.5:.2e}")
