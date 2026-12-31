"""The single inequalities in the proof of Proposition 4 (and 3 (c)), for the maximisers nu^M on Z/p and explicit sigma."""
import numpy as np, math, time
from maximiser import *
from t1_helpers import add, qmax

rng = np.random.default_rng(341)
t0 = time.time()

def procedure(T, p, eta):
    c = eta * eta / 2
    S = {0}
    while True:
        for y in T:
            U = S | {(s + y) % p for s in S}
            if len(U) >= (1 + c) * len(S):
                S = U
                break
        else:
            return S

def run(p, nA, v, delta, eta, reps):
    chi = characters((p,))
    x = np.arange(p)
    worst = dict(info=0, single=0, comb=0, norm=-9, main=0)
    for r in range(reps):
        A = [(int(a),) for a in rng.choice(np.arange(1, p), size=nA, replace=False)]
        M = {a: math.sqrt(v / nA) * complex(*rng.standard_normal(2)) for a in A}
        f = function_of(M, (p,))
        g, kh, V, viol, gap, it = solve(f, delta)
        act, D = info(g, delta)
        if not act:
            continue
        S = procedure([a[0] for a in act], p, eta)
        poly = sum(chi((s,)) for s in S)
        sig = np.abs(poly) ** 2 / len(S)                    # density
        nu = g / p
        P = np.array([[nu[i] * sig[(j - i) % p] / p for j in range(p)] for i in range(p)])
        PY = P.sum(0)
        good = PY > 1e-300
        def cond(h):
            out = np.zeros(p)
            out[good] = (h @ P)[good] / PY[good]
            return out
        I = np.sum(P[P > 0] * np.log(P[P > 0] / np.outer(nu, PY)[P > 0]))
        Ds = np.mean(sig * np.log(np.maximum(sig, 1e-300)))
        assert I <= Ds + 1e-9 <= math.log(len(S)) + 2e-9
        worst["info"] = max(worst["info"], I / Ds)
        for a in act:
            w = chi(a)
            e = np.sum(nu * (np.abs(w) ** 2)) - np.sum(PY * (cond(w.real) ** 2 + cond(w.imag) ** 2))
            assert e <= eta ** 2 + 1e-9
            worst["single"] = max(worst["single"], e / eta ** 2)
        om, rep, l1sum = 0.0, 0.0, 0.0
        for a in A:
            for h0 in (chi(a).real, chi(a).imag):
                h, c = projection(h0, act, g, chi)
                C1 = np.abs(c[1:]).sum()
                nh = np.sum(nu * h * h)
                err = math.sqrt(max(0, nh - np.sum(PY * cond(h) ** 2)))
                assert err <= C1 * eta + 1e-8
                worst["comb"] = max(worst["comb"], err / (C1 * eta) if C1 > 1e-9 else 0)
                r2 = np.sum(PY * cond(h0) ** 2)
                assert nh <= 2 * err + r2 + 1e-8
                worst["norm"] = max(worst["norm"], nh - 2 * err - r2)
                om += nh; rep += r2; l1sum += C1
        om /= nA; rep /= nA; meanC1 = l1sum / (2 * nA)
        # Gibbs inequality with nu_M
        X = sum(chi(a).real for a in A) / nA
        gM = np.exp(f - logmean(f))
        DM = np.mean(g * (np.log(g) - np.log(gM)))
        dbl = np.log(sum(gM[i] * gM[j] * math.exp(2 * v * X[(i - j) % p]) for i in range(p) for j in range(p)) / p ** 2)
        right = 4 * meanC1 * eta + (2 * DM + I + dbl) / (2 * v)
        assert om <= right + 1e-8
        worst["main"] = max(worst["main"], om / right)
    print(f"Z/{p}, |A|={nA}, kappa^2 d={v}, delta={delta}, eta={eta}: max I(x;Y)/D(sigma)={worst['info']:.3f}, "
          f"max err^2/eta^2 for single characters={worst['single']:.3f}, max err/(C_1 eta)={worst['comb']:.3f}, "
          f"max(||h||^2-2err-E|E(Re a|Y)|^2)={worst['norm']:.3f}, max omega/right side={worst['main']:.3f}")

for eta in (1.0, 0.5, 0.25):
    run(31, 12, 2.0, 0.2, eta, 6)
    run(61, 40, 4.0, 0.2, eta, 4)
print(f"time {time.time()-t0:.1f} s")
