# Direct computation from the DEFINITION: U = S(1 x C), a_n = P U (QU)^(n-1) P, coin C_*; exact integers (amplitudes times 3^n).
# Position after n steps is n0 v0 + n1 v1 + n2 v2 with n0+n1+n2 = n; it is 0 iff n0=n1=n2.  Auditor B.
import numpy as np, time
from fractions import Fraction as Fr
C3 = [[-1,-2,-2],[-2,2,-1],[-2,-1,2]]          # 3 C_*
MMAX = 60; NMAX = 3*MMAX
t0 = time.time()
def run(first_return):
    # psi[n1,n2][channel, initial state]
    psi = np.zeros((1,1,3,3), dtype=object)
    for j in range(3): psi[0,0,j,j] = 1
    rec = {}
    for n in range(1, NMAX+1):
        ph = [sum(C3[j][k]*psi[:,:,k,:] for k in range(3)) for j in range(3)]     # 3 C psi
        new = np.zeros((n+1,n+1,3,3), dtype=object)
        new[:n,:n,0,:] = ph[0]            # channel 0: step v0, n0 -> n0+1, (n1,n2) unchanged
        new[1:n+1,:n,1,:] = ph[1]         # channel 1: n1 -> n1+1
        new[:n,1:n+1,2,:] = ph[2]         # channel 2
        if n % 3 == 0:
            m = n//3
            rec[m] = new[m,m].copy()
            if first_return: new[m,m] = 0
        psi = new
        # returns at n not divisible by 3 are impossible (n0=n1=n2)
    return rec
a = run(True)                               # a_{3m} * 3^(3m)
u = run(False)                              # M_m * 3^(3m):  P U^(3m) P
print("direct evolution done, %.1f s" % (time.time()-t0))
print("27 a_3 =", a[1].tolist())
# (8.13)/(8.14)
P = [Fr(1)]
for n in range(1, MMAX+1): P.append((Fr(1,3)*P[n-1] + ((n-1)*P[n-2] if n >= 2 else 0))/n)
Pm = lambda n: P[n] if n >= 0 else Fr(0)
y = [Fr(1)]+[(-1)**n*(P[n]-P[n-1]) for n in range(1, MMAX+1)]
Y = [Fr(1)]+[P[n]+P[n-1] for n in range(1, MMAX+1)]
y2 = [Fr(1), Fr(2,3)]; Y2 = [Fr(1), Fr(4,3)]
for n in range(2, MMAX+1):
    y2.append((Fr(2,3)*y2[n-1]+(n-2)*y2[n-2])/n); Y2.append((Fr(4,3)*Y2[n-1]+(n-2)*Y2[n-2])/n)
assert y == y2 and Y == Y2, "recurrences"
assert all(v > 0 for v in y) and all(v > 0 for v in Y)
f = [Fr(0)]+[Fr(1,2)*(-1)**n*y[n]*Y[n] for n in range(1, MMAX+1)]
T = [Fr(0)]+[y[n]**2 for n in range(1, MMAX+1)]
def Mn(n):
    if n == 0: return [[Fr(int(i==j)) for j in range(3)] for i in range(3)]
    F, t = f[n], T[n]
    return [[2*F/3, F/3+t/2, F/3+t/2],[F/3-t/2, 2*F/3, -F/3],[F/3-t/2, -F/3, 2*F/3]]
bad = 0
for m in range(1, MMAX+1):
    D = [[Fr(int(u[m][i,j]), 3**(3*m)) for j in range(3)] for i in range(3)]
    if D != Mn(m): bad += 1
print("M_n from the walk = (8.3)+(8.14) for n=1..%d:" % MMAX, "ALL EQUAL" if bad == 0 else "%d DIFFERENT" % bad)
# first return amplitudes from the renewal equation A = 1 - M^{-1}: a_n = M_n - sum_{k=1}^{n-1} M_{n-k} a_k  (MA = M-1)
mul = lambda X, Z: [[sum(X[i][k]*Z[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
Ms = [Mn(n) for n in range(MMAX+1)]; As = [None]
for n in range(1, MMAX+1):
    R = [row[:] for row in Ms[n]]
    for k in range(1, n):
        Q = mul(Ms[n-k], As[k]); R = [[R[i][j]-Q[i][j] for j in range(3)] for i in range(3)]
    As.append(R)
bad = sum(1 for m in range(1, MMAX+1) if [[Fr(int(a[m][i,j]), 3**(3*m)) for j in range(3)] for i in range(3)] != As[m])
print("first return amplitudes a_{3n}, n=1..%d, from the walk = those from M:" % MMAX, "ALL EQUAL" if bad == 0 else "%d DIFFERENT" % bad)
# partial sums of R(C_*) (exact, lower bound)
R = np.zeros((3,3)); 
Rf = [[Fr(0)]*3 for _ in range(3)]
for m in range(1, MMAX+1):
    for i in range(3):
        for j in range(3): Rf[i][j] += sum(As[m][k][i]*As[m][k][j] for k in range(3))
R = np.array([[float(x) for x in row] for row in Rf])
print("partial sum of R(C_*), n<=60 returns (180 steps):\n", R, "\n eigenvalues", np.linalg.eigvalsh(R))
import pickle; pickle.dump((As, f, T, y, Y), open('exact60.pkl', 'wb'))
print("total %.1f s" % (time.time()-t0))
