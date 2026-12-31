"""(1) Two rows of the table in Section 10, recomputed with own_theorem1.py (Lagrange method) at the same actions.
(2) Small actions: off-diagonal entry of the Hessian against -6 (k I_n + n I_k)/(pi^3 (n^2-k^2)^2), the value that
    is forced by (9.3) (closed gap term) and the symmetry of the third derivatives of H* at I = 0."""
import io, re, contextlib
import own_theorem1 as o
import own_closed_gap as cg
from mpmath import mp, mpf, pi, sqrt
mp.dps = 50
def at_actions(idx, I, h, steps, nn):
    cg.nodes(nn)
    I = [mpf(x) for x in I]
    e = None
    for s in range(1, steps + 1):
        t = (mpf(s) / steps) ** 2
        A = [t * x for x in I]
        if e is None:
            e = [-mpf(1) / 50]
            for n, x in zip(idx, A):
                d = sqrt(2 * pi * n * x)
                e += [(pi * n) ** 2 - d, (pi * n) ** 2 + d]
        H, e = cg.solve(idx, A, e)
    gam = [e[2 + 2 * n] - e[1 + 2 * n] for n in range(len(idx))]
    old = o.solve_edges
    o.solve_edges = lambda i, g: list(e)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        o.test(idx, gam, h)
    o.solve_edges = old
    return buf.getvalue()
def lag(s):
    return mpf(re.search(r"Lagrange\)\s*=\s*(\S+)", s).group(1))
if __name__ == "__main__":
    print(at_actions([1, 3], ["8", "3"], ["0.3", "1"], 4, 130))
    print(at_actions([1, 2, 3], ["100", "80", "60"], ["1", "-1", "1"], 14, 260))
    I = [mpf("0.0004"), mpf("0.0007")]
    a = lag(at_actions([1, 2], I, ["1", "1"], 1, 1100))
    b = lag(at_actions([1, 2], I, ["1", "-1"], 1, 1100))
    n, k = 1, 2
    print("off-diagonal entry / predicted leading term:", mp.nstr((a - b) / 4 / (-6 * (k * I[0] + n * I[1]) / (pi ** 3 * (n * n - k * k) ** 2)), 12))
