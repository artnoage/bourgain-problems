"""Block test (evidence only): B_T : L^2(mu_{G2}) -> L^2(mu_{G1}), kernel |x-y|^{iT}, for two Schottky subgroups G1, G2 whose limit
sets lie in prescribed spheres.  This isolates the pair-of-planes mechanism of [E, S3-S5] and the excluded class of Theorem C."""
import numpy as np
from norm_experiment import lox, skew, Group, norm
c, s = np.cos, np.sin
l = 2.6
Ts = [10 ** (1.5 + 0.5 * k) for k in range(11)]

def block(name, G1, G2, reps=6, res=0.15):
    print(f"\n== {name}: delta1={G1.delta:.3f} delta2={G2.delta:.3f}", flush=True)
    R = []
    for T in Ts:
        a, b = G1.partition(res / T, 7000), G2.partition(res / T, 7000)
        if a is None or b is None:
            break
        (x, m, w), (y, my, wy) = a, b
        m, my = m / m.sum(), my / my.sum()
        v = max(norm(x, m, w * 0, T * f, y, my, wy * 0 + 1, it=80) for f in np.linspace(0.55, 1.0, reps))
        R.append((T, v))
    print("  " + "  ".join(f"T=1e{np.log10(T):.1f}:{v:.4f}" for T, v in R))
    if len(R) > 3:
        lt, lv = np.log([r[0] for r in R]), np.log([r[1] for r in R])
        k = len(lt) // 2
        print(f"  N={len(m)}x{len(my)}; slope all {np.polyfit(lt, lv, 1)[0]:.4f}, second half {np.polyfit(lt[k:], lv[k:], 1)[0]:.4f};  -(delta1+delta2)/4={-(G1.delta+G2.delta)/4:.3f}", flush=True)

def P(D, i, j, k, t, h):
    v = np.zeros(D)
    v[i], v[j], v[k] = np.sqrt(1 - h * h) * c(t), np.sqrt(1 - h * h) * s(t), h
    return v
def circ(D, i, j, t):
    v = np.zeros(D); v[i], v[j] = c(t), s(t); return v

# d=3: linked circles at constant distance; and one circle against a generic set
D = 4
C1 = Group([lox(circ(D, 0, 1, 0), circ(D, 0, 1, 2.9), l), lox(circ(D, 0, 1, 1.5), circ(D, 0, 1, 4.6), l)], 4)
C2 = Group([lox(circ(D, 2, 3, 0), circ(D, 2, 3, 2.9), l), lox(circ(D, 2, 3, 1.5), circ(D, 2, 3, 4.6), l)], 4)
block("d=3, circles K1, K2 at constant distance (a+b=2=d-1: excluded)", C1, C2)
U = np.linalg.qr(np.random.default_rng(7).normal(size=(D, D)))[0]
def turn(G, A, D, L0=4):
    M = np.eye(D + 1); M[1:, 1:] = A
    return Group([M @ G.g[0] @ M.T, M @ G.g[2] @ M.T], L0)
from scipy.linalg import expm
K = np.zeros((D, D)); K[0, 2], K[1, 3], K[0, 3] = .5, -.35, .2
A = expm(K - K.T)
block("d=3, K1 and a slightly rotated K2 (distance not constant)", C1, turn(C2, A, D))
q = skew(D, [(3, 4, .9), (1, 3, .4)])
S1 = Group([lox(P(D, 0, 1, 2, 0, .5), P(D, 0, 1, 2, 2.9, -.3), l, skew(D, [(1, 3, .5)])), lox(P(D, 0, 1, 2, 1.5, -.5), P(D, 0, 1, 2, 4.6, .35), l, skew(D, [(2, 3, -.8)]))], 4)
block("d=3, generic set in a 2-sphere against the circle K2 (2+1=3>d-1)", S1, C2)
# d=4: orthogonal 2-spheres
D = 5
def G2s(i, j, k, hs, tw, L0=4):
    return Group([lox(P(D, i, j, k, 0, hs[0]), P(D, i, j, k, 2.9, hs[1]), l, skew(D, [(i + 1, k + 1, tw[0])])),
                  lox(P(D, i, j, k, 1.5, hs[2]), P(D, i, j, k, 4.6, hs[3]), l, skew(D, [(j + 1, k + 1, tw[1])]))], L0)
O1 = G2s(0, 1, 4, (.5, -.3, -.5, .35), (.5, -.8))
O2 = G2s(2, 3, 4, (-.45, .4, .3, -.55), (.6, .9))
block("d=4, generic sets in two orthogonal 2-spheres (2+2=4>d-1: critical case of [E], must decay)", O1, O2)
Z1 = G2s(0, 1, 4, (0, 0, 0, 0), (0, 0))
block("d=4, circle {h=0} in Sigma_1 against a generic set in Sigma_2 (1+2=3=d-1: excluded)", Z1, O2)
for eps in (1e-1, 1e-2, 1e-3):
    Ze = G2s(0, 1, 4, (.5 * eps, -.3 * eps, -.5 * eps, .35 * eps), (.5 * eps, -.8 * eps))
    block(f"d=4, set in Sigma_1 which is {eps:g}-close to the circle {{h=0}}, against Sigma_2", Ze, O2)
