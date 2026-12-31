"""Find the one failing case of the double precision test in check3 and recompute it with 80 digits."""
import mpmath as mp
src = open('check3_harmonic_trial.py').read()
src = src.replace("        if lhs > (R + 1) * delta * (1 + 1e-6) + 1e-12 or Y < 0.75 - 1e-9:\n            bad += 1",
 "        if lhs > (R + 1) * delta * (1 + 1e-6) + 1e-12 or Y < 0.75 - 1e-9:\n            bad += 1\n            CASES.append((lam, M, [int(v) for v in V], E0, R, delta, a, j, lhs, Y))")
src = src.split("# ---------- Lemma 6")[0]
CASES = []
exec(src, globals())
mp.mp.dps = 80
for lam, M, V, E0, R, delta, a, j, lhs, Y in CASES:
    lam, E0, delta, a = mp.mpf(lam), mp.mpf(E0), mp.mpf(delta), mp.mpf(a)
    phi = [mp.mpf(0)] * (M + 2)
    phi[M + 1], phi[M] = mp.cos(a), mp.sin(a)
    for i in range(M, 0, -1):
        phi[i - 1] = (E0 - lam * V[i - 1]) * phi[i] - phi[i + 1]
    def cross(E):
        u0, u1 = mp.mpf(0), mp.mpf(1)
        for i in range(1, j + 1):
            u0, u1 = u1, (E - lam * V[i - 1]) * u1 - u0
        return u1 * phi[j] - u0 * phi[j + 1]
    # all sign changes in the window
    N = 4000; w = R * delta; xs = [E0 - w + 2 * w * k / N for k in range(N + 1)]; fs = [cross(x) for x in xs]
    for k in range(N):
        if fs[k] * fs[k + 1] <= 0:
            lo, hi, fl = xs[k], xs[k + 1], fs[k]
            for _ in range(250):
                m = (lo + hi) / 2; fm = cross(m)
                if fl * fm <= 0: hi = m
                else: lo, fl = m, fm
            E = (lo + hi) / 2
            u = [mp.mpf(0), mp.mpf(1)]
            for i in range(1, j + 1): u.append((E - lam * V[i - 1]) * u[i] - u[i - 1])
            n2 = phi[j] ** 2 + phi[j + 1] ** 2
            rho = (u[j + 1] * phi[j + 1] + u[j] * phi[j]) / n2
            psi = [mp.mpf(0)] * (M + 4)
            for i in range(1, j + 1): psi[i] = u[i]
            for i in range(j + 1, M + 1): psi[i] = rho * phi[i]
            res = [psi[i + 1] + psi[i - 1] + (lam * V[i - 1] - E0) * psi[i] for i in range(1, M + 3)]
            q = mp.norm(res) / mp.norm(psi)
            print("double: ratio/((R+1)delta) = %.6g, Y=%.6f | 80 digits: ratio/((R+1)delta) = %s, |E-E0|/(R delta) = %s, |phi_j| = %s, R=%g delta=%s" % (
                lhs / ((R + 1) * float(delta)), Y, mp.nstr(q / ((R + 1) * delta), 8), mp.nstr(abs(E - E0) / (R * delta), 6), mp.nstr(mp.sqrt(n2), 6), R, mp.nstr(delta, 5)))
print('failing cases:', len(CASES))
