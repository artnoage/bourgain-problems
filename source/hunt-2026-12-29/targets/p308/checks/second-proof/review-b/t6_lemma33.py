"""t6: Lemma 3.3.  v_2=0, W=[-h,h], h=1, b=1 minus gaps of relative density ~om at every dyadic scale (+ one-sided cut-offs).
X=(v-z)/(v-zeta).  Exact integrals.  Prints sup over zeta of |E X|^2/E|X|^2 divided by (omega(h)+sqrt(w/h)); must stay bounded."""
import numpy as np
rng = np.random.default_rng(2)
import time
t0 = time.time()
for w in (1e-2, 1e-3, 1e-4, 1e-5):
    for om in (.003, .01):
        z = -1j * w
        worst = 0
        arg = None
        for trial in range(150):
            gaps = []
            for k in range(0, 24):
                for s in (-1, 1):
                    if rng.random() < .8:
                        L = 2. ** -k
                        g = om * L * rng.choice([1., .3, .1]) * .5
                        c = s * rng.uniform(.5 * L + g, L - g)
                        gaps.append((c - g / 2, c + g / 2))
            gaps = np.array(sorted(gaps))
            r = np.concatenate([[-1], gaps[:, 1]]), np.concatenate([gaps[:, 0], [1]])
            l_, r_ = r
            rad = np.unique(np.concatenate([abs(gaps).ravel(), [1.]]))
            meas = lambda R: np.clip(np.minimum(gaps[:, 1], R) - np.maximum(gaps[:, 0], -R), 0, None).sum()
            omh = max(meas(R) / (2 * R) for R in rad if R > 0)
            # candidates for zeta: in gaps, at edges, near 0, outside W, all imaginary parts
            G = gaps[rng.integers(len(gaps), size=300)]
            xi = np.concatenate([G[:, 0] + (G[:, 1] - G[:, 0]) * rng.random(300), G[:, 0] + (G[:, 1] - G[:, 0]) * (1 + 10. ** rng.uniform(-6, 1, 300)),
                                 rng.choice([-1, 1], 300) * 10. ** rng.uniform(-6, 1, 300)])
            et = 10. ** rng.uniform(-10, 1, len(xi))
            ze = xi + 1j * et
            P = lambda p, c: c[:, None] * (np.log(r_[None] - p[:, None]) - np.log(l_[None] - p[:, None]))
            one = np.ones(len(ze))
            zb = np.conj(z)
            J1 = (P(z * one, 1 / ((z - zb) * (z - ze))) + P(zb * one, 1 / ((zb - z) * (zb - ze))) + P(ze, 1 / ((ze - z) * (ze - zb)))).sum(1) * w / np.pi
            Z = ((np.arctan(r_ / w) - np.arctan(l_ / w)) / np.pi).sum()
            EX = 1 + (ze - z) * J1 / Z
            EX2 = 1 + 2 * ((ze - z) * J1 / Z).real + abs(ze - z) ** 2 * J1.imag / et / Z
            ok = EX2 > 1e-9
            q = np.where(ok, abs(EX) ** 2 / np.where(ok, EX2, 1), 0) / (omh + np.sqrt(w))
            i = q.argmax()
            if q[i] > worst:
                worst, arg = q[i], (omh, ze[i], abs(EX[i]) ** 2 / EX2[i])
        print("w/h=%.0e om~%.3f: sup ratio/(omega+sqrt(w/h)) = %.3f   (omega=%.4f, zeta=%.2e%+.2ei, ratio=%.2e)" % (w, om, worst, arg[0], arg[1].real, arg[1].imag, arg[2]))
print("%.0f s" % (time.time() - t0))
