"""Exact test (Gaussian rationals) of (2.5)-(2.7), Lemma 3.2 with J-dependent coefficients,
of the identity {h2,chi} = -P# and {h0,chi_q} = -(Y-Z), and of the resonant part of T4.
Independent implementation."""
import itertools, random
from sympy import QQ_I, QQ, I
from sympy.polys.rings import ring

random.seed(12345)
idx = [-2, -1, 0, 1, 2]
nv = len(idx)
names = ["v%d" % i for i in range(nv)] + ["w%d" % i for i in range(nv)]
R, *gens = ring(names, QQ_I)
V = {l: gens[i] for i, l in enumerate(idx)}
W = {l: gens[nv + i] for i, l in enumerate(idx)}   # W = conj(v)
J = {l: V[l] * W[l] for l in idx}
i_ = QQ_I(0, 1)

def conj(P):
    out = R(0)
    for mon, c in P.terms():
        m2 = tuple(mon[nv:]) + tuple(mon[:nv])
        cc = QQ_I(c.x, -c.y)
        out += R({m2: cc})
    return out

def br(P, G):
    s = R(0)
    for l in idx:
        s += P.diff(V[l]) * G.diff(W[l]) - P.diff(W[l]) * G.diff(V[l])
    return s * (-i_)

def mono(n, m):
    p = R(1)
    for a in n: p *= V[a]
    for a in m: p *= W[a]
    return p

def kvec(n, m):
    return {l: n.count(l) - m.count(l) for l in idx}

def Omega(n, m):
    return sum(a * a for a in n) - sum(a * a for a in m)

def Zset(j):
    return [(n, m) for n in itertools.product(idx, repeat=j) for m in itertools.product(idx, repeat=j)
            if sum(n) == sum(m)]

def rat():
    return QQ(random.randint(-5, 5), random.randint(1, 4))

def randpolyJ(deg=2, terms=2):
    """random polynomial in J (as dict exponent->coeff in Gaussian rationals)"""
    p = R(0)
    for _ in range(terms):
        t = R(QQ_I(rat(), rat()))
        for _ in range(random.randint(0, deg)):
            t *= J[random.choice(idx)]
        p += t
    return p

# (2.7)
ok = True
Z2, Z3 = Zset(2), Zset(3)
for (n, m) in random.sample(Z2, 40) + random.sample(Z3, 20):
    x = mono(n, m); k = kvec(n, m)
    for l in idx:
        ok &= br(J[l], x) == i_ * k[l] * x
    L = sum((J[l] for l in idx), R(0)); h0 = sum((l * l * J[l] for l in idx), R(0))
    J2 = sum((J[l] ** 2 for l in idx), R(0))
    ok &= br(h0, x) == i_ * Omega(n, m) * x
    ok &= br(L, x) == R(0)
    ok &= br(J2, x) == 2 * i_ * sum((k[l] * J[l] for l in idx), R(0)) * x
print("(2.7) and special cases:", ok)

# Hamilton equations sign: J_l' = {J_l,G}; i v' = dG/dwbar
# d Psi[X_G] with X_G = -i dG/dvbar, checked against (2.5)
G = sum((c := QQ_I(rat(), rat())) * mono(n, m) + QQ_I(c.x, -c.y) * mono(m, n) for (n, m) in random.sample(Z2, 6))
assert conj(G) == G
Psi = sum(QQ_I(rat(), rat()) * mono(n, m) for (n, m) in random.sample(Z2, 6))
lhs = R(0)
for l in idx:
    xi = -i_ * G.diff(W[l]); xibar = conj(xi)
    lhs += Psi.diff(V[l]) * xi + Psi.diff(W[l]) * xibar
print("(2.5) dPsi[X_G] = {Psi,G} for real G, complex Psi:", lhs == br(Psi, G))

# Lemma 3.2 with coefficient functions of J.  Represent derivative w.r.t. J_l by formal variables.
RJ, *jg = ring(["j%d" % i for i in range(nv)], QQ_I)
JG = {l: jg[i] for i, l in enumerate(idx)}
def rp(terms=2, deg=2):
    p = RJ(0)
    for _ in range(terms):
        t = RJ(QQ_I(rat(), rat()))
        for _ in range(random.randint(0, deg)): t *= JG[random.choice(idx)]
        p += t
    return p
def ev(p):   # substitute J = |v|^2
    out = R(0)
    for mon, c in p.terms():
        t = R(c)
        for i, e in enumerate(mon): t *= J[idx[i]] ** e
        out += t
    return out

def bracket_family(F, G):
    """F,G : dict (n,m)->poly in J. returns Theta1,Theta2 (dicts) and max number of contributions"""
    T1, T2, cnt = {}, {}, {}
    for (n, m), f in F.items():
        k = kvec(n, m)
        for (np_, mp_), g in G.items():
            kp = kvec(np_, mp_)
            c = -i_ * f * sum((k[l] * g.diff(JG[l]) for l in idx), RJ(0)) + i_ * g * sum((kp[l] * f.diff(JG[l]) for l in idx), RJ(0))
            key = (n + np_, m + mp_)
            T2[key] = T2.get(key, RJ(0)) + c
            for p in range(len(n)):
                for q in range(len(mp_)):
                    if n[p] == mp_[q]:
                        key = (n[:p] + n[p+1:] + np_, m + mp_[:q] + mp_[q+1:])
                        T1[key] = T1.get(key, RJ(0)) - i_ * f * g; cnt[key] = cnt.get(key, 0) + 1
            for p in range(len(m)):
                for q in range(len(np_)):
                    if m[p] == np_[q]:
                        key = (n + np_[:q] + np_[q+1:], m[:p] + m[p+1:] + mp_)
                        T1[key] = T1.get(key, RJ(0)) + i_ * f * g; cnt[key] = cnt.get(key, 0) + 1
    return T1, T2, (max(cnt.values()) if cnt else 0)

def val(F):
    s = R(0)
    for (n, m), f in F.items(): s += ev(f) * mono(n, m)
    return s

ok = True
for trial in range(6):
    i, j = random.choice([(2, 2), (2, 3), (3, 2)])
    F = {z: rp() for z in random.sample(Zset(i), 5)}
    G = {z: rp() for z in random.sample(Zset(j), 5)}
    T1, T2, mx = bracket_family(F, G)
    ok &= br(val(F), val(G)) == val(T1) + val(T2)
    ok &= all(len(z[0]) == i + j - 1 and sum(z[0]) == sum(z[1]) for z in T1)
    ok &= all(len(z[0]) == i + j and sum(z[0]) == sum(z[1]) for z in T2)
print("Lemma 3.2 identity {F,G}=Theta1+Theta2:", ok)

# count 2ij for full families of ones (Gamma small)
for (i, j) in [(2, 2), (2, 3), (3, 3)]:
    ids = [-1, 0, 1]
    def Zs(j_): return [(n, m) for n in itertools.product(ids, repeat=j_) for m in itertools.product(ids, repeat=j_) if sum(n) == sum(m)]
    cnt = {}
    for (n, m) in Zs(i):
        for (np_, mp_) in Zs(j):
            for p in range(i):
                for q in range(j):
                    if n[p] == mp_[q]:
                        key = (n[:p] + n[p+1:] + np_, m + mp_[:q] + mp_[q+1:]); cnt[key] = cnt.get(key, 0) + 1
                    if m[p] == np_[q]:
                        key = (n + np_[:q] + np_[q+1:], m[:p] + m[p+1:] + mp_); cnt[key] = cnt.get(key, 0) + 1
    print("max number of products per coefficient, (i,j)=", (i, j), max(cnt.values()), "<= 2ij =", 2 * i * j)

# homological equations: chi = P/(i lam eps^2 k.J), {h2,chi} = -P: check with P=(k.J)*p so that chi is polynomial
lam, eps2 = QQ(3, 7), QQ(1, 10)
L = sum((J[l] for l in idx), R(0)); J2 = sum((J[l] ** 2 for l in idx), R(0))
h2 = lam * eps2 * (L ** 2 - QQ(1, 2) * J2)
ok = True
for _ in range(10):
    n, m = random.choice(Z3)
    k = kvec(n, m)
    kJ = sum((k[l] * J[l] for l in idx), R(0))
    if kJ == 0: continue
    p = randpolyJ()
    P = p * kJ * mono(n, m)
    chi = p * mono(n, m) * QQ_I(0, -1) / (lam * eps2)
    ok &= br(h2, chi) == -P
print("{h2,chi} = -P#:", ok)
h0 = sum((l * l * J[l] for l in idx), R(0))
ok = True
for _ in range(20):
    n, m = random.choice(Z3); Om = Omega(n, m)
    if Om == 0: continue
    Y = QQ_I(rat(), rat()) * mono(n, m)
    chi = Y * i_ / QQ(Om)
    ok &= br(h0, chi) == -Y
print("{h0,chi_q} = -(Y-Z):", ok)

# resonant part of T4
res = R(0)
for (n, m) in Z2:
    if Omega(n, m) == 0: res += mono(n, m)
print("resonant part of T4 = 2L^2-|J|^2:", res == 2 * L ** 2 - J2)
