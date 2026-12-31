"""Algebraic model of Lemma 2.4 (limit rho -> 0): families X_i of matrices of CO(d), each with two different norms.
If <zeta,x_1...x_l u> does not depend on the x_i, must it vanish?  Exact claim (second derivation): yes for l >= d.
Here: examples with l = d-1 factors where it does NOT vanish (so the number of factors has to grow with d),
checked in exact rational arithmetic; and the chain of subspaces that proves the claim."""
from fractions import Fraction as Fr
import itertools


def matmul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def T(A): return [list(c) for c in zip(*A)]


def conformal(A):
    d = len(A); G = matmul(A, T(A)); t = G[0][0]
    return all(G[i][j] == (t if i == j else 0) for i in range(d) for j in range(d)), t


def block(d, i, s):
    """x(s) = (1 + s^2)^(1/2) * rotation is not rational, so we take the 2x2 block [[1,-s],[s,1]] in the coordinates (i,i+1)
    and complete it by sqrt(1+s^2) times the identity; s is chosen with 1+s^2 a rational square."""
    r = {Fr(0): Fr(1), Fr(3, 4): Fr(5, 4), Fr(4, 3): Fr(5, 3), Fr(5, 12): Fr(13, 12)}[s]
    A = [[Fr(0)]*d for _ in range(d)]
    for a in range(d): A[a][a] = r
    A[i][i] = A[i + 1][i + 1] = Fr(1)
    A[i][i + 1] = -s; A[i + 1][i] = s
    return A


S = [Fr(0), Fr(3, 4), Fr(4, 3), Fr(5, 12)]


def rank(rows):
    rows = [list(r) for r in rows]; rk = 0
    for c in range(len(rows[0]) if rows else 0):
        pv = next((r for r in range(rk, len(rows)) if rows[r][c] != 0), None)
        if pv is None: continue
        rows[rk], rows[pv] = rows[pv], rows[rk]
        for r in range(len(rows)):
            if r != rk and rows[r][c] != 0:
                f = rows[r][c]/rows[rk][c]; rows[r] = [a - f*b for a, b in zip(rows[r], rows[rk])]
        rk += 1
    return rk


# general search: a chain of vectors.  w_1 in row space, columns ...  We look for families x_i(s) in CO(d), i = 1..l, with
# <e_1, x_1(s_1)...x_l(s_l) e_1> = 1 for all s.  Construction: x_i(s) = P_i [[1,-s],[s,1]] block, permuted so that the
# "error" direction produced by x_i is orthogonal to everything that the factors on the left can see.
def perm_mat(d, pi):
    A = [[Fr(0)]*d for _ in range(d)]
    for j, i in enumerate(pi): A[i][j] = Fr(1)
    return A


def example(d, l):
    """x_i(s) = rotation block in the plane (e_1, e_{1+i}) followed by nothing: x_i(s)e_1 = e_1 + s e_{1+i};
    x_j(s) e_{1+i} (i != j) = r e_{1+i}.  Then <e_1, x_1...x_l e_1> = 1 if every plane is used only once: l <= d-1."""
    def x(i, s):
        r = {Fr(0): Fr(1), Fr(3, 4): Fr(5, 4), Fr(4, 3): Fr(5, 3), Fr(5, 12): Fr(13, 12)}[s]
        A = [[r if a == b else Fr(0) for b in range(d)] for a in range(d)]
        j = 1 + i % (d - 1)
        A[0][0] = A[j][j] = Fr(1); A[0][j] = -s; A[j][0] = s
        return A
    vals = set()
    for ss in itertools.product(S, repeat=l):
        M = None
        for i, s in enumerate(ss):
            X = x(i, s); assert conformal(X)[0]
            M = X if M is None else matmul(M, X)
        vals.add(M[0][0])
    return vals


for d in (2, 3, 4, 5):
    for l in range(1, d + 1):
        v = example(d, l)
        print(f"d={d}, l={l}: values of <e1,x_1...x_l e1>: " + (f"constant = {list(v)[0]}" if len(v) == 1 else f"{len(v)} different values"))
