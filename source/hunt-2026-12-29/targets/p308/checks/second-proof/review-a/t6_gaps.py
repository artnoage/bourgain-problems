# (1) 5.4 / Lemma 5.1: are the constants K in |V_b(phi)-V_b^0|, |c(phi)-V_0^0| <= K h_1, |M_{F'F'}^{-1}| <= K, Jacobian, slope 1/phi_b
#     independent of h_1 (with h_0<=h_1)?   (2) fact (L): sup over unit vectors k of |{|k.phi|<lam}|/(lam|W_0|), scaling in h_1.
# (3) Lemma 3.3 without the hypothesis omega(h)<=1/100: Cauchy-Schwarz gives ratio<=1 always.
# (4) 1.3 with an open root whose real part depends on the other potentials: L invertible iff L without the root is (Schur, -Im>=sigma).
import numpy as np
rng = np.random.default_rng(5)
E = 0.; Vout = -5.; R = 3
inC = lambda p: max(abs(p[0]), abs(p[1])) <= R and not (abs(p[0]) == R and abs(p[1]) == R)
C = sorted([(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if inC((a, b))], key=lambda p: p != (0, 0)); nC = len(C)
big = C + [(a, b) for a in range(-12, 13) for b in range(-12, 13) if not inC((a, b))]; ix = {p: i for i, p in enumerate(big)}
A = np.zeros((len(big),) * 2)
for p in big:
    for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)):
        if q in ix: A[ix[p], ix[q]] = A[ix[q], ix[p]] = 1
def Zmat(V):
    Z = E * np.eye(nC) - A[:nC, :nC] + A[:nC, nC:] @ np.linalg.solve(A[nC:, nC:] + np.diag(V - E), A[nC:, :nC]); return (Z + Z.T) / 2
nO = len(big) - nC; Z0 = Zmat(np.full(nO, Vout))
while True:
    Vc = -1.5 + .8 * rng.uniform(-1, 1, nC); M = np.diag(Vc) - Z0; Vc[0] -= 1 / np.linalg.inv(M)[0, 0]; M = np.diag(Vc) - Z0
    ev, U = np.linalg.eigh(M); psi = U[:, np.abs(ev).argmin()]
    if abs(Vc[0]) < 3.9 and Vc[0] < 0 and np.abs(psi).min() > 5e-2 * np.abs(psi[0]): break
phi0 = psi / psi[0]; J0 = np.linalg.det(M[1:, 1:]) / np.prod(phi0[1:])
print("design: min|phi0|=%.3f, |(M0_F'F')^-1|=%.1f" % (np.abs(phi0).min(), np.linalg.norm(np.linalg.inv(M[1:, 1:]), 2)))
for h1 in (1e-2, 1e-3, 1e-4, 1e-5):
    r = np.zeros(4)
    for t in range(150):
        Zs = Zmat(Vout + h1 * rng.uniform(-1, 1, nO)); ph = phi0.copy(); ph[1:] += h1 * rng.choice([-1, 1, rng.uniform(-1, 1)], nC - 1)
        V = (Zs @ ph) / ph; MM = np.diag(V) - Zs
        r = np.maximum(r, [np.abs(V[1:] - Vc[1:]).max() / h1, abs(V[0] - Vc[0]) / h1, np.linalg.norm(np.linalg.inv(MM[1:, 1:]), 2), abs(np.log(abs(np.linalg.det(MM[1:, 1:]) / np.prod(ph[1:]) / J0)))])
    print("  h1=h0=%.0e: max|V_b-V_b^0|/h1=%.1f  |c-V_0^0|/h1=%.2f  |M_F'F'^-1|=%.1f  |log(Jac/Jac_0)|=%.2e" % ((h1,) + tuple(r)))
for h1 in (.02, .005):
    worst = 0
    for t in range(300):
        k = rng.normal(size=nC) + 1j * rng.normal(size=nC) * rng.choice([0, 1]); k *= 10 ** (rng.uniform(-3, 0, nC) * rng.choice([0, 1])); k[0] = -k[1:] @ phi0[1:] if t % 2 else k[0]; k /= np.linalg.norm(k)
        ph = phi0[None] + h1 * np.concatenate([np.zeros((4000, 1)), rng.uniform(-1, 1, (4000, nC - 1))], 1); s = np.abs(ph @ k)
        for lam in (h1 / 3, h1 / 30): worst = max(worst, np.mean(s < lam) / lam)
    print("  (L) h1=%.3f: sup measure/(lam|W_0|) ~ %.1f  -> times h1: %.2f" % (h1, worst, worst * h1))
mx = 0
for t in range(20000):
    n = rng.integers(3, 40); v = np.sort(rng.uniform(-1, 1, n)); w = 10 ** rng.uniform(-3, 0); b = rng.random(n) * rng.integers(0, 2, n) + 1e-6; f = b / (v * v + w * w); f /= f.sum()
    z = rng.uniform(-1.5, 1.5) + 1j * 10 ** rng.uniform(-6, 1); X = (v + 1j * w) / (v - z); mx = max(mx, abs(f @ X) ** 2 / (f @ np.abs(X) ** 2))
print("(3) max |E X|^2/E|X|^2 for arbitrary weights = %.6f (<=1)" % mx)
sm = 9.
for t in range(2000):
    n = 12; B = rng.normal(size=(n, n)); B = (B + B.T) / 2 + np.diag(rng.uniform(-3, 3, n)); c = np.sin(B[1:, 1:].trace()) + B[1, 1] ** 2; sg = .01; L = B.astype(complex); L[0, 0] = c - 1j * sg
    q = L[0, 0] - L[0, 1:] @ np.linalg.solve(L[1:, 1:], L[1:, 0]); sm = min(sm, -q.imag / sg)
print("(4) min of -Im(Schur complement at the open root)/sigma = %.6f (>=1), whatever function c is of the other entries" % sm)
