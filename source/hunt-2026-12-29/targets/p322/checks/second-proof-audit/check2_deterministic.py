"""Random tests of the deterministic statements: Lemma 2(ii), Lemma 3, Lemma 4, monotonicity of J_j,
all couplings and energies (the statements do not need small lambda)."""
import numpy as np, sys, math
from multiprocessing import Pool

PI = math.pi


def U(theta, s):
    """lift of the shear cot -> cot + s, continuous and monotone, fixes pi*Z"""
    k = math.floor(theta / PI)
    x = theta - PI * k
    if x <= 0.0 or x >= PI:
        return theta
    return PI * k + math.atan2(math.sin(x), math.cos(x) + s * math.sin(x))


def left_phases(V, lam, E):
    """lifts of theta^L_j, j=0..n"""
    th = [0.0]
    for v in V:
        th.append(U(th[-1] + PI / 2, E - lam * v))
    return th


def right_phases(V, lam, E):
    n = len(V)
    th = [0.0] * (n + 1)
    th[n] = PI / 2
    for j in range(n, 0, -1):
        th[j - 1] = U(th[j], -(E - lam * V[j - 1])) - PI / 2
    return th


def H(V, lam):
    n = len(V)
    return np.diag(lam * np.array(V, float)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


def work(seed):
    rng = np.random.default_rng(seed)
    out = dict(l3=0, l3bad=0, l2bad=0, l4=0, l4bad=0, mono=0, monobad=0, minsum=9.0, l4ratio=0.0)
    for _ in range(150):
        lam = float(rng.choice([0.05, 0.1, 0.3, 0.6, 1.0, 1.5, 2.5]))
        n = int(rng.integers(2, 45))
        V = rng.choice([-1, 1], size=n)
        if rng.random() < 0.4:   # symmetric potentials: strong tunnelling, very small gaps
            m = (n + 1) // 2
            V = np.concatenate([V[:m], V[:m][::-1]])
            n = len(V)
        ev = np.linalg.eigvalsh(H(V, lam))
        gaps = np.diff(ev)
        i = int(np.argmin(gaps)) if rng.random() < 0.7 else int(rng.integers(0, n - 1))
        E1, E2 = ev[i], ev[i + 1]
        g = E2 - E1
        if g < 1e-7:
            continue
        # Lemma 3 on I = [E1, E2], tolerance for rounding: enlarge I by 1e-3 of its length
        a, b = E1 - 1e-3 * g, E2 + 1e-3 * g
        La, Lb = left_phases(V, lam, a), left_phases(V, lam, b)
        Ra, Rb = right_phases(V, lam, a), right_phases(V, lam, b)
        for j in range(n + 1):
            ol, orr = La[j] - Lb[j], Rb[j] - Ra[j]
            out['l3'] += 1
            if ol < -1e-7 or orr < -1e-7:
                out['l2bad'] += 1
            out['minsum'] = min(out['minsum'], ol + orr)
            if max(ol, orr) < PI / 2:
                out['l3bad'] += 1
        # Lemma 4: energy window where the left phase moves by exactly pi/2
        for _k in range(3):
            j = int(rng.integers(1, n + 1))
            E0 = float(rng.uniform(-2 - lam - 0.3, 2 + lam + 0.3)) if rng.random() < 0.5 else float(ev[int(rng.integers(0, n))] + 1e-3 * rng.normal())
            osc = lambda d: left_phases(V[:j], lam, E0 - d)[j] - left_phases(V[:j], lam, E0 + d)[j]
            lo, hi = 0.0, 50.0
            if osc(hi) < PI / 2:
                continue
            for _b in range(80):
                mid = (lo + hi) / 2
                if osc(mid) >= PI / 2:
                    hi = mid
                else:
                    lo = mid
            d = hi
            if d < 1e-7:
                continue
            for eps in (0.9, 0.5, 0.2, 0.1, 0.03, 0.01, 0.001):
                out['l4'] += 1
                compl = PI - osc(24 / eps * d)
                if compl > 2 * eps + 1e-9:
                    out['l4bad'] += 1
                # smallest R with complement <= 2 eps
                lo2, hi2 = 1.0, 24 / eps
                for _b in range(50):
                    mid = (lo2 + hi2) / 2
                    if PI - osc(mid * d) <= 2 * eps:
                        hi2 = mid
                    else:
                        lo2 = mid
                out['l4ratio'] = max(out['l4ratio'], hi2 * eps)
        # monotonicity used in the second derivation: J_{j+1} contains A_{j+1}(E0) J_j
        E0 = float(rng.uniform(-2 - lam, 2 + lam))
        rho = 10 ** float(rng.uniform(-6, -0.5))
        Lp, Lm = left_phases(V, lam, E0 + rho), left_phases(V, lam, E0 - rho)
        for j in range(n):
            s = E0 - lam * V[j]
            ip, im = U(Lp[j] + PI / 2, s), U(Lm[j] + PI / 2, s)
            out['mono'] += 1
            if not (Lp[j + 1] <= ip + 1e-9 and Lm[j + 1] >= im - 1e-9 and ip - Lp[j + 1] <= rho + 1e-9 and Lm[j + 1] - im <= rho + 1e-9):
                out['monobad'] += 1
    return out


if __name__ == '__main__':
    with Pool(8) as p:
        res = p.map(work, range(int(sys.argv[1]) if len(sys.argv) > 1 else 64))
    tot = {}
    for k in res[0]:
        if k == 'minsum':
            tot[k] = min(r[k] for r in res)
        elif k == 'l4ratio':
            tot[k] = max(r[k] for r in res)
        else:
            tot[k] = sum(r[k] for r in res)
    print(tot)
    print("minsum should be >= pi =", PI, " ; l4ratio = largest needed R*eps (text uses 24)")
