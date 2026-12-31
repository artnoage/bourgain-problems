"""Use of Parts 0-3 in Part 4: normal form, Lemma 4.2, and the nine certificate coins of 8.2, 8.5 as coins of the strata."""
import numpy as np
from qw import critical_points, summary, Z
from walls import pair_coin, Dk, refine
r2 = np.sqrt(2)


def frame(a, b):
    n = np.hypot(a, b); ah, bh = a / n, b / n
    return np.stack([np.array([1, -1, 0, 0]) / r2, np.array([0, 0, 1, -1]) / r2, np.array([bh, bh, -ah, -ah]) / r2], 1), ah, bh


def coin(K, a=1., b=1.):
    F, ah, bh = frame(a, b)
    u = np.array([a, a, b, b]); u = u / np.linalg.norm(u)
    I = np.eye(3)
    return np.outer(u, u) + F @ (K - 1j * I) @ np.linalg.inv(K + 1j * I) @ F.T


def Kof(C, u1):
    """normal form at the critical point (1,[u1]), u1=(a,a,b,b) real"""
    F, ah, bh = frame(u1[0].real, u1[2].real)
    Cpp = F.T @ C @ F
    I = np.eye(3)
    return 1j * (I + Cpp) @ np.linalg.inv(I - Cpp), ah, bh


def Pdata(K):
    Kp = K[:2, :2]; k = K[:2, 2]
    adj = np.array([[Kp[1, 1], -Kp[0, 1]], [-Kp[1, 0], Kp[0, 0]]])
    m = (adj @ k).real
    c0 = (K[2, 2] * np.linalg.det(Kp) - k.conj() @ adj @ k).real
    return Kp, k, adj, m, c0


def report(name, K, r0=None, kap=None):
    C = coin(K)
    Kp, k, adj, m, c0 = Pdata(K)
    p, q, x, y = Kp[0, 0].real, Kp[1, 1].real, Kp[0, 1].real, Kp[0, 1].imag
    cps = critical_points(C, N=64)
    E0 = [r for r in cps if min(r['omega'], np.pi - r['omega']) < 1e-7]
    oth = sorted(min(r['omega'], np.pi - r['omega']) for r in cps if min(r['omega'], np.pi - r['omega']) >= 1e-7)
    txt = []
    for r in E0:
        T = r['T'] if abs(r['T'][0] * r['T'][1] - 1) < 1e-6 else r['T']
        s = np.sign((T[0] * T[1]).real)
        # T = D(kappa) up to sign: energy 0 mod pi
        k1, k2 = np.angle(T[0]), np.angle(T[2])
        if np.linalg.norm(T - Dk([k1, k2])) > 1e-6:
            txt.append('T not of the form D(kappa)')
        X, v = (1 / np.tan(k1 / 2) if abs(k1) > 1e-7 else np.inf), (1 / np.tan(k2 / 2) if abs(k2) > 1e-7 else np.inf)
        txt.append('%s(X=%.5f,v=%.5f)' % (r['type'], X, v))
    en = sorted(r['omega'] for r in cps)
    gaps = np.diff(en + [en[0] + np.pi])
    print('%-6s unitary %.0e detQ=%.3f pq=%.3f detK\'=%.3f | energy 0: %s | next energies %.3f | all: %s, smallest other gap %.3g' % (
        name, np.linalg.norm(C.conj().T @ C - np.eye(4)), p * q - x * x, p * q, np.linalg.det(Kp).real, '; '.join(txt), oth[0], summary(cps), sorted(gaps)[1]))
    return C, cps


def Sig(r):
    return np.array([[0, 0, r[0]], [0, 0, r[1]], [r[0], r[1], 0]], float)


print('--- the eight pair coins of 8.5')
eta = r2 * np.array([.5, -1 / 3]); r0 = np.array([.5, -1 / 3]) / r2
for name, (p, q, x, y) in {'SS+': (1, 1, 5 / 4, .5), 'SS-': (1, -1, 3 / 4, .5), 'EE+': (1, 1, 3 / 5, 2 / 5), 'EE-': (1, 1, 3 / 5, 6 / 5)}.items():
    Kp = np.array([[p, x + 1j * y], [x - 1j * y, q]])
    B = np.concatenate([np.eye(2), 1j * eta[:, None]], 1)
    K = B.conj().T @ Kp @ B + Sig(r0)
    report(name, K)
r0 = np.array([1 / 3, -.5]) / r2
for name, m, K33 in (('B>', 1 / 5 + 1j / 7, 1.), ('B<', 1 / 5 + 1j / 2, -.5)):
    z = np.array([1, .5 + 1j]); mu = r2 * m
    K = np.zeros((3, 3), complex)
    K[:2, :2] = np.outer(z, z.conj()); K[:2, 2] = r0 + mu * z; K[2, :2] = K[:2, 2].conj(); K[2, 2] = K33
    print('   lambda K33 - |mu|^2 =', K33 - abs(mu) ** 2)
    report(name, K)
for name, cp in (('C+', 5 / 8), ('C-', -5 / 8)):
    K = np.zeros((3, 3), complex)
    K[0, 0] = 1; K[0, 1] = 1 + .5j; K[1, 0] = 1 - .5j
    K[:2, 2] = np.array([3 / 20 + .7j, -1 / 6 + 1j]) / (2 * r2); K[2, :2] = K[:2, 2].conj(); K[2, 2] = (1 - 16 * cp) / 20
    Kp, k, adj, m, c0 = Pdata(K)
    x = 1.
    print("   c' =", c0 - m[0] ** 2 / x ** 2 - 2 * m[0] * m[1] / x, ' v_0 =', m[0] * r2 / x)
    report(name, K)
print('--- the fold coin of 8.2')
C = np.array([np.array([225 + 189j, 489 + 27j, 78 - 702j, 274 + 486j]) / 1066, np.array([-447 - 77j, 393 - 11j, 442 + 286j, 678 - 198j]) / 1066,
              np.array([297 - 49j, 347 - 7j, 39 + 182j, -150 - 126j]) / 533, np.array([347 - 7j, -255 - 1j, 234 + 26j, 207 - 18j]) / 533])
K = np.array([[-1, 1 + 1j, 1j / r2], [1 - 1j, -1, 1j / (2 * r2)], [-1j / r2, -1j / (2 * r2), 0]])
print('unitary %.1e, coin from K %.1e' % (np.linalg.norm(C.conj().T @ C - np.eye(4)), np.linalg.norm(C - coin(K))))
cps = critical_points(C, N=64, iters=200, tol=1e-9)
print('critical energies (mod pi) and types (the fold itself converges slowly):', [(round(float(r['omega']), 6), r['type'], '%.1e' % r['det']) for r in cps])

print('--- random coins of 2.4 (A),(B),(C0),(C0\') in the normal form of Lemma 4.2')
rng = np.random.default_rng(77)
for cls in ('A', 'B', 'C0', 'C0p'):
    out = []
    for t in range(60):
        C, u1, u2, kap, res = pair_coin(rng, cls)
        K, ah, bh = Kof(C, u1)
        if np.linalg.norm(K - K.conj().T) > 1e-6 * np.linalg.norm(K):
            continue
        Kp, k, adj, m, c0 = Pdata(K)
        p, q, x, y = Kp[0, 0].real, Kp[1, 1].real, Kp[0, 1].real, Kp[0, 1].imag
        sc = np.linalg.norm(Kp) ** 2
        if cls in 'AB':
            r = np.array([bh / np.tan(kap[0] / 2), -ah / np.tan(kap[1] / 2)])
            P = c0 + 2 * m @ r - (q * r[0] ** 2 - 2 * x * r[0] * r[1] + p * r[1] ** 2)
            dP = 2 * m - 2 * np.array([q * r[0] - x * r[1], -x * r[0] + p * r[1]])
            sP = abs(c0) + abs(2 * m @ r) + sc ** .5 * (r @ r)
            out.append((abs(P) / sP, abs(dP).max() / (abs(m).max() + sc ** .5 * np.linalg.norm(r)), abs(np.linalg.det(Kp)) / sc))
        elif cls == 'C0':
            out.append((abs(q) / sc ** .5, abs(1 / np.tan(kap[1] / 2) - m[0] / (ah * x)), abs(np.linalg.det(Kp)) / sc))
        else:
            out.append((abs(p) / sc ** .5, 0, abs(np.linalg.det(Kp)) / sc))
    o = np.array(out)
    print(cls, 'max of (P or q or p), grad P or v_0-m_1/(a^x):', o[:, 0].max(), o[:, 1].max(), " |det K'|: min %.1e max %.1e" % (o[:, 2].min(), o[:, 2].max()))
