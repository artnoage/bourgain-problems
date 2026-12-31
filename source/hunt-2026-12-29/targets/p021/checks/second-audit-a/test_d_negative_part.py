"""Test D (high precision, illustration of Prop. 3.1 for a non-diagonal 2x2 example, not a proof).

S(z) = exp(-(1+z)/(1-z)) (singular inner, not CN), O = rotation by alpha, Theta = diag(S,1) O diag(S,1).
sigma_j = kappa_w, w real -> 1:  S o kappa_w = S_L := exp(-L (1+z)/(1-z)),  L = (1+w)/(1-w) -> inf.
Theta_j -> M = diag(0,1) O diag(0,1), det M = 0, M c = 0 for c = e_1, and
Theta_j c = (cos(alpha) S_L^2, sin(alpha) S_L).
Taylor coefficients: S_L = e^{-L} sum_n L_n^{(-1)}(2L) z^n (generalised Laguerre polynomials), computed by the recursion below.
q_N = sum_{1<=|k|<=N} z^k/k.  N_j(q_N) = negative part of q_N Theta_j c.
Printed: a bound for ||N_j(q_N)|| (sum of the moduli of its coefficients), and the lower bound for ||E|| from the second derivation C,
  ||E|| >= H_N / (C_0 + ||N_j||),  C_0 = 2 Si(pi) >= sup_N ||q_N||.
For fixed N the negative part tends to 0 as L -> inf; for fixed L it does not stay small when N grows.  The proof only uses fixed p.
"""
from mpmath import mp, mpf, cos, sin, exp, si, pi, sqrt, harmonic, nstr

mp.dps = 60


def taylor(L, N):
    """coefficients of g = exp(-L(1+z)/(1-z)): (1-z)^2 g' = -2L g"""
    c = [exp(-L)]
    for n in range(N):
        prev = c[n - 1] if n >= 1 else mpf(0)
        # (n+1) c_{n+1} - 2 n c_n + (n-1) c_{n-1} = -2 L c_n
        c.append(((2 * n - 2 * L) * c[n] - (n - 1) * prev) / (n + 1))
    return c


def main():
    alpha = pi / 5
    C0 = 2 * si(pi)
    print("C_0 = 2 Si(pi) =", nstr(C0, 8))
    print("    L      N    sum |coeff of N_j(q_N)|    lower bound for ||E||")
    for L in (5, 20, 100, 400, 2000):
        for N in (2, 8, 32, 128):
            s1 = [cos(alpha) * x for x in taylor(2 * mpf(L), N)]
            s2 = [sin(alpha) * x for x in taylor(mpf(L), N)]
            tot = mpf(0)
            for f in range(-N, 0):
                # frequency f of q_N * Theta_j c: sum over l >= 0 of coefficient_l * qhat(f - l), qhat(k) = 1/k
                v1 = sum(s1[l] / mpf(f - l) for l in range(0, N + 1) if 1 <= abs(f - l) <= N)
                v2 = sum(s2[l] / mpf(f - l) for l in range(0, N + 1) if 1 <= abs(f - l) <= N)
                tot += sqrt(v1 ** 2 + v2 ** 2)
            print("%6d  %5d    %-24s   %s" % (L, N, nstr(tot, 6), nstr(harmonic(N) / (C0 + tot), 6)))
    # check of the recursion against direct evaluation at one point
    L, x = mpf(5), mpf("0.3")
    c = taylor(L, 200)
    assert abs(sum(c[n] * x ** n for n in range(201)) - exp(-L * (1 + x) / (1 - x))) < mpf(10) ** (-40)


if __name__ == "__main__":
    main()
