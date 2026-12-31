"""Section 6.2: 'For one fixed character chi the coefficient hat nu_eps(chi) can be controlled for most eps'.

Example: A_1 = {a_i, a_i + chi : i <= N}, a_1..a_N, chi independent; A = A_1 u A_2 with A_2 in independent letters
(|A_2| = K rank A_2, rank A_2 = N, no matter which A_2: nu_eps factorizes).  Then |A|/rank(A) = (2+K)N/(2N+1).
Exact formula: hat nu_eps(chi) = tanh( (1/2) (N_+ - N_-) log cosh(2 beta) ),
N_+ = #{i: eps_i eps_i' = 1}.  (sum over a_i of exp(beta a_i (eps_i + eps_i' chi)) = 2 cosh(beta (eps_i + eps_i' chi)).)
"""
import itertools, math, random
import numpy as np

random.seed(1)

# brute force check of the formula
N = 4
beta = 0.37
for trial in range(5):
    e = [(random.choice([-1, 1]), random.choice([-1, 1])) for _ in range(N)]
    Z = 0
    M = 0
    for x in itertools.product((-1, 1), repeat=N + 1):
        chi = x[-1]
        w = math.exp(beta * sum(x[i] * (e[i][0] + e[i][1] * chi) for i in range(N)))
        Z += w
        M += chi * w
    d = sum(a * b for a, b in e)
    print("brute", M / Z, " formula", math.tanh(0.5 * d * math.log(math.cosh(2 * beta))))

rng = np.random.default_rng(3)
for K in (10, 100):
    beta = K ** -0.5
    for N in (K, K ** 2, 10 * K ** 2, 100 * K ** 2, 10 ** 4 * K ** 2):
        d = 2 * rng.binomial(N, 0.5, size=20000).astype(float) - N
        v = np.abs(np.tanh(0.5 * d * math.log(math.cosh(2 * beta))))
        print(f"K={K:4d} beta=K^-1/2 N={N:10d}:  P(|hat nu(chi)|>1/2) = {np.mean(v > 0.5):.3f}   P(>0.9) = {np.mean(v > 0.9):.3f}  median {np.median(v):.3f}")
