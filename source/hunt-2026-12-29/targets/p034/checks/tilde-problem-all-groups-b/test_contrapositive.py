"""Contrapositive of Proposition 8 with kappa = unit mass at 0, in the dual W = F_2^m of the finite group G = F_2^m.

For E subset W\\{0} and p = sum_{E} +- gamma the linear program
      maximise  int p dnu   subject to  nu probability measure on G, |nu^(chi)| <= delta for chi in S
is solved (HiGHS).  Case 'T': S = E.  Case 'S': S = W\\{0}.
Printed: ratio = LP value / ||p||_inf.   If ratio > c_* = 0.0319 then (5.1) is violated.
For a Sidon set with constant C the ratio is at most C*delta.
"""
import math, sys
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(5)
C_STAR = math.exp(-2) / (3 * math.sqrt(2))


def walsh(m):
    H = np.array([[1.0]])
    for _ in range(m):
        H = np.block([[H, H], [H, -H]])
    return H  # H[chi, x]


def lp(H, E, S, delta, p):
    N = H.shape[1]
    A = H[S]
    res = linprog(-p, A_ub=np.vstack([A, -A]), b_ub=np.full(2 * len(S), delta),
                  A_eq=np.ones((1, N)), b_eq=[1.0], bounds=(0, None), method="highs")
    return -res.fun


if __name__ == "__main__":
    print(f"c_* = {C_STAR:.6f}")
    for m in (6, 8, 9):
        H = walsh(m)
        N = 2 ** m
        for ratio_nm in (1, 2, 4, 8, 16, 25):
            n = ratio_nm * m
            if n > N - 1:
                continue
            if ratio_nm == 1:
                E = np.array([1 << i for i in range(m)])
            else:
                E = rng.choice(np.arange(1, N), n, replace=False)
            for delta in (0.01, 0.003):
                rT, rS = [], []
                for _ in range(2):
                    p = rng.choice([-1.0, 1.0], n) @ H[E]
                    nor = np.abs(p).max()
                    rT.append(lp(H, E, E, delta, p) / nor)
                    if m <= 8:
                        rS.append(lp(H, E, np.arange(1, N), delta, p) / nor)
                print(f"m={m} |E|={n:4d}={ratio_nm}m delta={delta}: ratio(T)/delta={max(rT)/delta:.3f} ratio(T)={max(rT):.4f}"
                      + (f"  ratio(S)/delta={max(rS)/delta:.3f}" if rS else ""))
                sys.stdout.flush()
