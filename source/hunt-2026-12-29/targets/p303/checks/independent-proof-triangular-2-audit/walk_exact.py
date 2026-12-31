"""Direct simulation of the walk from the definition, exact integers.  Coin C_flat = Cint/3.
State at time n: psi_n = 3^-n * integer vector field.  Convention: S|x>|j> = |x+v_j>|j>, U = S(1 x C)."""
from fractions import Fraction as Fr
import sys
v = {0: (-1, -1), 1: (1, 0), 2: (0, 1)}
Cint = [[-2, 1, 2], [1, -2, 2], [2, 2, 1]]
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60

def step(psi):
    new = {}
    for (x, y), a in psi.items():
        for j in range(3):
            c = Cint[j][0]*a[0]+Cint[j][1]*a[1]+Cint[j][2]*a[2]
            if c:
                k = (x+v[j][0], y+v[j][1])
                if k not in new: new[k] = [0, 0, 0]
                new[k][j] += c
    return new

def run(absorb):
    res = [None]*(NMAX+1)
    cols = []
    for col in range(3):
        st = [0, 0, 0]; st[col] = 1
        psi = {(0, 0): st}
        out = []
        for n in range(1, NMAX+1):
            psi = step(psi)
            o = psi.get((0, 0), [0, 0, 0])
            out.append([Fr(t, 3**n) for t in o])
            if absorb and (0, 0) in psi: del psi[(0, 0)]
        cols.append(out)
    for n in range(1, NMAX+1):
        res[n] = [[cols[c][n-1][r] for c in range(3)] for r in range(3)]
    return res

Un = run(False)     # P U^n P
an = run(True)      # first return amplitudes a_n
print("simulation done", flush=True)

# --- matrices from (6.2)-(6.3) ---
L = NMAX//3
F, g = [Fr(1)], [Fr(0)]
at = lambda a, i: a[i] if i >= 0 else 0
for l in range(1, L+1):
    F.append((-((l-1)**2-2*(l-1)-Fr(8, 9))*at(F, l-1)+((l-2)**2+2*(l-2)-Fr(8, 9))*at(F, l-2)+(l-3)**2*at(F, l-3))/l**2)
    g.append((Fr(4, 3)*at(F, l-1)-l*F[l]+(l-2)*at(F, l-2)-2*(l-1)*at(g, l-1)-(l-2)*at(g, l-2))/l)
# M_l in the standard basis:  M_l = beta_l (vv^T + nn^T) + gamma_l/sqrt2 (nu n^T - n nu^T)
# vv^T+nn^T = 1 - nu nu^T;   nu n^T/sqrt2: nu=(1,1,-1)/sqrt3, n=(1,1,2)/sqrt6 -> nu n^T/sqrt2 = (1,1,-1)^T(1,1,2)/(sqrt36)=.../6
nu = [1, 1, -1]; nn = [1, 1, 2]
def Ml(l):
    b = F[l]/2; c = g[l]
    return [[b*((1 if i == j else 0)-Fr(nu[i]*nu[j], 3))+c*(Fr(nu[i]*nn[j], 6)-Fr(nn[i]*nu[j], 6)) for j in range(3)] for i in range(3)]
good = True
for n in range(1, NMAX+1):
    T = Ml(n//3) if n % 3 == 0 else [[Fr(0)]*3 for _ in range(3)]
    if T != Un[n]: good = False; print("mismatch in P U^n P at n =", n, T, Un[n])
print("P U^n P (n<=%d) == coefficient of (6.2)/(6.3):" % NMAX, good)

# a(z) = 1 - M^{-1}  -> recursion a_n = U_n - sum_{j<n} U_{n-j} a_j
I = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
mm = lambda A, B: [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
a2 = [None]*(NMAX+1); good = True
for n in range(3, NMAX+1, 3):
    A = Ml(n//3)
    for j in range(3, n, 3):
        X = mm(Ml((n-j)//3), a2[j])
        A = [[A[r][c]-X[r][c] for c in range(3)] for r in range(3)]
    a2[n] = A
for n in range(1, NMAX+1):
    T = a2[n] if n % 3 == 0 else [[Fr(0)]*3 for _ in range(3)]
    if T != an[n]: good = False; print("mismatch in a_n at", n)
print("first return amplitudes a_n (n<=%d) from simulation == from (6.2):" % NMAX, good)

import numpy as np
R = np.zeros((3, 3))
for n in range(1, NMAX+1):
    A = np.array([[float(t) for t in row] for row in an[n]])
    R += A.T@A
print("partial sum of a_n^* a_n, n<=%d: eigenvalues" % NMAX, np.linalg.eigvalsh(R))
print("a_3 =", an[3]); print("a_6 =", an[6])
