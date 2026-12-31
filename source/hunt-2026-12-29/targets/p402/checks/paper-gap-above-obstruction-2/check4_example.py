"""The example after Theorem 2, exactly (sympy), and the exponent of its non-concentration."""
import sympy as sp


def Xmat(d, j, s, w):
    """1 <= j <= d-1: (1,-s;s,1) in the plane e_1,e_{1+j}, w times the identity on the complement, w^2 = 1+s^2"""
    M = w * sp.eye(d)
    M[0, 0] = 1
    M[j, j] = 1
    M[0, j] = -s
    M[j, 0] = s
    return M


for d in range(2, 8):
    ss = sp.symbols(f"s1:{d+1}", nonnegative=True)
    ws = sp.symbols(f"w1:{d+1}", positive=True)
    P = sp.eye(d)
    for j in range(1, d):
        P = P * Xmat(d, j, ss[j - 1], ws[j - 1])
    c = sp.expand(P[0, 0])
    # one more factor: again in the plane e_1, e_2
    Q = P * Xmat(d, 1, ss[d - 1], ws[d - 1])
    c2 = sp.expand(Q[0, 0])
    # conformality of each factor
    X = Xmat(d, 1, ss[0], ws[0])
    conf = sp.simplify((X.T * X).subs(ws[0], sp.sqrt(1 + ss[0] ** 2)) - (1 + ss[0] ** 2) * sp.eye(d))
    print(d, "k=d-1: <e1,X..e1> =", c, "| k=d:", c2, "| conformal:", conf == sp.zeros(d))

# P(| |X|-1 | <= rho) for s uniform on [0,1]: s <= sqrt((1+rho)^2-1)
rho = sp.symbols("rho", positive=True)
print("P(||X||-1<=rho) =", sp.series(sp.sqrt((1 + rho) ** 2 - 1), rho, 0, 2))
