"""Exceptional case of case 3 of Lemma 10.6: mu_2 = 0, m_b2 = 0, kappa_4 = -kappa_5: test of the replacement solutions for ALL data in a box (exact)."""
from enum_e import *
R, RM = 4, 8
cnt = {}
for m1 in itertools.product(range(-R, R + 1), repeat=3):
    for mu1 in range(-RM, RM + 1):
        if mu1 == 0:
            continue
        nu = mu1 + Fr(s(m1), 2)
        for a2, c2 in itertools.product(range(-R, R + 1), repeat=2):
            m2 = (a2, 0, c2)
            if Fr(s(m2), 2) != nu:
                continue
            if (nu - mu1) ** 2 + nu ** 2 + Fr(m1[0] ** 2 + m1[2] ** 2 + a2 ** 2 + c2 ** 2, 2) != 2 + 2 * nu * nu:
                continue
            k = [nu - mu1 + m1[0], 2 * (nu - mu1), nu - mu1 + m1[2], m2[0] - nu, m2[2] - nu]
            assert k[3] == -k[4]
            v = [Fr(0)] * 5
            if k[3] == 0:
                v[3] = Fr(1); lab = 'k4=k5=0'
            elif nu == mu1:
                v[1] = Fr(1); lab = 'nu=mu'
            else:
                v[1] = Fr(1); i = 3 if k[3] * k[1] < 0 else 4; v[i] = -Fr(k[1]) / k[i]; lab = 'nu!=mu'
            assert sum(a * b for a, b in zip(k, v)) == 0 and min(v) >= 0
            t = v[3] + v[4]; y1 = v[:3]; y2 = [v[3], Fr(0), v[4]]
            y = [*y1, (t - s(y1)) / 2, *y2, Fr(0)]
            mm = [*m1, mu1, *m2, 0]
            G = [[G_0[i][j] + Fr(mm[i] * mm[j], 2) for j in range(8)] for i in range(8)]
            x = solve(G, y); assert x is not None
            e2 = sum(a * b for a, b in zip(x, y)); 
            ok = e2 < 0
            cnt[(lab, ok)] = cnt.get((lab, ok), 0) + 1
print(cnt)
