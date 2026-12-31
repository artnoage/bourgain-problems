"""Second proof (covering numbers): test of the inequality before the overlap argument,
log|MT_0| <= V(M) + sum_{j=1..K} (V(14.5*2^j) - V(2^j/4)),  V(r) = log #{E <= r},   and of step (3) with greedy coverings.
Also the exact number of lattice points in 7 conv(T_0) for the Hadamard rows of order 4. Evidence, not proof."""
import itertools, math, random
import numpy as np
random.seed(3)
def build(T, shape):
    f = np.zeros(shape); f[(0,)*len(shape)] = 1.0; m = 0
    while True:
        rho = f/f[(0,)*len(shape)]; t = min(T, key=lambda s: rho[tuple(x % N for x, N in zip(s, shape))])
        if rho[tuple(x % N for x, N in zip(t, shape))] >= .5: return -np.log(np.maximum(rho, 1e-300)), m
        f = sum(2.0**(-k*k)*np.roll(f, [k*x for x in t], axis=tuple(range(len(shape)))) for k in range(-31, 32)); m += 1
def sets(T, shape, K):
    ax = tuple(range(len(shape))); T0 = np.zeros(shape, bool); T0[(0,)*len(shape)] = True
    for t in T:
        for s in (1, -1): T0[tuple(s*x % N for x, N in zip(t, shape))] = True
    out = [T0]
    for _ in range(K):
        A = out[-1]; B = np.zeros(shape, bool)
        for x in zip(*np.nonzero(A)): B |= np.roll(A, x, axis=ax)
        out.append(B)
    return out
def cover(A, E, r, shape):
    """greedy covering of A by translates of {E<=r}: an upper bound for N(A,r) that comes from a separated set"""
    ax = tuple(range(len(shape))); B = E <= r; rest = A.copy(); n = 0
    while rest.any():
        x = tuple(int(v[0]) for v in np.nonzero(rest)); rest &= ~np.roll(B, x, axis=ax); n += 1
    return n
I = lambda n: [tuple(int(i == j) for j in range(n)) for i in range(n)]
H2 = np.array([[1, 1], [1, -1]]); H4 = [tuple(map(int, r)) for r in np.kron(H2, H2)]
ex = [("[1,5] in Z/512", [(i,) for i in range(1, 6)], (512,), 4), ("dyadic n=6 in Z/2048", [(2**i,) for i in range(6)], (2048,), 4),
      ("T_2 in (Z/40)^2", [t for t in itertools.product((-1, 0, 1), repeat=2) if any(t)], (40, 40), 3),
      ("Hadamard 4 in (Z/9)^4", I(4)+H4, (9,)*4, 2), ("roots A_3 in (Z/12)^3", [tuple(int(k == i)-int(k == j) for k in range(3)) for i in range(4) for j in range(i+1, 4)], (12,)*3, 3),
      ("basis of F_2^8", I(8), (2,)*8, 3), ("all of F_3^4", [t for t in itertools.product(range(3), repeat=4) if any(t)], (3,)*4, 2),
      ("{1,3,9,27,81} in Z/1000", [(3**i,) for i in range(5)], (1000,), 4)]
allok = True
for name, T, shape, K in ex:
    E, m0 = build(T, shape); V = lambda r: math.log((E <= r).sum()); S = sets(T, shape, K); ok = True; line = []
    s = 0.0
    for j in range(1, K+1):
        s += V(14.5*2**j)-V(2**j/4); M = 2**j; left = math.log(S[j].sum()); right = V(M)+s; ok &= left <= right+1e-12
        n1, n2 = cover(S[j], E, M, shape), cover(S[j-1], E, M/2, shape)
        line.append(f"M={M}: {left:.2f}<={right:.2f} (cover {n1})"); ok &= math.log(n1) <= math.log(n2)+V(14.5*M)-V(M/4)+1e-12
    allok &= ok; print(name, "|", "; ".join(line), "| ok =", ok)
print("all tests ok:", allok)
print("lattice points in 7 conv(T_0), Hadamard rows of order 4 (exact: sum |<x,v_i>| <= 4*7):",
      sum(1 for x in itertools.product(range(-14, 15), repeat=4) if sum(abs(sum(a*b for a, b in zip(x, v))) for v in H4) <= 28))
