"""End-to-end numerical test (audit e): R_*(C(t)) = (1/2pi) int_{R/pi Z} N^*N ds for an ACTUAL coin family C(t) near a pair wall,
computed from the definition (no use of Parts 6, 8), against the prediction
   V^* R_* V = rho_0 + rho_1 t + t P_1(log t) + O(t^2),   P_1 from the difference equation with the data A', G_W, d_j of the wall coin.
M(s) for real s (+i0): inner integral by residues, outer one by tanh-sinh between the branch points; only 9 scalar integrals per s."""
import sys, itertools, math
import numpy as np
from flint import acb, arb, acb_mat, acb_poly, ctx
from multiprocessing import Pool

ctx.prec = 400
PI = arb.pi()
I1 = acb(0, 1)


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def midm(M):
    return acb_mat([[mid(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())])


def adjm(M):
    return M.transpose().conjugate()


def ts(n, umax):
    """tanh-sinh on (0,1): list of (x, 1-x, w)"""
    out = []
    h = arb(1) / n
    N = int(umax * n)
    for m in range(-N, N + 1):
        u = PI / 2 * (h * m).sinh()
        x = 1 / (1 + (-2 * u).exp())
        y = 1 / (1 + (2 * u).exp())
        w = h * PI / 2 * (h * m).cosh() / (u.cosh() ** 2) / 2
        out.append((x.mid(), y.mid(), w.mid()))
    return out


def det3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


class W:
    def __init__(self, C):
        self.C = [[mid(C[i, j]) for j in range(4)] for i in range(4)]
        self.sub = []   # (|S|, a, b, sign*minor, sign*Adj_S)
        one, zero = acb(1), acb(0)
        for S in itertools.product((0, 1), repeat=4):
            k = sum(S)
            a, b = S[0] - S[1], S[2] - S[3]
            rows = [self.C[m] if S[m] else [one if j == m else zero for j in range(4)] for m in range(4)]
            sg = (-1) ** k
            A = acb_mat(4, 4)
            for j in range(4):          # cofactor of (j,i): row j removed ; only if row j is "not used", i.e. j not in S
                if S[j]:
                    continue
                r = [m for m in range(4) if m != j]
                for i in range(4):
                    c = [m for m in range(4) if m != i]
                    A[i, j] = det3([[rows[x][y] for y in c] for x in r]) * ((-1) ** (i + j) * sg)
            # determinant: expand along row 0
            D = acb(0)
            for i in range(4):
                c = [m for m in range(4) if m != i]
                D += rows[0][i] * det3([[rows[x][y] for y in c] for x in (1, 2, 3)]) * (-1) ** i
            self.sub.append((k, a, b, mid(D * sg), midm(A)))

    def F(self, l1, l2, s):
        """f=det(1-e^{is}DC) at kappa=(l1,l2): f, d/dk1, d/dk2 and Jacobian w.r.t. (k1,k2,s) (all with factor i for each derivative)"""
        v = [acb(0)] * 3
        Jm = [[acb(0)] * 3 for _ in range(3)]
        for k, a, b, D, _ in self.sub:
            e = (I1 * (l1 * a + l2 * b + s * k)).exp() * D
            for i, f in enumerate((1, a, b)):
                v[i] += e * f
                for j, g in enumerate((a, b, k)):
                    Jm[i][j] += e * f * g * I1
        return v, Jm

    def newton(self, l1, l2, s, it=9):
        x = [acb(l1), acb(l2), acb(s)]
        for _ in range(it):
            v, Jm = self.F(*x)
            dx = acb_mat(Jm).solve(acb_mat([[e] for e in v]))
            x = [mid(x[i] - dx[i, 0]) for i in range(3)]
        v, _ = self.F(*x)
        return x, max(abs(complex(e)) for e in v)

    def M(self, s, eta, nodes):
        s = acb(s, eta)
        z = (I1 * s).exp()
        zp = [z ** k for k in range(5)]
        al, be, ga = [[acb(0)] * 3 for _ in range(3)]
        A = {}
        for k, a, b, D, Ad in self.sub:
            e = zp[k] * D
            (ga, be, al)[a + 1][b + 1] += e
            if (a, b) in A:
                A[(a, b)] += Ad * zp[k]
            else:
                A[(a, b)] = Ad * zp[k]
        # disc*y^2 : polynomial of degree 4
        pa, pb, pg = acb_poly(al), acb_poly(be), acb_poly(ga)
        P = pb * pb - 4 * pa * pg
        P = acb_poly([mid(P[i]) for i in range(5)])
        roots = P.roots(tol=arb(10) ** (-90), maxprec=6000)
        args = sorted([(mid(r)).arg() for r in roots], key=lambda q: float(q.mid()))
        args = [q.mid() for q in args]
        pts = [args[0]]
        for q in args[1:]:
            if float((q - pts[-1]).mid()) > 1e-75:
                pts.append(q)
        pts.append(pts[0] + 2 * PI)
        # split panels longer than 1.7
        panels = []
        for a, b in zip(pts[:-1], pts[1:]):
            L = float((b - a).mid())
            n = max(1, int(math.ceil(L / 2.2)))
            for i in range(n):
                panels.append((a + (b - a) * i / n, a + (b - a) * (i + 1) / n))
        T = {}
        S = [[acb(0)] * 3 for _ in range(3)]
        for a, b in panels:
            h = b - a
            ea = acb(0, a).exp()
            eb = acb(0, b).exp()
            for x, y, w in nodes:
                Y = ea * acb(0, h * x).exp() if x < 0.5 else eb * acb(0, -h * y).exp()
                Yi = Y.conjugate()
                A_, B_, G_ = al[0] * Yi + al[1] + al[2] * Y, be[0] * Yi + be[1] + be[2] * Y, ga[0] * Yi + ga[1] + ga[2] * Y
                r = (B_ * B_ - 4 * A_ * G_).sqrt()
                q1, q2 = -B_ - r, -B_ + r
                if abs(q1) > abs(q2):
                    q = q1          # r = alpha (w1-w2) = + sqrt
                    R = r
                else:
                    q = q2
                    R = -r
                if q.contains(0) or R.contains(0):
                    raise ValueError("degenerate node")
                f = w * h / R
                fq = f / q * 2
                vals = (fq * A_, f, fq * G_)
                for i in range(3):
                    g = vals[i]
                    Si = S[i]
                    Si[0] += g * Yi
                    Si[1] += g
                    Si[2] += g * Y
            S = [[mid(e) for e in row] for row in S]
        M = acb_mat(4, 4)
        for (a, b), Ad in A.items():
            M += Ad * S[a + 1][b + 1]
        return midm(M * (1 / acb(2 * PI)))


def criticals(w, extra, ngrid=24):
    """all critical energies mod pi (real ones), polished in high precision; extra = list of start points (k1,k2,s)"""
    C = np.array([[complex(e) for e in r] for r in w.C])
    found = []

    def add(k1, k2, s):
        try:
            x, err = w.newton(k1, k2, s)
        except Exception:
            return
        if err > 1e-90 or max(abs(float(e.imag.mid())) for e in x) > 1e-60:
            return
        s = x[2].real.mid()
        n = int(math.floor(float(s) / math.pi + 1e-9))
        k = [float(e.real.mid()) % (2 * math.pi) for e in x[:2]]
        s = (s - PI * n).mid()
        if n % 2:
            k = [(q + math.pi) % (2 * math.pi) for q in k]
        for s2, k2_ in found:
            if abs(float((s - s2).mid())) < 1e-30 and all(min(abs(a - b), 2 * math.pi - abs(a - b)) < 1e-6 for a, b in zip(k, k2_)):
                return
        found.append((s, k))
    for e in extra:
        add(*e)
    Z1, Z2 = np.array([1, -1, 0, 0.]), np.array([0, 0, 1, -1.])
    g = np.arange(ngrid) * 2 * np.pi / ngrid + 0.0123
    for a in g:
        for b in g:
            k = np.array([a, b])
            D = np.exp(1j * (k[0] * Z1 + k[1] * Z2))
            lam, U = np.linalg.eig(D[:, None] * C)
            U = np.linalg.qr(U)[0] if False else U
            for j in range(4):
                u = U[:, j] / np.linalg.norm(U[:, j])
                gr = np.array([-(abs(u) ** 2 * Z1).sum(), -(abs(u) ** 2 * Z2).sum()])
                if np.linalg.norm(gr) < 0.45:
                    # e^{-iE} = lam -> s=E
                    add(k[0], k[1], -np.angle(lam[j]))
    found.sort(key=lambda q: float(q[0]))
    return found


_w = None
_nodes = None
_eta = None


def _init(Crows, nq, prec):
    global _w, _nodes, _eta
    ctx.prec = prec
    C = acb_mat([[acb(arb(a), arb(b)) for a, b in r] for r in Crows])
    _w = W(C)
    _nodes = ts(nq, 4.35)
    _eta = arb(10) ** (-70)


def _job(arg):
    s, w = arb(arg[0]), arb(arg[1])
    M = _w.M(s, _eta, _nodes)
    N = M.inv()
    F = adjm(N) * N * acb(w)
    return [[(F[i, j].real.mid().str(80, radius=False), F[i, j].imag.mid().str(80, radius=False)) for j in range(4)] for i in range(4)]


def Rstar(C, extra, nq=12, ns=12, pool=8, umax=3.9, verbose=True):
    w = W(C)
    cr = criticals(w, extra)
    es = []
    for s, k in cr:
        if not es or float((s - es[-1]).mid()) > 1e-40:
            es.append(s)
    if verbose:
        print("   critical points mod iota: %d, energies: %s" % (len(cr), ["%.6g" % float(e) for e in es]))
        sys.stdout.flush()
    pts = es + [(es[0] + PI).mid()]
    jobs = []
    for a, b in zip(pts[:-1], pts[1:]):
        h = b - a
        for x, y, wt in ts(ns, umax):
            s = (a + h * x if x < 0.5 else b - h * y).mid()
            jobs.append((s.str(110, radius=False), (wt * h).mid().str(60, radius=False)))
    Crows = [[(C[i, j].real.mid().str(115, radius=False), C[i, j].imag.mid().str(115, radius=False)) for j in range(4)] for i in range(4)]
    R = acb_mat(4, 4)
    with Pool(pool, _init, (Crows, nq, ctx.prec)) as p:
        for F in p.imap_unordered(_job, jobs, chunksize=8):
            R += acb_mat([[acb(arb(F[i][j][0]), arb(F[i][j][1])) for j in range(4)] for i in range(4)])
    if verbose:
        print("   evaluations of M:", len(jobs))
    return midm(R * (1 / acb(2 * PI))), cr


if __name__ == "__main__":
    # tests on the Grover coin (published eigenvalues of R in arXiv:1302.7286v1, p. 32) and against the double precision series
    G4 = acb_mat([[acb(arb(-1 if i == j else 1) / 2) for j in range(4)] for i in range(4)])
    print("n/a: Grover has degenerate bands; the test uses a random unitary")
    rng = np.random.default_rng(5)
    X = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    # exact unitary: Cayley transform of a rational Hermitian matrix
    H = [[None] * 4 for _ in range(4)]
    from fractions import Fraction
    for i in range(4):
        for j in range(i, 4):
            a, b = Fraction(round(X[i, j].real * 8), 8), Fraction(round(X[i, j].imag * 8), 8)
            if i == j:
                b = Fraction(0)
            f = lambda q: arb(q.numerator) / q.denominator
            H[i][j] = acb(f(a), f(b))
            H[j][i] = acb(f(a), -f(b))
    Hm = acb_mat(H)
    E4 = acb_mat([[acb(1 if i == j else 0) for j in range(4)] for i in range(4)])
    C = midm((Hm - E4 * I1) * (Hm + E4 * I1).inv())
    import time
    t0 = time.time()
    R1, cr = Rstar(C, [], nq=8, ns=8)
    print("   time", time.time() - t0)
    R2, _ = Rstar(C, [], nq=12, ns=12)
    print("   difference of two resolutions: %.2e" % max(abs(complex((R1 - R2)[i, j])) for i in range(4) for j in range(4)))
    # series: R = sum a_n^* a_n by simulating the walk on a torus is replaced by the renewal equation with M coefficients
    Cn = np.array([[complex(C[i, j]) for j in range(4)] for i in range(4)])
    L = 256
    k = np.arange(L) * 2 * np.pi / L
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    D = np.stack([np.exp(1j * K1), np.exp(-1j * K1), np.exp(1j * K2), np.exp(-1j * K2)], -1)
    U = D[..., :, None] * Cn
    n = 120
    P = np.broadcast_to(np.eye(4), U.shape).astype(complex)
    mu = [np.eye(4, dtype=complex)]
    for _ in range(n):
        P = U @ P
        mu.append(P.mean((0, 1)))
    a = [None]
    for m in range(1, n + 1):
        s = mu[m].copy()
        for j in range(1, m):
            s -= mu[m - j] @ a[j]
        a.append(s)
    part = np.zeros((4, 4), complex)
    for m in range(1, n + 1):
        part += a[m].conj().T @ a[m]
    Rn = np.array([[complex(R2[i, j]) for j in range(4)] for i in range(4)]) * 2 - np.eye(4)
    print("   R - partial sum up to n=%d: eigenvalues of the difference" % n, np.linalg.eigvalsh(Rn - part))
    print("   eigenvalues of R", np.linalg.eigvalsh(Rn))
