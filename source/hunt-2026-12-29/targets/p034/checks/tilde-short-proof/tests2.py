"""Step 3 of Lemma 2: the claim (3.5) in the scale c_1 = 1, with the k of the note and with the smaller k of the second
derivation (entropy inequality in place of the exceptional set).  G = Z_N.  Numerical evidence is not proof."""
import math
import numpy as np
rng = np.random.default_rng(5)
N = 720
x = np.arange(N)
worst = {"note": 0.0, "entropy": 0.0}
expo = 0.0
ratioE = 0.0
cases = 0
for trial in range(60):
    delta = float(rng.choice([0.3, 0.5, 0.8]))
    kind = rng.integers(0, 3)
    if kind == 0:
        V = (x < rng.integers(4, 200)).astype(float)
    elif kind == 1:
        V = np.prod([1 + np.cos(2 * np.pi * a * x / N) for a in rng.integers(1, N, 4)], axis=0)
    else:
        V = (rng.random(N) < 0.03).astype(float) + 0.01
    V = V / V.mean()
    t = math.log(V.max())
    Vh = np.fft.fft(V) / N
    Sp = [c for c in range(1, N) if abs(Vh[c]) > delta / 2]
    if not Sp or t < 1e-6:
        continue
    m = min(len(Sp), int(rng.integers(1, 12)))
    chi = rng.choice(Sp, m, replace=False)
    a = rng.normal(size=m) + 1j * rng.normal(size=m)
    a *= (2 / delta) / np.abs(a).sum()          # sum |a| = 2 c_1/delta, c_1 = 1
    beta = 2 * math.sqrt(2) / delta
    g = sum(a[i] * np.exp(-2j * np.pi * chi[i] * x / N) for i in range(m))
    parts = np.concatenate([np.maximum(a.real, 0), np.maximum(a.imag, 0), np.maximum(-a.real, 0), np.maximum(-a.imag, 0)]) / beta
    p0 = 1 - parts.sum()
    assert p0 > -1e-12
    prob = np.append(parts, max(p0, 0.0)); prob /= prob.sum()
    vals = np.array([beta * (1j ** j) * np.exp(-2j * np.pi * chi[i] * x / N) for j in range(4) for i in range(m)] + [np.zeros(N)])
    cases += 1
    for name, k in [("note", math.ceil(16 / delta**2 * (t + math.log(6 / delta)))), ("entropy", max(1, math.ceil(4 * t / delta**2)))]:
        best = math.inf
        mgf = []
        lam = math.sqrt(2 * k * t) / beta
        for s in range(200):
            cnt = rng.multinomial(k, prob)
            gp = cnt @ vals / k
            u = (g - gp).real
            conv = np.real(np.fft.ifft(np.fft.fft(u) * np.fft.fft(V))) / N
            best = min(best, conv.max())
            mgf.append(np.mean(np.exp(lam * u)))
            # entropy inequality for this realisation
            assert conv.max() <= (t + math.log(mgf[-1])) / lam + 1e-9
            if name == "note":
                ratioE = max(ratioE, np.mean(u > 1) / 1.0)
        worst[name] = max(worst[name], best)
        expo = max(expo, math.log(np.mean(mgf)) / (lam**2 * beta**2 / (2 * k)))
print("cases:", cases)
print("best of 200 samples of sup_x Re((g_S' - g')*V)(x), worst case over the examples (must be <= 2 for c_1 = 1):", {k: round(v, 3) for k, v in worst.items()})
print("log E int exp(lambda u) divided by lambda^2 beta^2/(2k), largest value (must be <= 1 up to sampling error): %.3f" % expo)
