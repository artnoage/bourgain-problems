"""
End-to-end check of the deterministic part 3.3 of the note in high precision:
identities (d), (3.4), the lower bound (3.5), the perturbation bounds (b), (c), (f)
and the implication (g), for random potentials and random k.
"""
import random
import mpmath as mp

mp.mp.dps = 90
random.seed(3)
B = 7
D0 = mp.mpf(2 * B + 4)
B2 = B + 2


def eig(V, lo, hi):
    n = hi - lo + 1
    H = mp.zeros(n)
    for a in range(n):
        H[a, a] = V[lo + a]
        if a + 1 < n:
            H[a, a + 1] = H[a + 1, a] = 1
    E, U = mp.eigsy(H)
    return [E[i] for i in range(n)], U


def G(V, lo, hi, E):
    """<delta_lo,(H_[lo,hi]-E)^{-1} delta_lo> by the continued fraction from the right end"""
    g = mp.mpf(0)
    for x in range(hi, lo - 1, -1):
        g = 1 / (V[x] - E - g)
    return g


worst = {}
cnt = {}
def rec(name, ratio):
    worst[name] = max(worst.get(name, mp.mpf(0)), ratio)

R = 30
N = 2 * R + 1
for trial in range(25):
    V = {x: mp.mpf(random.uniform(-B, B)) for x in range(-R, R + 1)}
    E, U = eig(V, -R, R)
    phi = lambda i, x: U[x + R, i] if -R <= x <= R else mp.mpf(0)
    centre = [max(range(-R, R + 1), key=lambda x: (abs(phi(i, x)), -x)) for i in range(N)]
    inner = [i for i in range(N) if abs(centre[i]) <= R // 2]
    q = random.randint(1, 4)
    S = random.sample(inner, q)
    k = {i: random.choice([-2, -1, 1, 2]) for i in S}
    istar = max(S, key=lambda i: centre[i])
    xs = centre[istar]
    ell, J = 11, 3
    z = xs + ell
    if z + J + 2 > R:
        continue
    zeta = max(abs(phi(i, x)) for i in S for x in range(z, R + 1))
    Em, _ = eig(V, -R, z)
    Ep, _ = eig(V, z + J + 1, R)
    gam = min([abs(a - b) for a in Em for b in Ep] + [abs(E[i] - E[j]) for i in range(N) for j in range(i)]
              + [abs(Em[i] - Em[j]) for i in range(len(Em)) for j in range(i)] + [mp.mpf(1)])
    cnt['used'] = cnt.get('used',0)+1
    cnt['zeta<=gamma/8'] = cnt.get('zeta<=gamma/8',0)+(1 if zeta<=gam/8 else 0)
    v = [None] + [V[z + J + 1 - j] for j in range(1, J + 1)]
    alpha = lambda x: sum(k[i] * phi(i, x) ** 2 for i in S)

    def psi(e, M):
        p = [M, mp.mpf(1)]
        for j in range(1, J + 1):
            p.append((e - v[j]) * p[j] - p[j - 1])
        return p

    lhs = {j: mp.mpf(0) for j in range(1, J + 1)}
    c2 = mp.mpf(0)
    for i in S:
        # (b)
        near = min(Em, key=lambda t: abs(t - E[i]))
        rec("(b) |E_i-e_i|/(2 zeta)", abs(near - E[i]) / (2 * zeta))
        # (c)
        Mp = -G(V, z + J + 1, R, E[i])
        M = -G(V, z + J + 1, R, near)
        rec("(c) identity phi(z+J+1)=M' phi(z+J)", abs(phi(i, z + J + 1) - Mp * phi(i, z + J)) / (abs(phi(i, z + J + 1)) + abs(phi(i, z + J))))
        rec("(c) |M'| gamma/2 (if zeta<=gamma/8)", abs(Mp) * gam / 2 if zeta <= gam / 8 else mp.mpf(0))
        rec("(c) |M-M'| / (4 zeta gamma^-2) (if zeta<=gamma/8)", abs(M - Mp) / (4 * zeta / gam ** 2) if zeta <= gam / 8 else mp.mpf(0))
        pp, p = psi(E[i], Mp), psi(near, M)
        for j in range(0, J + 2):
            rec("(d) identity", abs(phi(i, z + J + 1 - j) - phi(i, z + J) * pp[j]) / abs(phi(i, z + J)) / D0 ** j)
        for j in range(1, J + 1):
            lhs[j] += k[i] * phi(i, z + J) ** 2 * pp[j] ** 2
            if zeta <= gam / 8:
                rec("(f) |psi^2-psi'^2| / bound", abs(p[j] ** 2 - pp[j] ** 2) / (60 * J * D0 ** (2 * J) * zeta / gam ** 3))
        c2 += (k[i] * phi(i, z + J) ** 2) ** 2
    for j in range(1, J + 1):
        rec("(3.4) identity", abs(lhs[j] - alpha(z + J + 1 - j)) / (abs(alpha(z + J + 1 - j)) + mp.mpf(10) ** (-60)))
    low = gam ** 2 / (9 * N) * D0 ** (-2 * (ell + J))
    rec("(3.5) bound/|c'|", low / mp.sqrt(c2))
for n, r in worst.items():
    print("%-55s worst ratio %s   %s" % (n, mp.nstr(r, 4), "OK" if (r <= 1 if "identity" not in n else r < mp.mpf(10) ** (-40)) else "CHECK"))
print('trials used', cnt)
