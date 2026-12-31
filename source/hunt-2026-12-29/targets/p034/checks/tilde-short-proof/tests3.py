# Checks of statements made in the report itself (Sections 4.4, 4.6 and 5)
import itertools, math
import numpy as np
c1 = math.exp(-2)/(10*math.sqrt(2))

print("== bent function example, Section 5 of the report")
for m in (2, 4, 6, 8):
    G = list(itertools.product((0, 1), repeat=m)); n = len(G)
    f = np.array([(-1)**sum(x[2*i]*x[2*i+1] for i in range(m//2)) for x in G], float)
    X = np.array([[(-1)**sum(a*b for a, b in zip(x, y)) for y in G] for x in G], float)
    fh = X @ f / n
    assert np.allclose(np.abs(fh), 2**(-m/2))
    p = f - fh[0]
    dens = 1 + 3*c1*p
    assert dens.min() > 0 and abs(dens.mean() - 1) < 1e-12
    nh = X @ dens / n
    d = 3*c1*2**(-m/2)
    assert np.allclose(np.abs(nh[1:]), d)
    assert (p*dens).mean() > c1*np.abs(p).max()
    k = 16/d**2*(m*math.log(2) + math.log(6/d))
    print(f"m = {m}: int p dnu / (c1 |p|_inf) = {(p*dens).mean()/(c1*np.abs(p).max()):.4f} > 1; k >= {k:.4g} > m 2^m = {m*2**m} > |A| = {n-1}")

print("== constant 73 in 4.4: log N <= log 2 + m0 (log(9e) + t), m0 = ceil(16/s^2), s = eta rho <= 1, t >= 1")
worst = 0
for s in np.linspace(1e-3, 1, 4000):
    m0 = math.ceil(16/s**2)
    for t in (1, 1.5, 2, 5, 20, 1000):
        worst = max(worst, (math.log(2) + m0*(math.log(9*math.e) + t))*s*s/t)
print("largest value of the bound times s^2/t:", round(worst, 3), "<= 73")
sup = max((math.log(2) + (j + 1)*(math.log(9*math.e) + 1))*16/j for j in range(16, 10**5))
print("supremum for s <= 1 (at s^2 -> 16/j from below, t = 1):", round(sup, 3), "<= 73")
print("Chebyshev: 8m0/(7m0)^2 <= 8/49 =", 8/49, "< 1/4; n <= 8 e^t m0 + 1 <= 9 e^t m0")

print("== 4.4: probability that the mean of m0 accepted points is within eta rho/2 of w_i (one example in Z_N)")
rng = np.random.default_rng(1)
N = 101; A = [1, 5, 11, 23, 40]; t = 1.3
V = np.zeros(N); w = int(round(N/math.exp(t))); V[:w] = 1; V = V/V.mean()
x = np.arange(N); chi = np.array([np.exp(2j*np.pi*a*x/N) for a in A])
Vh = (chi.conj()*V).mean(axis=1); eta = np.abs(Vh).min(); rho = 0.5
s = eta*rho; m0 = math.ceil(16/s**2)
e = chi.conj().T/math.sqrt(len(A)); wi = (e*V[:, None]).mean(axis=0)
P = V/V.sum(); ok = 0; R = 200
for _ in range(R):
    pts = rng.choice(N, size=min(m0, 200000), p=P)
    ok += np.linalg.norm(e[pts].mean(axis=0) - wi) <= s/2
print(f"eta = {eta:.4f}, m0 = {m0}, share of good samples = {ok/R:.3f} (bound 0.75)")
