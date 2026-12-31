"""High precision version (python-flint, 400 bits) of the test of Lemma 28.1 / Step 1 of Lemma 28.3.
For s with |D(s)|<2 define zeta(s) by D(s)=2cos(2 pi zeta); then E=f(k)+s/lam must be an eigenvalue of H_zeta:
the determinant of the q x q Schur complement of E-H_zeta on the diagonal must vanish.
Truncation parameter W (|n-m|<=W), J (range of N_j)."""
import sys
from flint import arb, acb, arb_mat, acb_mat, ctx
ctx.prec = 400
PI = arb.pi()
A = lambda x: arb(x)
ONE = arb(1)

def cos2pi(x): return (2 * x).cos_pi()
def sin2pi(x): return (2 * x).sin_pi()

def v(x):
    return A("0.62") * cos2pi(x) + A("0.23") * sin2pi(3 * x + A("0.07")) + A("0.1") * cos2pi(5 * x + A("0.2"))

fv = {0: A("0.3"), 1: A("-2.4"), -1: A("-3.0"), 2: A("3.2"), -2: A("-2.1"), 3: A("3.4")}
f = lambda j: fv.get(j, A("2.9"))
om = (arb(5).sqrt() - 1) / 2

def mid(m):
    return arb_mat(m.nrows(), m.ncols(), [x.mid() for x in m.entries()])
def cmid(m):
    return acb_mat(m.nrows(), m.ncols(), [x.mid() if hasattr(x, 'mid') else acb(x.real.mid(), x.imag.mid()) for x in m.entries()])

def setup(lam, eta):
    def F(j, x):
        if j == 0:
            return f(0) + v(x) - v(x + eta)
        return f(j) + v(x) - v(x - j * om + eta)
    s_lam = lambda s, x: s + lam ** 2 * (v(x + eta) - v(x))
    return F, s_lam

def M_matrix(F, lam, s, t, omp, J, W, pad):
    E = lam * f(0) + s / lam
    N0 = J + pad
    idx, pts = {}, []
    for n in range(-N0, N0 + 1):
        for d in list(range(-W, 0)) + list(range(1, W + 1)):
            idx[(n, n - d)] = len(pts); pts.append((n, n - d))
    L = len(pts)
    a = arb_mat(L, L)
    for (n, m), i in idx.items():
        a[i, i] = E - lam * F(n - m, t + n * omp)
        for (dn, dm, sg) in ((1, 0, 1), (-1, 0, 1), (0, 1, -1), (0, -1, -1)):
            q = (n + dn, m + dm)
            if q in idx:
                a[i, idx[q]] = a[i, idx[q]] - sg
    R = list(range(-J, J + 1))
    b = arb_mat(L, len(R))
    for c, n in enumerate(R):
        b[idx[(n, n + 1)], c] = ONE
        b[idx[(n + 1, n)], c] = -ONE
    x = a.solve(b)
    out = arb_mat(len(R), len(R))
    for r, n in enumerate(R):
        for c in range(len(R)):
            out[r, c] = lam * (x[idx[(n, n + 1)], c] - x[idx[(n + 1, n)], c])
    return out

def cocycle(F, s_lam, lam, s, xs, omp, J, W, pad=2, iters=25):
    q = len(xs)
    Nj = []
    for x in xs:
        M = M_matrix(F, lam, s, x, omp, J + 2, W, pad)
        Ninv = mid(M).inv()
        c = J + 2
        Nj.append([-(Ninv[c, c + j]).mid() for j in range(-J, J + 1)])
    sl = [s_lam(s, x + omp).mid() for x in xs]
    u = [Nj[i][J] for i in range(q)]
    w = [arb(0)] * q
    for it in range(iters):
        X = [arb_mat(2, 2, [1 + sl[i] * u[i], sl[i] * (1 + w[i]), u[i], 1 + w[i]]) for i in range(q)]
        X = [mid(x) for x in X]
        Xi = [mid(x.inv()) for x in X]
        un, wn = [], []
        for i in range(q):
            a0, b0 = Nj[i][J], arb(0)
            P = arb_mat(2, 2, [1, 0, 0, 1])
            for j in range(1, J + 1):
                P = mid(X[(i + j - 1) % q] * P)
                a0 += Nj[i][J + j] * P[0, 0]; b0 += Nj[i][J + j] * P[0, 1]
            P = arb_mat(2, 2, [1, 0, 0, 1])
            for j in range(1, J + 1):
                P = mid(Xi[(i - j) % q] * P)
                a0 += Nj[i][J - j] * P[0, 0]; b0 += Nj[i][J - j] * P[0, 1]
            un.append(a0.mid()); wn.append(b0.mid())
        d = max(abs(float((un[i] - u[i]))) + abs(float(wn[i] - w[i])) for i in range(q))
        u, w = un, wn
        if d < 1e-90: break
    X = [mid(arb_mat(2, 2, [1 + sl[i] * u[i], sl[i] * (1 + w[i]), u[i], 1 + w[i]])) for i in range(q)]
    P = arb_mat(2, 2, [1, 0, 0, 1])
    for i in range(q):
        P = mid(X[i] * P)
    return u, w, X, P

def schur_det(F, lam, s, t, omp, q, zeta, W):
    """det of lam*Schur complement of E-H_zeta w.r.t. the diagonal {n=m}, q x q"""
    E = lam * f(0) + s / lam
    ph = acb(cos2pi(zeta), sin2pi(zeta))
    ds = list(range(-W, 0)) + list(range(1, W + 1))
    ind = {(n, d): i for i, (n, d) in enumerate((n, d) for n in range(q) for d in ds)}
    L = len(ind)
    a = acb_mat(L, L); b = acb_mat(L, q)
    for (n, d), i in ind.items():
        a[i, i] = acb(E - lam * F(d, t + n * omp))
        for (dn, dd, sg) in ((1, 1, 1), (-1, -1, 1), (0, -1, -1), (0, 1, -1)):
            nn, d2, fz = n + dn, d + dd, acb(1)
            if nn >= q: nn -= q; fz = ph
            elif nn < 0: nn += q; fz = ph.conjugate()
            if d2 == 0:
                b[i, nn] = b[i, nn] + sg * fz
            elif abs(d2) <= W:
                a[i, ind[(nn, d2)]] = a[i, ind[(nn, d2)]] - sg * fz
    x = a.solve(b)
    S = acb_mat(q, q)
    for r in range(q):
        S[r, r] = S[r, r] + acb(lam * (E - lam * F(0, t + r * omp)))
    # subtract lam * b^* x
    for r in range(q):
        for c in range(q):
            tot = acb(0)
            for i in range(L):
                br = b[i, r]
                if not br.is_zero():
                    tot += br.conjugate() * x[i, c]
            S[r, c] = S[r, c] - lam * tot
    return S.det(), S

if __name__ == "__main__":
    lam = arb(150); eta = A("0.4") / lam ** 2
    F, s_lam = setup(lam, eta)
    t = A("0.2137")
    p, q = 3, 5
    omp = arb(p) / q
    xs = [t + i * omp for i in range(q)]
    for (W, J) in ((2, 1), (3, 2), (4, 3), (5, 4), (6, 5)):
        res = []
        for s in (A("0.9"), A("1.7"), A("3.1"), A("0.25"), A("-0.2")):
            u, w, X, P = cocycle(F, s_lam, lam, s, xs, omp, J, W)
            D = P[0, 0] + P[1, 1]
            det = P[0, 0] * P[1, 1] - P[0, 1] * P[1, 0]
            if abs(float(D)) < 2:
                zeta = ((D / 2).acos() / (2 * PI)).mid()
                dd, S = schur_det(F, lam, s, t, omp, q, zeta, W)
                # compare with det at another zeta for the scale
                dd2, _ = schur_det(F, lam, s, t, omp, q, zeta + A("0.1"), W)
                res.append("s=%s zeta=%.6f |det X^(q)-1|=%.1e  |det S_zeta|=%.1e (at zeta+0.1: %.1e)" % (
                    s.str(3, radius=False), float(zeta), abs(float(det - 1)), float(abs(dd).mid()), float(abs(dd2).mid())))
            else:
                res.append("s=%s D=%.4f outside O, |det X^(q)-1|=%.1e" % (s.str(3, radius=False), float(D), abs(float(det - 1))))
        print("W=%d J=%d" % (W, J)); [print("   ", r) for r in res]
        sys.stdout.flush()
