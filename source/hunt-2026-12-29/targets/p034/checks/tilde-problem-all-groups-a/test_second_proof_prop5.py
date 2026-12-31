"""Monte Carlo check of the probabilities used in the second proof of Proposition 5 (random thresholds).

T family, X eta-separated for rho_T, f_x = (Re chi_i(x), Im chi_i(x)); w = eta^2/144; (alpha_j,t_j) uniform;
P_x(j)=+1 if f>=t+w, -1 if f<=t-w, 0 otherwise.
Claims: P(P_x(j)=0) <= w ;  P(P_x(j)P_y(j)=-1) >= 17 w  for x != y
        with m = ceil(log N/(8w)):  E(#starfree) >= e^{-1/72} N^{3/4},  E(#non-conflicting pairs) <= 1/2.
Exact computation of the two probabilities (no sampling): they are averages over alpha of explicit lengths.
"""
import math

import numpy as np

rng = np.random.default_rng(8)


def separated(vals, eta):
    M, k = vals.shape
    alive = np.ones(M, bool)
    idx = []
    for m in range(M):
        if alive[m]:
            idx.append(m)
            alive &= (np.abs(vals - vals[m]) ** 2).mean(1) >= eta ** 2
    return idx


def run(name, vals, eta):
    idx = separated(vals, eta)
    V = vals[idx]
    N = len(idx)
    f = np.hstack([V.real, V.imag])            # N x 2k
    w = eta ** 2 / 144
    # exact probabilities
    lo = np.clip(f - w, -1, 1)
    hi = np.clip(f + w, -1, 1)
    star = ((hi - lo) / 2).mean(1)
    minconf = 9
    for a in range(N):
        d = np.abs(f - f[a])
        conf = np.clip(d - 2 * w, 0, None).mean(1) / 2
        conf[a] = 9
        minconf = min(minconf, conf.min())
    m = math.ceil(math.log(N) / (8 * w))
    Estar = ((1 - star) ** m).sum()
    # expected number of non conflicting pairs
    Epair = 0
    for a in range(N):
        d = np.abs(f - f[a])
        conf = np.clip(d - 2 * w, 0, None).mean(1) / 2
        conf[a] = 1
        Epair += ((1 - conf) ** m).sum() / 2
    print(f"{name:34s} eta={eta:4.2f} N={N:5d} max P(star)/w={star.max()/w:.3f} (<=1)  min P(conf)/w={minconf/w:8.2f} (>=17)"
          f"  m={m:6d} E*={Estar:8.1f} >= {math.exp(-1/72)*N**.75:7.1f}  Epairs={Epair:.2e} (<=.5)")
    assert star.max() <= w * (1 + 1e-9) and minconf >= 17 * w and Estar >= math.exp(-1 / 72) * N ** .75 and Epair <= .5


M = 4096
x = np.arange(M) / M
for L in (4, 16, 64):
    run(f"interval 1..{L}", np.exp(2j * np.pi * np.outer(x, np.arange(1, L + 1))), 1.0)
    run(f"interval 1..{L}", np.exp(2j * np.pi * np.outer(x, np.arange(1, L + 1))), .5)
import itertools
X = np.array(list(itertools.product((0, 1), repeat=9)))
T = rng.integers(0, 2, size=(20, 9))
run("F_2^9 random 20", (1 - 2 * ((X @ T.T) % 2)).astype(complex), 1.0)
run("F_2^9 basis", (1 - 2 * X).astype(complex), .6)
X = np.array(list(itertools.product((0, 1, 2), repeat=6)))
T = rng.integers(0, 3, size=(15, 6))
run("F_3^6 random 15", np.exp(2j * np.pi * (X @ T.T) / 3), 1.0)
xs = rng.random(20000)
run("lacunary 3^j, j<4", np.exp(2j * np.pi * np.outer(xs, 3.0 ** np.arange(4))), .5)
p = 1009
T = rng.choice(np.arange(1, p), size=60, replace=False)
run("Z_1009 random 60", np.exp(2j * np.pi * np.outer(np.arange(p), T) / p), 1.0)
# a family with a trivial character, a repetition and chi,-chi
T = np.array([0, 1, 1, -1, 5, 17, 17 * 3])
run("0,1,1,-1,5,17,51 in Z", np.exp(2j * np.pi * np.outer(x, T)), .5)
