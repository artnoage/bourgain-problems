"""Numerical evidence only (extended precision): sums of Corollaries 1 and 2 for a Schottky group with 4 discs.
No twist, equal radii in each pair: then gamma_e'<1 outside of D_bar(e), so the enumeration by prepending letters is complete."""
import numpy as np

ld = np.longdouble
C = np.array([-6, -2, 2, 7], dtype=ld)
R = np.array([1.75, 1.5, 1.75, 1.5], dtype=ld)   # pairs (0,2), (1,3)
bar = np.array([2, 3, 0, 1])
rng = np.random.default_rng(1)


def ge(e, z):      # gamma_e(z)=c_e - r_e r_bar/(z-c_bar)
    return C[e]-R[e]*R[bar[e]]/(z-C[bar[e]])


def dge(e, z):
    return R[e]*R[bar[e]]/(z-C[bar[e]])**2


def words_derivative(b, y0, Dmin):
    """log gamma_a'(y0), z=gamma_a(y0), first letter, for all words a->b with derivative >= Dmin"""
    res = []
    z = []
    d = []
    f = []
    for e in range(4):
        if e != bar[b]:
            z.append(ge(e, ld(y0))); d.append(np.log(dge(e, ld(y0)))); f.append(e)
    z, d, f = np.array(z, dtype=ld), np.array(d, dtype=ld), np.array(f)
    lim = np.log(ld(Dmin))
    while len(z):
        k = d >= lim
        z, d, f = z[k], d[k], f[k]
        if not len(z):
            break
        res.append((d, z, f))
        Z, D, FF = [], [], []
        for e in range(4):
            m = f != bar[e]
            Z.append(ge(e, z[m])); D.append(d[m]+np.log(dge(e, z[m]))); FF.append(np.full(m.sum(), e))
        z, d, f = np.concatenate(Z), np.concatenate(D), np.concatenate(FF)
    return [np.concatenate([r[i] for r in res]) for i in range(3)]


def words_orbit(o, Hmin):
    """(Re, Im) of gamma_a(o) for all words with Im >= Hmin"""
    res = []
    x = []; y = []; f = []

    def step(e, x, y):
        k = R[e]*R[bar[e]]
        u = x-C[bar[e]]
        n = u*u+y*y
        return C[e]-k*u/n, k*y/n
    for e in range(4):
        a, b = step(e, ld(o[0]), ld(o[1]))
        x.append(a); y.append(b); f.append(e)
    x, y, f = np.array(x, dtype=ld), np.array(y, dtype=ld), np.array(f)
    while len(x):
        k = y >= Hmin
        x, y, f = x[k], y[k], f[k]
        if not len(x):
            break
        res.append((x, y))
        X, Y, FF = [], [], []
        for e in range(4):
            m = f != bar[e]
            a, b = step(e, x[m], y[m])
            X.append(a); Y.append(b); FF.append(np.full(m.sum(), e))
        x, y, f = np.concatenate(X), np.concatenate(Y), np.concatenate(FF)
    return [np.concatenate([r[i] for r in res]) for i in range(2)]


def bump(u, a, b):
    t = (2*u-a-b)/(b-a)
    out = np.zeros(len(u))
    k = np.abs(t) < 1
    out[k] = np.exp(1-1/(1-np.asarray(t[k], dtype=float)**2))
    return out


y0 = 2.3
b = 2
D, Z, FL = words_derivative(b, y0, 1e-9)
print("words with derivative >= 1e-9:", len(D))
# exponent delta from the counting function
xs = np.array([1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
Ns = np.array([(D >= -np.log(x)).sum() for x in xs])
sl = np.polyfit(np.log(xs[2:]), np.log(Ns[2:]), 1)[0]
print("counting function N(X):", dict(zip(xs, Ns)), " slope(delta) ~ %.4f" % sl)
o = (0.1, 3.0)
OX, OY = words_orbit(o, 1e-9)
ch = ((OX-o[0])**2+OY**2+o[1]**2)/(2*OY*o[1])
LC = np.log(ch)
print("words with height >= 1e-9:", len(LC))

A, B = np.log(1.0), np.log(20.0)
print("\nmaximum over 400 random T in [T0,2T0] of |sum|/(number of terms), smooth / sharp cut-off; sqrt(log(400)/N) for comparison")
for name, U0, sg in (("Cor 1", D, 1), ("Cor 2", LC, -1)):
    for X in (1e4, 1e6, 1e8):
        U = np.log(ld(X))+sg*U0      # log(X gamma') or log(X/cosh d)
        k = (U >= A) & (U <= B)
        u = U[k]
        w = bump(np.asarray(u, dtype=float), A, B)
        for kap in (1.0, 2/3, 0.55, 0.5, 0.4, 1/3):
            T0 = X**(1/kap)
            if T0*1e-18*25 > 1e-2:
                continue
            Ts = T0*(1+rng.random(400))
            best1 = best2 = 0
            for T in Ts:
                ph = np.asarray(np.fmod(ld(T)*u, 2*ld(np.pi)), dtype=float)
                e = np.exp(1j*ph)
                best1 = max(best1, abs((w*e).sum())/w.sum())
                best2 = max(best2, abs(e.sum())/len(u))
            print("%s X=%.0e kappa=%.3f N=%7d  smooth %.4f  sharp %.4f   (random: %.4f)" % (name, X, kap, len(u), best1, best2, np.sqrt(np.log(400)/len(u))))
np.savez_compressed("words.npz", D=np.asarray(D, dtype=float), Z=np.asarray(Z, dtype=float), FL=FL)
