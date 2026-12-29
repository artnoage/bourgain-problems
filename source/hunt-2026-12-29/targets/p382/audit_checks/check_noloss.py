"""Independent numerical test (evidence only): operator norm of T_nu on new functions, relative to ||nu||_1,
   nu = nu^(n) = sum over admissible words of length n of the weights |(gamma_w)'(x)|^delta at the group element of the word,
for the Schottky group of schottky_gap.py.  T_nu = (evaluation at x) o L^n o (constant functions), so
   T_nu phi = (e_x (x) 1) M^n (1 (x) phi),   T_nu^* = adjoint,   M = sum W[j,i] (x) R(i).
The question is whether the ratio is bounded by C rho^n with C, rho independent of q (no power of q lost).
Output: for each q the maximum of the ratio over both parities and all unit classes, for n = 1,2,3,4,6,8,10,12,14,16."""
import sys, numpy as np
from schottky_gap import *
K = 8
delta = find_delta(12)
W = weights(delta, K)
M0 = trivial_matrix(delta, K).real
NS = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16]
def norms(q, rng):
    V = Vecs(q); acts = [V.act(inv(LET[i])) for i in range(4)]; im, km = V.act((-1, 0, 0, -1)); res = {n: 0.0 for n in NS}
    x0 = 3                                           # node number 3 of the interval of letter 0
    for m in unit_classes(q):
        ph = [np.exp(2j*np.pi*((m*k) % q)/q) for _, k in acts]; phm = np.exp(2j*np.pi*((m*km) % q)/q)
        invp = [np.argsort(acts[i][0]) for i in range(4)]
        def fwd(F):
            H = [F[i][:, acts[i][0]]*ph[i][None, :] for i in range(4)]; G = np.zeros_like(F)
            for (j, i), w in W.items(): G[j] += w@H[i]
            return G
        def adj(G):
            F = np.zeros_like(G)
            for (j, i), w in W.items(): F[i] += w.conj().T@G[j]
            for i in range(4): F[i] = (F[i]*ph[i].conj()[None, :])[:, invp[i]]
            return F
        for par in (1, -1):
            for n in NS:
                one = np.ones(4*K); v = one.copy()
                for _ in range(n): v = M0@v
                mass = v[x0]
                phi = rng.standard_normal(V.n)+1j*rng.standard_normal(V.n); phi = phi+par*phi[im]*phm; phi /= np.linalg.norm(phi); s = 0
                for it in range(60):
                    F = np.broadcast_to(phi, (4, K, V.n)).copy()
                    for _ in range(n): F = fwd(F)
                    psi = F[0, x0]
                    G = np.zeros((4, K, V.n), complex); G[0, x0] = psi
                    for _ in range(n): G = adj(G)
                    phi2 = G.sum((0, 1)); phi2 = 0.5*(phi2+par*phi2[im]*phm)
                    s2 = np.linalg.norm(phi2); phi = phi2/s2
                    if abs(s2-s) < 1e-5*s2: break
                    s = s2
                res[n] = max(res[n], np.sqrt(s2)/mass)
    return res
if __name__ == "__main__":
    rng = np.random.default_rng(5)
    print("  q  |  n: "+"  ".join("%5d" % n for n in NS), flush=True)
    for q in [int(x) for x in sys.argv[1].split(",")]:
        r = norms(q, rng); print("%4d |     " % q+"  ".join("%5.3f" % r[n] for n in NS), flush=True)
