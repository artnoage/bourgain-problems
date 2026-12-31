"""Proposition 8, trial function, in 60-digit arithmetic (the double precision test had one failure from rounding)."""
import mpmath as mp, numpy as np, math
mp.mp.dps = 60
rng = np.random.default_rng(777)
cnt = bad = 0
minmargin = mp.mpf(10)
for trial in range(20000):
    if cnt >= 1500:
        break
    lam = mp.mpf(str(rng.choice([0.1, 0.3, 0.6, 1.0, 1.5])))
    M = int(rng.integers(6, 70))
    V = [int(v) for v in rng.choice([-1, 1], size=M + 3)]
    E0 = mp.mpf(float(rng.uniform(-2, 2))) * (1 + lam / 2)
    R = int(rng.choice([2, 5, 50, 1200]))
    delta = mp.mpf(10) ** (-float(rng.uniform(1, 12)))
    if 2 * (R + 1) * delta > 0.5:
        continue
    a = mp.mpf(float(rng.uniform(0, math.pi)))
    phi = [mp.mpf(0)] * (M + 2)
    phi[M + 1], phi[M] = mp.cos(a), mp.sin(a)
    for i in range(M, 0, -1):
        phi[i - 1] = (E0 - lam * V[i - 1]) * phi[i] - phi[i + 1]
    for j in range(1, M):
        nrm = mp.sqrt(phi[j] ** 2 + phi[j + 1] ** 2)
        if nrm < 1 / delta:
            continue

        def cross(E):
            u0, u1 = mp.mpf(0), mp.mpf(1)
            for i in range(1, j + 1):
                u0, u1 = u1, (E - lam * V[i - 1]) * u1 - u0
            return u1 * phi[j] - u0 * phi[j + 1], u0, u1

        lo, hi = E0 - R * delta, E0 + R * delta
        fl, fh = cross(lo)[0], cross(hi)[0]
        if fl * fh > 0:
            continue
        for _ in range(170):
            mid = (lo + hi) / 2
            fm = cross(mid)[0]
            if fl * fm <= 0:
                hi, fh = mid, fm
            else:
                lo, fl = mid, fm
        E = (lo + hi) / 2
        u = [mp.mpf(0), mp.mpf(1)]
        for i in range(1, j + 1):
            u.append((E - lam * V[i - 1]) * u[i] - u[i - 1])
        rho = (u[j + 1] * phi[j + 1] + u[j] * phi[j]) / nrm ** 2
        psi = [mp.mpf(0)] * (M + 4)   # psi[0..M+3]
        for i in range(1, j + 1):
            psi[i] = u[i]
        for i in range(j + 1, M + 1):
            psi[i] = rho * phi[i]
        res = [psi[i + 1] + psi[i - 1] + (lam * V[i - 1] - E0) * psi[i] for i in range(1, M + 3)]
        q = mp.norm(res) / mp.norm(psi)
        cnt += 1
        minmargin = min(minmargin, (R + 1) * delta / q)
        if q > (R + 1) * delta * (1 + mp.mpf(10) ** (-20)):
            bad += 1
            print("violation", lam, M, j, E0, R, delta, q / ((R + 1) * delta))
        break
print("tested", cnt, "violations", bad, " min (R+1)delta/ratio =", mp.nstr(minmargin, 6))
