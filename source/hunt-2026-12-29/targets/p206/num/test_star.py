"""Claim (*) of A2 near singular points: q=2,3; K={(P,z): |z_j|=1, |(Uz+P)_j|=1}.
For kappa0 in K and kappa in K at distance s, ratio |h-h0-Im<2X0+P0,P-P0>|/|P-P0| must tend to 0 with s (evidence only)."""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(2)
def circ(mu):
    q = len(mu); w = np.exp(2j * np.pi / q); W = w ** np.outer(np.arange(q), np.arange(q)) / np.sqrt(q)
    return W @ np.diag(mu) @ W.conj().T
ip = lambda a, b: np.sum(np.conj(a) * b)
def run(mu, P0_zero, trials=25):
    q = len(mu); U = circ(mu); out = {}
    for _ in range(trials):
        # base point: random z0, or (P0=0) z0 with Uz0 on the torus
        th = rng.uniform(0, 2 * np.pi, q)
        if P0_zero:
            sol = least_squares(lambda t: np.abs(U @ np.exp(1j * t)) ** 2 - 1, th, xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if np.abs(sol.fun).max() > 1e-13: continue
            th = sol.x; z0 = np.exp(1j * th); P0 = np.zeros(q, complex)
        else:
            z0 = np.exp(1j * th); y0 = np.exp(1j * rng.uniform(0, 2 * np.pi, q)); 
            if rng.random() < 0.5: y0 = U @ z0; y0 = y0 / np.abs(y0) * rng.choice([1, -1], q)   # often degenerate: P0 parallel to X0
            P0 = y0 - U @ z0
        X0 = U @ z0; G0 = X0 + P0
        J = np.array([[2 * np.real(np.conj(G0[j]) * U[j, k] * 1j * z0[k]) for k in range(q)] for j in range(q)])
        smin = np.linalg.svd(J, compute_uv=False)[-1]
        for s in (1e-1, 1e-2, 1e-3, 1e-4):
            for _ in range(12):
                # random point of K near kappa0: move z by about s^{1/2} or s, then choose G near G0 on the torus: P = G - Uz
                e1 = s ** rng.choice([0.5, 1.0]); z = z0 * np.exp(1j * e1 * rng.normal(size=q))
                P1 = P0 + s * (rng.normal(size=q) + 1j * rng.normal(size=q)) * 0.5
                # fix P1, solve for z on the torus with |Uz+P1|=1 near z
                t0 = np.angle(z)
                sol = least_squares(lambda t: np.abs(U @ np.exp(1j * t) + P1) ** 2 - 1, t0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
                if np.abs(sol.fun).max() > 1e-13 or np.abs(np.exp(1j * sol.x) - z0).max() > 6 * s ** 0.5: continue
                z = np.exp(1j * sol.x); X = U @ z; G = X + P1
                dh = np.sum(np.angle(G / G0)) - np.sum(np.angle(z / z0)) - np.imag(ip(P1, X)) + np.imag(ip(P0, X0))
                rat = abs(dh - np.imag(ip(2 * X0 + P0, P1 - P0))) / np.linalg.norm(P1 - P0)
                key = (s, "singular" if smin < 1e-6 else "regular"); out.setdefault(key, []).append(rat)
    return out
for mu, name in [((1, 1j), "q=2 mu=(1,i)"), ((1, np.exp(0.7j)), "q=2 mu=(1,e^{0.7i})"), ((1, 1, -1), "q=3 mu=(1,1,-1)"), ((1, np.exp(2j), np.exp(-1j)), "q=3 generic"), ((1, 1, 1, -1), "q=4 mu=(1,1,1,-1)")]:
    for pz in (True, False):
        o = run(np.array(mu, complex), pz)
        for kind in ("singular", "regular"):
            print("%-22s P0=0:%-5s %-8s" % (name, pz, kind), "  ".join("s=%.0e: max %.1e (%d)" % (s, max(o[(s, kind)]), len(o[(s, kind)])) for s in (1e-1, 1e-2, 1e-3, 1e-4) if (s, kind) in o))
