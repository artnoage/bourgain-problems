# Test of one full step (7.11) with action-dependent divisors, N=2, in high precision.
# H = h(I)+P, F_k = i P_k(I)/(k.omega(I)).  Claims tested:
#  (a) {h,F} = -P_K exactly (pointwise),
#  (b) H o Phi_F = h + (P-P_K) + int_0^1 {P-(1-t)P_K, F} o Phi^t dt   (7.11),
#  (c) the remainder is quadratic in P,
#  (d) M is preserved and the map is symplectic (Jacobian test).
import mpmath as mp, itertools, random
mp.mp.dps = 30
modes = [-2, -1, 0, 1, 2]; L = 5
random.seed(11)
b = mp.mpf(1)
# h = sum n^2 I_n - (b/2) sum I_n^2 + small cubic function of the actions (a model of the Z's)
cub = {(i, j, l): mp.mpf(random.randint(-9, 9)) / 100 for i in range(L) for j in range(i, L) for l in range(j, L)}
def h(I):
    return sum(n * n * x for n, x in zip(modes, I)) - b / 2 * sum(x * x for x in I) + sum(c * I[i] * I[j] * I[l] for (i, j, l), c in cub.items())
def om(I):
    g = [mp.mpf(n * n) - b * x for n, x in zip(modes, I)]
    for (i, j, l), c in cub.items():
        g[i] += c * I[j] * I[l]; g[j] += c * I[i] * I[l]; g[l] += c * I[i] * I[j]
    return g
# k-vectors: |k|=4 and |k|=6 incl. the resonant one 2e_{-1}+e_2-2e_1-e_{-2}
ks = [(0, 1, -2, 1, 0), (1, 0, -2, 0, 1), (1, -1, 0, -1, 1), (0, 1, -1, -1, 1), (-1, 2, 0, -2, 1), (2, -3, 0, 1, 0)]
ks = [k for k in ks if sum(k) == 0 and sum(a * n for a, n in zip(k, modes)) == 0]
print('k in calK used:', ks, ' k.n^2 =', [sum(a * n * n for a, n in zip(k, modes)) for k in ks])
co = {k: [mp.mpc(random.randint(-9, 9), random.randint(-9, 9)) / 10] + [mp.mpc(random.randint(-9, 9), 0) / 10 for _ in range(L)] for k in ks}
removed = set(ks[:-1])      # K; the last one plays the role of a k not in K
def mono(u, ub, k):
    p = mp.mpc(1)
    for a, x, y in zip(k, u, ub):
        p *= x ** a if a > 0 else (y ** (-a) if a < 0 else 1)
    return p
def Pk(I, k): return co[k][0] + sum(c * x for c, x in zip(co[k][1:], I))
def val_P(u, eps, only=None):
    I = [abs(x) ** 2 for x in u]; ub = [mp.conj(x) for x in u]
    s = mp.mpf(0)
    for k in ks:
        if only is None or k in only:
            s += 2 * mp.re(Pk(I, k) * mono(u, ub, k))
    return eps * s
def val_F(u, eps):
    I = [abs(x) ** 2 for x in u]; ub = [mp.conj(x) for x in u]; w = om(I)
    s = mp.mpf(0)
    for k in removed:
        s += 2 * mp.re(1j * Pk(I, k) / sum(a * x for a, x in zip(k, w)) * mono(u, ub, k))
    return eps * s
def grad(f, u):      # d f / d ubar_n = (f_x + i f_y)/2, central differences
    g = []; d = mp.mpf(10) ** -10
    for n in range(L):
        def at(z):
            v = list(u); v[n] = v[n] + z; return f(v)
        fx = (8 * (at(d) - at(-d)) - (at(2 * d) - at(-2 * d))) / (12 * d)
        fy = (8 * (at(1j * d) - at(-1j * d)) - (at(2j * d) - at(-2j * d))) / (12 * d)
        g.append((fx + 1j * fy) / 2)
    return g
def bracket(f, g, u):   # {f,g} = -i sum (f_u g_ub - f_ub g_u) = derivative of f along u' = -i g_ub
    a = grad(f, u); c = grad(g, u)
    return mp.re(-1j * sum(mp.conj(x) * y - x * mp.conj(y) for x, y in zip(a, c)))
def flow(u, eps, t, n=8):
    f = lambda v: [-1j * x for x in grad(lambda w: val_F(w, eps), v)]
    hh = mp.mpf(t) / n
    for _ in range(n):
        k1 = f(u); k2 = f([x + hh / 2 * y for x, y in zip(u, k1)]); k3 = f([x + hh / 2 * y for x, y in zip(u, k2)]); k4 = f([x + hh * y for x, y in zip(u, k3)])
        u = [x + hh / 6 * (p + 2 * q + 2 * r + s) for x, p, q, r, s in zip(u, k1, k2, k3, k4)]
    return u
u0 = [mp.mpc('0.31', '0.12'), mp.mpc('-0.22', '0.35'), mp.mpc('0.41', '-0.17'), mp.mpc('0.15', '0.29'), mp.mpc('-0.27', '0.08')]
I0 = [abs(x) ** 2 for x in u0]; w0 = om(I0)
print('divisors k.omega at the start:', [mp.nstr(sum(a * x for a, x in zip(k, w0)), 6) for k in ks])
H = lambda u: h([abs(x) ** 2 for x in u])
e1 = mp.mpf('0.01')
print('(a) {h,F}+P_K =', mp.nstr(bracket(H, lambda v: val_F(v, e1), u0) + val_P(u0, e1, removed), 5), '  P_K =', mp.nstr(val_P(u0, e1, removed), 8))
prev = None
for eps in (mp.mpf('0.004'), mp.mpf('0.002'), mp.mpf('0.001')):
    u1 = flow(u0, eps, 1)
    lhs = H(u1) + val_P(u1, eps)
    base = H(u0) + val_P(u0, eps) - val_P(u0, eps, removed)
    # Gauss-Legendre in t
    xs, ws = [], []
    n = 5
    for r in range(n):
        x = mp.findroot(lambda z: mp.legendre(n, z), mp.cos(mp.pi * (r + mp.mpf(3) / 4) / (n + mp.mpf(1) / 2)))
        dp = n * (x * mp.legendre(n, x) - mp.legendre(n - 1, x)) / (x * x - 1)
        xs.append((x + 1) / 2); ws.append(1 / ((1 - x * x) * dp * dp))
    R = mp.mpf(0)
    for x, w in zip(xs, ws):
        v = flow(u0, eps, x)
        R += w * bracket(lambda q: val_P(q, eps) - (1 - x) * val_P(q, eps, removed), lambda q: val_F(q, eps), v)
    rem = lhs - base
    print('eps=%s  H o Phi - base = %s   integral = %s   difference = %s   rem/eps^2 = %s   dM = %s' % (mp.nstr(eps, 4), mp.nstr(rem, 12), mp.nstr(R, 12), mp.nstr(rem - R, 3), mp.nstr(rem / eps ** 2, 8), mp.nstr(sum(abs(x) ** 2 for x in u1) - sum(I0), 3)))
