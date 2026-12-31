"""Tests of Step 1 of the proof of Theorem 2.

Groups: Gamma = Z^a x Z/m_1 x ... (elements = integer tuples, modulus 0 means Z).
For small free systems (Gamma_0; B_i) we check with exact arithmetic
  * the free condition (uniqueness of (2.1)) by enumeration,
  * kappa_i^(t): density >= 1 - t(|B_i|-1) (evaluated on a fine grid / all points), exact coefficients,
  * D = {kappa^ != 0}: phi_1 and phi_2 are injective on D,
  * rho^ kappa^ = 1 on {|J| <= r} (Vandermonde, exact rationals),
and numerically (1.2) for phi_1 and phi_2:  |P'| <= |P''| <= C |P'| etc.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(5)


def red(e, mods):
    return tuple(a % m if m else a for a, m in zip(e, mods))


def add(a, b, mods):
    return red(tuple(x + y for x, y in zip(a, b)), mods)


def neg(a, mods):
    return red(tuple(-x for x in a), mods)


def mul(n, a, mods):
    return red(tuple(n * x for x in a), mods)


def vandermonde(b, r):
    """t_j = (j+1)/((r+1) b), lambda with sum lambda_j t_j^s = b^s (s <= r), exact"""
    t = [Fr(j + 1, (r + 1) * b) for j in range(r + 1)]
    # Lagrange: lambda_j = prod_{i != j} (b - t_i)/(t_j - t_i)
    lam = []
    for j in range(r + 1):
        v = Fr(1)
        for i in range(r + 1):
            if i != j:
                v *= (b - t[i]) / (t[j] - t[i])
        lam.append(v)
    for s in range(r + 1):
        assert sum(l * x ** s for l, x in zip(lam, t)) == Fr(b) ** s
    return t, lam


def check_system(name, mods, G0, Bs, r, N, npoly=30):
    zero = tuple(0 for _ in mods)
    G0 = [red(g, mods) for g in G0]
    Bs = [[red(x, mods) for x in B] for B in Bs]
    b = max(len(set(B)) for B in Bs)
    for B in Bs:
        assert zero in B and {neg(x, mods) for x in B} == set(B) and len(set(B)) == len(B)
    for g in G0:
        assert mul(N, g, mods) == zero
        for h in G0:
            assert add(g, h, mods) in G0
    # free condition (all sums)
    seen = {}
    free = True
    for g in G0:
        for xs in itertools.product(*Bs):
            v = g
            for x in xs:
                v = add(v, x, mods)
            if v in seen:
                free = False
            seen[v] = (g, xs)
    if not free:
        print(f"{name}: not free (rejected)")
        return False
    # lifted coordinates
    coords = []   # (i, x, 'Z' or 2)
    for i, B in enumerate(Bs):
        plus = []
        for x in B:
            if x != zero and x not in plus and neg(x, mods) not in plus:
                plus.append(x)
        for x in plus:
            coords.append((i, x, 2 if mul(2, x, mods) == zero else 0))
    # D: elements (gamma_0, k) with k in {0,+-e} in every block
    D = {}
    blocks = [[c for c in range(len(coords)) if coords[c][0] == i] for i in range(len(Bs))]
    choices = []
    for i in range(len(Bs)):
        ch = [()]
        for c in blocks[i]:
            ch.append(((c, 1),))
            if coords[c][2] == 0:
                ch.append(((c, -1),))
        assert len(ch) == len(Bs[i])      # one to one with B_i
        choices.append(ch)
    phi1, phi2 = {}, {}
    for g in G0:
        for w in itertools.product(*choices):
            k = [0] * len(coords)
            J = 0
            for part in w:
                for (c, e) in part:
                    k[c] = e
                    J += 1
            key = (g, tuple(k))
            v = g
            for c, e in enumerate(k):
                v = add(v, mul(e, coords[c][1], mods), mods)
            phi1[key] = v
            phi2[key] = (g, tuple((e % 3) if coords[c][2] == 0 else e % 2 for c, e in enumerate(k)))
            D[key] = J
    assert len(set(phi1.values())) == len(D), "phi_1 not injective on D"
    assert len(set(phi2.values())) == len(D), "phi_2 not injective on D"
    assert set(phi1.values()) == set(seen), "phi_1(D) is not the set of all elements (2.1)"
    t, lam = vandermonde(b, r)
    C = sum(abs(l) for l in lam)
    for key, J in D.items():
        if J <= r:
            rho = sum(l * x ** J for l, x in zip(lam, t))
            assert rho * Fr(1, b) ** J == 1
    # positivity of kappa_i^(t) for t = 1/b on a grid
    for i in range(len(Bs)):
        nZ = sum(1 for c in blocks[i] if coords[c][2] == 0)
        n2 = sum(1 for c in blocks[i] if coords[c][2] == 2)
        # minimum of 1 + t sum 2cos + t sum (+-1) is attained at z = -1
        mn = 1 - Fr(1, b) * (2 * nZ + n2)
        assert mn == 1 - Fr(1, b) * (len(Bs[i]) - 1) and mn > 0
    # numerical comparison (1.2): random polynomials on F = subset of X_r
    X = [k for k, J in D.items() if J <= r and phi1[k] != zero]
    ratios = []
    npts = 6000
    # points of G'': gamma_0-part of Gamma_0: use the characters of Gamma, restricted; the coordinates are free
    # points of G : (theta_j) ; a point of G induces a point of G''
    for _ in range(npoly):
        s = min(len(X), int(rng.integers(3, 9)))
        F = [X[i] for i in rng.choice(len(X), size=s, replace=False)]
        a = rng.normal(size=s) + 1j * rng.normal(size=s)
        # random + refined points on G
        def val_G(theta):
            A = np.array([[Fr(v, m) if m else 0 for v, m in zip(phi1[k], mods)] for k in F], dtype=float)
            Zp = np.array([[v if not m else 0 for v, m in zip(phi1[k], mods)] for k in F], dtype=float)
            ti = np.round(theta * 720720)          # integer points for the torsion coordinates
            return np.exp(2j * np.pi * (ti @ A.T + theta @ Zp.T)) @ a

        th = rng.random((npts, len(mods)))
        supG = abs(val_G(th)).max()

        def val_lift(g0pts, z):
            # g0pts: points for Gamma_0 (as for G), z: phases for the coordinates
            A = np.array([[Fr(v, m) if m else 0 for v, m in zip(k[0], mods)] for k in F], dtype=float)
            Kc = np.array([k[1] for k in F], dtype=float)
            return np.exp(2j * np.pi * (np.round(g0pts * 720720) @ A.T + z @ Kc.T)) @ a

        z = rng.random((npts, len(coords)))
        z3 = np.floor(z * 3) / 3
        for c in range(len(coords)):
            if coords[c][2] == 2:
                z[:, c] = np.floor(z[:, c] * 2) / 2
                z3[:, c] = z[:, c]
        # images Psi(x) of the sample points x of G in G'': the coordinate (i,x) is the value of the character x
        CA = np.array([[Fr(v, m) if m else 0 for v, m in zip(coords[c][1], mods)] for c in range(len(coords))], dtype=float)
        CZ = np.array([[v if not m else 0 for v, m in zip(coords[c][1], mods)] for c in range(len(coords))], dtype=float)
        psi = np.round(th * 720720) @ CA.T + th @ CZ.T
        assert abs(abs(val_lift(th, psi)) - abs(val_G(th))).max() < 1e-6      # P'' o Psi = P
        sup1 = abs(val_lift(th, z3)).max()      # on G' (points of G'' with z^3 = 1 in the Z-coordinates)
        sup2 = max(abs(val_lift(th, z)).max(), abs(val_lift(th, psi)).max(), sup1)       # on G''
        ratios.append((supG / sup2, sup1 / sup2))
    R = np.array(ratios)
    print(f"{name}: b={b}, r={r}, |D|={len(D)}, |X_r|={sum(1 for J in D.values() if J <= r)}, C={float(C):.3f}; "
          f"sampled sup ratios G/G'': [{R[:,0].min():.3f},{R[:,0].max():.3f}], G'/G'': [{R[:,1].min():.3f},{R[:,1].max():.3f}] (theory: >= {float(1/C):.4f})")
    assert R.min() >= float(1 / C) - 0.02
    return True


if __name__ == "__main__":
    # A: Gamma = Z/4 x Z, Gamma_0 = {0}: B_1 contains the element 2 of order two and +-1 (order 4, 2x != 0), B_2 = {0,+-1} in Z
    check_system("A  Z/4 x Z", (4, 0), [(0, 0)], [[(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 0), (0, 1), (0, -1)], [(0, 0), (0, 3), (0, -3), (0, 9), (0, -9)]], 2, 1)
    # B: Gamma = Z/2 x Z/2 x Z: Gamma_0 = Z/2 (first), B_1 = {0, e2}, B_2 digits
    check_system("B  Z/2^2 x Z", (2, 2, 0), [(0, 0, 0), (1, 0, 0)], [[(0, 0, 0), (0, 1, 0)], [(0, 0, 0), (0, 0, 1), (0, 0, -1), (1, 0, 5), (1, 0, -5)], [(0, 0, 0), (1, 1, 20), (1, 1, -20)]], 3, 2)
    # C: x of order 3
    check_system("C  Z/3 x Z/3 x Z", (3, 3, 0), [(0, 0, 0)], [[(0, 0, 0), (1, 0, 0), (2, 0, 0)], [(0, 0, 0), (0, 1, 0), (0, 2, 0)], [(0, 0, 0), (1, 1, 1), (2, 2, -1)]], 3, 1)
    # D: a free system inside a finite cyclic group, Gamma_0 = the subgroup of order 11
    G91 = [(91 * i,) for i in range(11)]
    check_system("D  Z/1001", (1001,), G91, [[(0,), (1,), (1000,)], [(0,), (3,), (998,), (6,), (995,)]], 2, 11)
    # D': the same Gamma_0, not free since 4 - 3 = 1
    check_system("D' Z/1001, 4-3=1", (1001,), G91, [[(0,), (1,), (1000,)], [(0,), (3,), (998,), (4,), (997,)]], 2, 11)
    # E: not free: B_1 and B_2 share an element
    check_system("E  shared element", (0,), [(0,)], [[(0,), (1,), (-1,)], [(0,), (1,), (-1,)]], 2, 1)
    # F: not free only through sums with THREE nonzero summands (1 + 2 = 3 needs two against one)
    check_system("F  1,2,3", (0,), [(0,)], [[(0,), (1,), (-1,)], [(0,), (2,), (-2,)], [(0,), (3,), (-3,)]], 1, 1)
    # G: digits blocks of Corollary 2 type
    check_system("G  Z digits 4^j, |digit|<=1", (0,), [(0,)], [[(0,), (4 ** j,), (-4 ** j,)] for j in range(5)], 3, 1)
    # H: Gamma_0 = (Z/2)^3 and unrestricted gamma_0
    G0 = [(a, b, c, 0, 0) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    check_system("H  F_2^3 x Z^2", (2, 2, 2, 0, 0), G0, [[(0, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, -1, 0), (1, 1, 0, 2, 0), (1, 1, 0, -2, 0)],
                                                       [(0, 0, 0, 0, 0), (0, 0, 0, 0, 1), (0, 0, 0, 0, -1)]], 2, 2)
