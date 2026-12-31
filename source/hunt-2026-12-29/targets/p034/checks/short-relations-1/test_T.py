"""
Sanity checks for statement (T) of the audit:
 (T) A has no relation with coefficients in {-1,0,1} and length <= 2l  ==>  d(A) >= c * l * log(N/(C l)).
Checks:
 1. block identity  int |prod_{j in J} q_j|^2 = prod_{j in J} 1/|A_j|  for sets without short relations (exact, by FFT grid mean)
 2. level sets:  |{sum Re a >= s N}| <= C(l,m) (2l/N)^m (2/s)^{2m},  m = ceil(s l/4)   (true values are much smaller)
 3. second moment: E Z = I_0(beta)^N, E Z^2 = int prod I_0(beta|1+a(u)|) du <= exp(beta^2 N/2 + F_A(beta^2/2))
 4. d(A)/( l log(N/l) ) for columns of parity check matrices of BCH codes (no relation of length <= 2t = 2l), and random sets
"""
import numpy as np, math, itertools
from scipy.special import i0
rng = np.random.default_rng(5)

def walsh_values(A, n):
    x = np.arange(1 << n, dtype=np.uint32)
    out = np.empty((len(A), 1 << n), dtype=np.float32)
    for i, a in enumerate(A):
        v = x & np.uint32(a)
        # parity
        v ^= v >> np.uint32(16); v ^= v >> np.uint32(8); v ^= v >> np.uint32(4); v ^= v >> np.uint32(2); v ^= v >> np.uint32(1)
        out[i] = 1.0 - 2.0 * (v & np.uint32(1))
    return out

def gf_mul_table(m, poly):
    size = 1 << m
    exp = [0] * (2 * size); log = [0] * size
    x = 1
    for i in range(size - 1):
        exp[i] = x; log[x] = i
        x <<= 1
        if x & size: x ^= poly
    for i in range(size - 1, 2 * size): exp[i] = exp[i - (size - 1)]
    return exp, log

PRIM = {4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10001001, 8: 0b100011101, 9: 0b1000010001, 10: 0b10000001001}
def bch_columns(m, t):
    """columns (a, a^3, ..., a^{2t-1}) in F_2^{m t}, a in GF(2^m)^*: any 2t of them are linearly independent"""
    ex, lg = gf_mul_table(m, PRIM[m])
    q1 = (1 << m) - 1
    A = []
    for i in range(q1):
        c = 0
        for j in range(t):
            c |= ex[(i * (2 * j + 1)) % q1] << (m * j)
        A.append(c)
    return A

def d_of(V, trials=24):
    N = V.shape[0]; s = 0
    for _ in range(trials):
        w = np.exp(2j * np.pi * rng.random(N))
        re = (w.real.astype(np.float32)) @ V; im = (w.imag.astype(np.float32)) @ V
        s += math.sqrt((re * re + im * im).max())
    return (s / trials) ** 2 / N

print("4. BCH: N, n=mt, l=t : d(A), l*log(N/l), ratio, n*log2")
for m, t in [(4,1),(4,2),(5,2),(5,3),(6,2),(6,3),(7,2),(8,2),(9,2),(10,2)]:
    if m * t > 20: continue
    A = bch_columns(m, t); N = len(A); n = m * t
    V = walsh_values(A, n)
    d = d_of(V)
    print(f"  m={m} t={t} N={N} n={n}: d={d:.2f}  l log(N/l)={t*math.log(N/t):.2f}  ratio={d/(t*math.log(N/t)):.2f}  n log 2={n*math.log(2):.2f}")

print("1.-3. blocks, level sets, second moment")
for m, t in [(5,2),(6,2),(6,3),(7,2),(8,2)]:
    A = bch_columns(m, t); N = len(A); n = m * t; l = t
    V = walsh_values(A, n).astype(float)
    perm = rng.permutation(N); blocks = np.array_split(perm, l)
    q = np.array([V[b].mean(axis=0) for b in blocks])
    for r in range(1, l + 1):
        for J in itertools.combinations(range(l), r):
            lhs = np.mean(np.prod(q[list(J)], axis=0) ** 2); rhs = np.prod([1 / len(blocks[j]) for j in J])
            assert abs(lhs - rhs) < 1e-6 * rhs, (lhs, rhs)
    S = V.sum(axis=0)
    for s in (0.25, 0.5, 0.75, 1.0):
        mm = math.ceil(s * l / 4)
        meas = np.mean(S >= s * N - 1e-9); bd = math.comb(l, mm) * (2 * l / N) ** mm * (2 / s) ** (2 * mm)
        assert meas <= bd, (meas, bd)
    for beta in (0.1, 0.3, 0.6, 1.0):
        F = math.log(np.mean(np.exp(beta**2 / 2 * S)))
        EZ2 = np.mean(np.prod(i0(beta * np.abs(1 + V)), axis=0))
        # Monte Carlo of E Z^2
        Zs = []
        for _ in range(300):
            w = np.exp(2j * np.pi * rng.random(N))
            Zs.append(np.mean(np.exp(beta * (w.real @ V))))
        assert EZ2 <= math.exp(beta**2 * N / 2 + F) * (1 + 1e-9)
        print(f"  m={m} t={t} beta={beta}: E Z^2/(E Z)^2 = {EZ2/i0(beta)**(2*N):.4g} (MC {np.mean(np.square(Zs))/i0(beta)**(2*N):.4g}), bound exp(F+b^4N/16) = {math.exp(F+beta**4*N/16):.4g}, F(b^2/2)={F:.3g}")
print("all assertions passed")
