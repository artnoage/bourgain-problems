"""Toy tests for Theorem 2.1 (d=1,2).  Evidence only.
For d=2 and orientation preserving factors R^2=C, X=W in C^*, <xi,W u>=Re(conj(xi) W u); so
J_k = int int |Psi_k(M conj(xi) u)| dnu dP, Psi_k(s) = E exp(i Re(s W)), W = X_1...X_k.
J_k is computed with sampled nu, P (n points each) and with N_W independent samples of W (noise about N_W^(-1/2)).
Second quantity: best box pair.  S(eps) = max of min(nu(D),P(D')) over box pairs (axes from a finite list of
directions) with |<xi-xi',W(u-u')>| <= M^(-1+eps) for typical W -- only reported where it can be written down by hand."""
import numpy as np
rng = np.random.default_rng(21)
NW, n = 6000, 110


def cantor(M, size, digits=(0, 1), base=4):
    m = int(np.ceil(np.log(M)/np.log(base)))
    a = rng.choice(digits, size=(size, m))
    return (a*float(base)**(-np.arange(1, m + 1))).sum(1)


def J(nu, P, W, M):
    s = M*np.conj(nu)[:, None]*P[None, :]
    s = s.ravel(); tot = 0.0
    for a in np.array_split(s, 24):
        ph = (a.real[:, None]*W.real[None, :] - a.imag[:, None]*W.imag[None, :])
        tot += np.hypot(np.cos(ph).mean(1), np.sin(ph).mean(1)).sum()
    return tot/s.size


def run(name, nuP, X, comment):
    print(name, "--", comment)
    for k in (1, 2, 3, 4):
        row = []
        for m in (3, 4, 5, 6):
            M = 4.0**m
            nu, P = nuP(M)
            W = np.ones(NW, complex)
            for j in range(k): W = W*X(M, NW)
            row.append(J(nu, P, W, M))
        ex = [np.log(row[i]/row[i + 1])/np.log(4) for i in range(3)]
        print(f"   k={k}: J = " + " ".join(f"{r:.3f}" for r in row) + "   local exponents " + " ".join(f"{e_:.2f}" for e_ in ex))


seg = lambda M: rng.uniform(-1, 1, n)
real_cantor = lambda M, N: 1 + 1.5*cantor(M, N) + 0j                         # norms: Cantor set of dimension 1/2
unif = lambda M, N: rng.uniform(1, 2, N) + 0j

# A: subspaces
run("A1", lambda M: (seg(M) + 0j, 1j*seg(M)), real_cantor, "nu on R, P on iR, X real: orthogonal subspaces, (2.2) true with D,D' = everything")
run("A2", lambda M: (seg(M) + 0j, 1j*seg(M)), lambda M, N: real_cantor(M, N)*rng.choice([1, 1j], N),
    "the same with a random rotation by 0 or 90 degrees: (2.2) true with probability 1/2")
run("A3", lambda M: (seg(M) + 0j, seg(M) + 0j), real_cantor, "nu, P on R, X real (d=1): no large D,D'")
# B: the adversarial example for one factor: Re X = 1, |X| not concentrated
run("B1", lambda M: (seg(M) + 0j, seg(M) + 0j), lambda M, N: 1 + 1j*rng.uniform(0, 1.5, N), "nu, P on R, X = 1+is: <xi,Xu> does not depend on s")
run("B2", lambda M: (seg(M) + 0j, seg(M) + 0j), lambda M, N: 1 + 1.5j*cantor(M, N), "the same, s in a Cantor set")
# C: lattices (d=1), arithmetic Cantor sets of factors
def lattice(M):
    h = 1/np.sqrt(M); K = int(np.sqrt(M))
    return h*rng.integers(-K, K + 1, n) + 0j, 2*np.pi*h*rng.integers(-K, K + 1, n)/3 + 0j
run("C1", lattice, lambda M, N: 1 + cantor(M, N) + 0j, "nu, P on lattices of step M^(-1/2), X in 1 + (4-adic Cantor set)")
run("C2", lattice, unif, "the same lattices, X uniform")
# D: random fractals in R^2
def randfrac(M):
    m = int(np.ceil(np.log(M)/np.log(4)))
    ch = [rng.choice(16, size=4, replace=False) for _ in range(m)]
    def smp():
        z = np.zeros(n, complex)
        for i in range(m):
            c = ch[i][rng.integers(0, 4, n)]
            z += ((c % 4) + 1j*(c//4))*4.0**(-i - 1)
        return z - .5 - .5j
    return smp(), smp()
run("D1", randfrac, real_cantor, "nu, P on a random fractal of dimension 1, X real")
run("D2", randfrac, lambda M, N: (lambda t: t*np.exp(1j*7*np.log(t)))(1 + 1.5*cantor(M, N)), "the same, X on a logarithmic spiral over a Cantor set")
# E: product boxes with r_i s_i = 1/M
run("E1", lambda M: (rng.uniform(-1, 1, n) + 1j*M**-.5*rng.uniform(-1, 1, n), M**-1.*rng.uniform(-1, 1, n) + 1j*M**-.5*rng.uniform(-1, 1, n)), real_cantor,
    "nu, P uniform on boxes 1 x M^(-1/2), M^(-1) x M^(-1/2): (2.2) true")
