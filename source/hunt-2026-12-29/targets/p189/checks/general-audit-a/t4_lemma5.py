r"""Direct test of the identities and inequalities in the proof of Lemma 5 with real Hamiltonians, 50 digits.
Usage: python3 t4_lemma5.py D R d B seed"""
import sys, random, itertools, time
import mpmath as mp

D, Rr, d, B, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
mp.mp.dps = 50
random.seed(seed)
t0 = time.time()
box = list(itertools.product(range(-Rr, Rr + 1), repeat=D))
V = {x: mp.mpf(random.uniform(-B, B)) for x in box}
N = len(box)
nb = lambda x: [tuple(x[i] + (s if i == j else 0) for i in range(D)) for j in range(D) for s in (1, -1)]
dist = lambda x, y: max(abs(a - b) for a, b in zip(x, y))


def H(pts):
    idx = {p: i for i, p in enumerate(pts)}
    M = mp.zeros(len(pts))
    for p, i in idx.items():
        M[i, i] = V[p]
        for q in nb(p):
            if q in idx:
                M[i, idx[q]] = mp.mpf(1)
    return M, idx


def eig(pts):
    M, idx = H(pts)
    E, Q = mp.eigsy(M)
    return [E[i] for i in range(len(pts))], Q, idx


E, Q, idx = eig(box)
centre = []
for i in range(N):
    centre.append(max(box, key=lambda x: (abs(Q[idx[x], i]), [-c for c in x])))
D0 = 2 * B + 4 * D
gapL = min(E[i + 1] - E[i] for i in range(N - 1))

# modes in the combination: random modes with centres in |x|<=R/2 and (D=2, small box) far from z
if D == 1:
    cand = [i for i in range(N) if dist(centre[i], (0,) * D) <= Rr / 2]
    q = random.randint(1, 5)
    S = random.sample(cand, q)
else:
    cand = [i for i in range(N) if centre[i][0] <= -Rr + 2 * 2]
    q = random.randint(1, 5)
    S = random.sample(cand, q)
i1 = max(S, key=lambda i: centre[i][0])
a = centre[i1][0]
# the path of Lemma 5
y = centre[i1]
steps = 0
target = a + 3 * d if D == 1 else min(a + 3 * d, Rr - d - 1)
while y[0] < target:
    yp = (y[0] + 1,) + y[1:]
    pts = [yp] + [w for w in nb(yp) if w != y and w in idx]
    best = max(pts, key=lambda w: abs(Q[idx[w], i1]))
    assert abs(Q[idx[best], i1]) >= abs(Q[idx[y], i1]) / D0
    y = best
    steps += 1
z = y
ok = {}
ok['z in Lambda0'] = dist(z, (0,) * D) <= Rr - d - 1
ok['(4.8)'] = abs(Q[idx[z], i1]) >= mp.mpf(D0) ** (-steps) * mp.sqrt(mp.mpf(1) / N) and steps <= 3 * d
print(f"D={D} N={N} d={d} B={B} seed={seed}: S={S}, centres={[centre[i] for i in S]}, z={z}, steps={steps}, |phi_i1(z)|={mp.nstr(abs(Q[idx[z], i1]), 5)}")

near = [x for x in box if dist(x, z) <= d + 1]
eta = max(abs(Q[idx[x], i]) for i in S for x in near)      # local version of (4.9)

P1 = [x for x in box if x != z]
E1, Q1, id1 = eig(P1)
Bz = [x for x in box if dist(x, z) <= d]
P2 = [x for x in box if dist(x, z) > d]
P3 = [x for x in Bz if x != z]
E2, Q2, id2 = eig(P2)
E3, Q3, id3 = eig(P3)
gapH1 = min(E1[i + 1] - E1[i] for i in range(N - 2))
gapE2 = min(abs(e - f) for e in E2 for f in E3)
gamma = min(gapL, gapH1, gapE2, mp.mpf(1))
print("   gamma (actual) =", mp.nstr(gamma, 5), " eta_loc =", mp.nstr(eta, 5))
Y = nb(z)
c = [sum(Q1[id1[w], l] for w in Y) ** 2 for l in range(N - 1)]
etaE5 = max(sum(abs(Q3[id3[y_], l] * Q3[id3[w], l]) for l in range(len(P3))) for y_ in Y for w in Bz if dist(w, z) == d)


def Phi(e):
    return e - sum(sum(Q3[id3[w], l] for w in Y) ** 2 / (e - E3[l]) for l in range(len(P3)))


jm = {}
vj = {}
lamt = {}
res = []
for i in S:
    j = min(range(N - 1), key=lambda l: abs(E1[l] - E[i]))
    jm[i] = j
    lj = E1[j]
    vj[i] = lj - sum(c[l] / (lj - E1[l]) for l in range(N - 1) if l != j)
    tau = lambda e: e + sum(c[l] * e / ((lj - E1[l]) * (lj - E1[l] + e)) for l in range(N - 1) if l != j)
    # solve (4.3) near 0 by fixed point iteration e = c_j/(v_j - V_z + tau(e))
    e = mp.mpf(0)
    for _ in range(60):
        e = c[j] / (vj[i] - V[z] + tau(e))
    r1 = abs(E[i] - lj)
    ok[f'|E-lambda|<=2 sqrt(D) eta [{i}]'] = r1 <= 2 * mp.sqrt(D) * eta
    ok[f'c_j<=theta^2 [{i}]'] = c[j] <= (12 * D * eta / gamma) ** 2
    ok[f'E=lambda+e_j(V_z) [{i}]'] = abs(E[i] - lj - e) <= mp.mpf(10) ** (-38)
    s1 = abs(V[z] - vj[i])
    ok[f'(ii) c_j>=9/16 s1^2 phi^2 [{i}]'] = c[j] >= mp.mpf(9) / 16 * s1 ** 2 * Q[idx[z], i] ** 2 * (1 - mp.mpf(10) ** (-20))
    lt = min(E2, key=lambda f: abs(f - lj))
    lamt[i] = lt
    ok[f'|lambda-lambda~| [{i}]'] = abs(lj - lt) <= 4 * D * mp.sqrt(N) * eta
    Phij = Phi(lt)
    bound = mp.sqrt(2 * D) * 4 * D * mp.sqrt(N) * max(eta, etaE5) / gamma ** 2 + mp.sqrt(c[j]) * 2 * mp.sqrt(2 * D) / gamma + (1 + 8 * D / gamma ** 2) * abs(lj - lt)
    ok[f'|v_j-Phi_z(lambda~)| [{i}]'] = abs(vj[i] - Phij) <= bound
    res.append((i, mp.nstr(r1, 4), mp.nstr(c[j], 4), mp.nstr(c[j] / (vj[i] - V[z]), 4), mp.nstr(E[i] - lj, 4), "v_j=" + mp.nstr(vj[i], 8), "|v_j-Phi|=" + mp.nstr(abs(vj[i] - Phij), 4),
                "err(4.4)=" + mp.nstr(abs(e - c[j] / (vj[i] - V[z])), 4)))
ok['injective'] = len(set(jm.values())) == len(S)
for r in res:
    print("   ", r)
print("   ALL OK" if all(ok.values()) else "   FAILED: " + str([k for k, v in ok.items() if not v]), " time %.0fs" % (time.time() - t0), flush=True)
