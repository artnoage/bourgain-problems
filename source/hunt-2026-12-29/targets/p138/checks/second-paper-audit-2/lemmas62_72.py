"""Tests of Lemma 6.2 (a), (b), of the stronger form in Part 11.1 of AUDIT.md, and of the coefficientwise claim in the proof of Lemma 7.2.
Brackets are computed exactly (rational numbers); the suprema over Y_i^delta are taken over sample points on the boundary sum y_n/R_n = 1-delta
(the functions are nondecreasing in y).  The sampled supremum is a lower bound for the true one, so on the right-hand sides, where an upper bound
would be needed, the grid is taken much finer."""
import io, random, contextlib
from fractions import Fraction as Fr
from math import comb, exp, factorial, e as E1
with contextlib.redirect_stdout(io.StringIO()):
    import majorants as M
random.seed(11)

def pts(R, zeta, inner, delta, fine):
    """points y with sum y_n/R_n = 1-delta and y_n >= zeta_n for inner n"""
    nm = len(R); base = [zeta[j] if inner[j] else 0.0 for j in range(nm)]; rest = 1 - delta - sum(b / r for b, r in zip(base, R))
    assert rest > 0
    if nm == 1: return [[base[0] + rest * R[0]]]
    if nm == 2: return [[base[0] + rest * R[0] * s / fine, base[1] + rest * R[1] * (1 - s / fine)] for s in range(fine + 1)]
    out = []
    f = max(6, int(fine ** 0.5) * 2)
    for a in range(f + 1):
        for b in range(f + 1 - a):
            c = f - a - b; out.append([base[j] + rest * R[j] * w / f for j, w in enumerate((a, b, c))])
    return out

def D_i(p, R):
    """sum R_n d/dy_n of a polynomial in y (float coefficients)"""
    q = {}
    for S, c in p.items():
        for j, e in enumerate(S):
            if e: T = S[:j] + (e - 1,) + S[j + 1:]; q[T] = q.get(T, 0.0) + float(c) * e * R[j]
    return q
def ev(p, y):
    s = 0.0
    for S, c in p.items():
        v = float(c)
        for j, e in enumerate(S):
            if e: v *= y[j] ** e
        s += v
    return s
def norm(F, P, R, delta, tilde=False, fine=60):
    best = 0.0; Y = pts(R, [float(z) for z in F.zeta], F.inner, delta, fine)
    for nu in range(len(F.modes)):
        q = D_i(F.maj(P, nu, tilde), R)
        best = max(best, max(ev(q, y) for y in Y))
    return best

worst_a = worst_b = worst_c = 0.0; done = 0
while done < 150:
    F = M.rnd_frame(); nm = len(F.modes)
    zeta = [float(z) for z in F.zeta]
    # units: sum zeta_n/R_n <= 1/100, with random sizes
    R = [(zeta[j] * 100 * nm * random.choice([1, 2, 5]) if F.inner[j] else random.choice([0.5, 1.0, 7.0])) for j in range(nm)]
    G = M.rnd_series(nm, random.choice([1, 2])); S = M.rnd_series(nm, random.choice([1, 2]), 2, 1)
    if not G or not S: continue
    if all(sum(map(abs, k)) == 0 and sum(m) == 0 for k, m in G) or all(sum(map(abs, k)) == 0 and sum(m) == 0 for k, m in S): continue
    d1 = random.choice([0.0, 0.1]); delta = random.choice([0.1, 0.25, 0.4])
    C = max(1 / (float(F.t[j]) * R[j] ** 2) for j in range(nm))
    nF = norm(F, S, R, d1, True, 400); chi0 = C * nF; nG = norm(F, G, R, d1, False, 400)
    if chi0 == 0 or nG == 0: continue
    gu, su = F.to_poly(G), F.to_poly(S)
    ads = [G]; cur = gu
    for r in range(1, 5):
        cur = M.ubracket_over_i(cur, su, nm)
        if not cur or len(cur) > 1500: break
        ads.append(F.from_poly(cur))
    # (a)
    if len(ads) > 1: worst_a = max(worst_a, norm(F, ads[1], R, d1 + delta) / (2 * chi0 / delta * nG))
    # (b) and its stronger form; F is multiplied by a number c so that chi = c*chi0 is the largest allowed value
    for lim, bound in ((delta / (8 * E1), 'b'), (delta / 2, 'c')):
        c = lim / chi0; chi = lim; Y = pts(R, zeta, F.inner, d1 + delta, 60); best = 0.0
        for nu in range(nm):
            tot = {}
            for r, P in enumerate(ads):
                for K, v in F.maj(P, nu).items(): tot[K] = tot.get(K, 0.0) + float(v) * c ** r / factorial(r)
            q = D_i(tot, R); best = max(best, max(ev(q, y) for y in Y))
        if bound == 'b': worst_b = max(worst_b, best / ((1 + 8 * chi / delta) * nG))
        else: worst_c = max(worst_c, best / (exp(2 * chi / delta) * nG))
    done += 1
print('Lemma 6.2(a): worst quotient left/right', round(worst_a, 4), ' (must be <= 1),', done, 'cases')
print('Lemma 6.2(b), chi = delta/(8e), terms r <= 4: worst quotient', round(worst_b, 4))
print('Part 11.1 of the report, chi = delta/2, terms r <= 4, bound e^{2 chi/delta}: worst quotient', round(worst_c, 4))

# ---- Lemma 7.2: [d_{I_l} Z]^nu (X) <= (d_{X_l} Zhat^nu)(X^sharp + X) coefficientwise, nu != l ------------------------------------
def expand_shift(m, coeff, shift):
    """coefficients of coeff * prod (shift_n + X_n)^{m_n}"""
    terms = {(): coeff}
    for n, e in enumerate(m):
        new = {}
        for t, d in terms.items():
            for r in range(e + 1):
                x = d * comb(e, r) * (shift[n] ** (e - r) if e > r else 1)
                if x: new[t + (r,)] = new.get(t + (r,), 0) + x
        terms = new
    return terms
cnt = 0; fail_l = 0
for trial in range(4000):
    nm = random.choice([1, 2, 3]); modes = random.sample(range(-9, 10), nm); jap = [1 + abs(n) for n in modes]
    kind = [random.choice(['old', 'new', 'outer']) for _ in modes]                       # inner at i'; inner at i only; outer at i
    xi = [Fr(random.randint(0, 9), random.randint(1, 9)) if k == 'new' else Fr(0) for k in kind]     # X^circ
    Z = {tuple(random.randint(0, 3) for _ in modes): Fr(random.randint(-9, 9)) for _ in range(random.randint(1, 4))}
    for l in range(nm):
        dZ = {}
        for m, z in Z.items():
            if m[l] and z:
                for t, d in expand_shift(m[:l] + (m[l] - 1,) + m[l + 1:], z * m[l], xi).items(): dZ[t] = dZ.get(t, 0) + d
        for nu in [None] + list(range(nm)):
            wt = lambda t: jap[nu] if nu is not None and t[nu] == 1 else 1
            lhs = {t: abs(d) * wt(t) for t, d in dZ.items() if d}
            sharp = [x * (jap[n] if n == nu else 1) for n, x in enumerate(xi)]
            rhs = {}
            for m, z in Z.items():
                if m[l] and z:
                    for t, d in expand_shift(m[:l] + (m[l] - 1,) + m[l + 1:], abs(z) * m[l] * wt(m), sharp).items(): rhs[t] = rhs.get(t, 0) + d
            ok = all(d <= rhs.get(t, 0) for t, d in lhs.items())
            if nu == l: fail_l += (not ok)
            else:
                assert ok, (modes, kind, xi, Z, l, nu); cnt += 1
print('Lemma 7.2, coefficientwise claim: ok in', cnt, 'comparisons with nu != l; it fails', fail_l, 'times for nu = l (as the paper says)')
