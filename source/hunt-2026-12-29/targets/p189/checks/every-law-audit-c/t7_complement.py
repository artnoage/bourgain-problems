"""T7: attempt to break (N) for Bernoulli potentials: two complementary blocks (V and a+b-V) of length L in one box give
E_i+E_i' = a+b up to exponentially small terms, for every i.  Size of the resonance against L (probability of the event ~ R^2 2^-L)."""
import numpy as np
rng = np.random.default_rng(3)
a, b = -2.0, 2.0
def spec(V):
    n = len(V)
    A = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    return np.linalg.eigh(A)
print(' L   median over samples of min |E_i+E_i\'-(a+b)| , second smallest, -log(min)/L')
for L in (6, 10, 14, 18, 22, 26):
    mins, sec = [], []
    for rep in range(200):
        n = 2 * L + 45
        V = rng.choice([a, b], size=n)
        w = rng.choice([a, b], size=L)
        p1, p2 = 10, 10 + L + 15
        V[p1:p1 + L] = w; V[p2:p2 + L] = a + b - w
        E, Q = spec(V)
        c = np.argmax(np.abs(Q), axis=0)
        I = np.flatnonzero((c >= p1) & (c < p1 + L)); J = np.flatnonzero((c >= p2) & (c < p2 + L))
        S = np.sort(np.min(np.abs(E[I][:, None] + E[J][None, :] - (a + b)), axis=1))
        mins.append(S[0]); sec.append(S[1])
    m, s2 = np.median(mins), np.median(sec)
    print(f'{L:3d}   {m:.2e}   {s2:.2e}   {-np.log(m)/L:.2f}')
