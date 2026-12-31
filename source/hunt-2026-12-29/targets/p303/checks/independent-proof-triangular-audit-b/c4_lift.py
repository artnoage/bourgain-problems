# Lift of the parameter path to actual coins (Lemma 1(b) as it is used in Section 6), done EXPLICITLY, and the limit coin.
# Given (c0,c1,c2,delta) with S>0 and the sign of s, up to conjugation by a diagonal unitary the coin is
#   |C01|=sqrt(q2+s), |C12|=sqrt(q0+s), phases free;  C10=(c0c1-delta c2^*)/C01, C21=(c1c2-delta c0^*)/C12,
#   C02=[delta (C10 C21)^* - c1^* C01 C12]/(1-|c1|^2),  C20=[delta (C01 C12)^* - c1^* C10 C21]/(1-|c1|^2).
import sys
sys.argv = [sys.argv[0], '0', '0', sys.argv[1] if len(sys.argv) > 1 else '77']
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0])
from mpmath import mpc, conj, expj

def coin(c, d, sgn, ph01, ph12):
    r = [abs(x) for x in c]
    b = arg(d*conj(c[0]*c[1]*c[2]))
    s = sgn*sqrt(S(r, b))/2
    q = [(1+r[0]**2-r[1]**2-r[2]**2)/2, (1+r[1]**2-r[2]**2-r[0]**2)/2, (1+r[2]**2-r[0]**2-r[1]**2)/2]
    if sgn > 0:
        C01 = sqrt(q[2]+s)*ph01; C12 = sqrt(q[0]+s)*ph12
        C10 = (c[0]*c[1]-d*conj(c[2]))/C01; C21 = (c[1]*c[2]-d*conj(c[0]))/C12
    else:
        C10 = sqrt(q[2]-s)*ph01; C21 = sqrt(q[0]-s)*ph12
        C01 = (c[0]*c[1]-d*conj(c[2]))/C10; C12 = (c[1]*c[2]-d*conj(c[0]))/C21
    n = 1-abs(c[1])**2
    C02 = (d*conj(C10*C21)-conj(c[1])*C01*C12)/n
    C20 = (d*conj(C01*C12)-conj(c[1])*C10*C21)/n
    return [[c[0], C01, C02], [C10, c[1], C12], [C20, C21, c[2]]]

def uerr(C):
    e = mpf(0)
    for i in range(3):
        for j in range(3):
            x = sum(C[i][k]*conj(C[j][k]) for k in range(3)) - (1 if i == j else 0)
            e = max(e, abs(x))
    return e
Cst = [[-mpf(1)/3, -2*mpf(1)/3, -2*mpf(1)/3], [-2*mpf(1)/3, 2*mpf(1)/3, -mpf(1)/3], [-2*mpf(1)/3, -mpf(1)/3, 2*mpf(1)/3]]
from collections import Counter
cnt = Counter(); maxu = mpf(0); maxd = mpf(0); maxlim = mpf(0); minS = mpf(10); maxstart = mpf(0)
n = 0
while n < 60:
    C = haar(); r, b, s, c, d = params(C)
    # order the channels, make beta >= 0 (this is the reduction in the text)
    pm = sorted(range(3), key=lambda j: r[j])
    C = [[C[pm[i]][pm[j]] for j in range(3)] for i in range(3)]
    r, b, s, c, d = params(C)
    if b < 0:
        C = [[conj(x) for x in row] for row in C]; r, b, s, c, d = params(C)
    t = typ(r, b); sgn = 1 if s > 0 else -1
    # start coin reproduced by the explicit formula?
    ph01 = (C[0][1] if sgn > 0 else C[1][0]); ph01 /= abs(ph01)
    ph12 = (C[1][2] if sgn > 0 else C[2][1]); ph12 /= abs(ph12)
    C0 = coin(c, d, sgn, ph01, ph12)
    maxstart = max(maxstart, max(abs(C0[i][j]-C[i][j]) for i in range(3) for j in range(3)))
    lo, hi = lohi(r, t); nu = (b-lo)/(hi-lo)
    ok = True
    pr = path_r(r, t, n=25, end=mpf(10)**-10)
    for rr in pr:
        lo, hi = lohi(rr, t); bb = (1-nu)*lo+nu*hi
        ct = [rr[j]*c[j]/abs(c[j]) for j in range(3)]; dt = d*expj(bb-b)
        CC = coin(ct, dt, sgn, ph01, ph12)
        maxu = max(maxu, uerr(CC)); maxd = max(maxd, abs(det3(CC)-dt))
        rr2, b2, s2, c2, d2 = params(CC)
        if s2*sgn <= 0: ok = False
        minS = min(minS, abs(s2))
    # limit: normalise first row and first column to those of C_*
    CC = coin(ct, dt, sgn, ph01, ph12)
    # E^* C F^*: choose f_j with C[0][j] f_j/|..| = -|C0j| , then e_i
    f = [-abs(CC[0][j])/CC[0][j] for j in range(3)]
    e = [mpf(1)] + [-abs(CC[i][0])/(CC[i][0]*f[0]) for i in (1, 2)]
    N = [[e[i]*CC[i][j]*f[j] for j in range(3)] for i in range(3)]
    maxlim = max(maxlim, max(abs(N[i][j]-Cst[i][j]) for i in range(3) for j in range(3)))
    cnt[(t, sgn)] += 1; n += 1
    assert ok
print('coins per (type, sign of s):', dict(cnt))
print('explicit formula reproduces the start coin, max error', mp.nstr(maxstart, 3))
print('max unitarity error along all paths', mp.nstr(maxu, 3), '  max |det - delta(t)|', mp.nstr(maxd, 3), ' min |s| on the paths', mp.nstr(minS, 3))
print('distance of the normalised end coins from C_*: max', mp.nstr(maxlim, 3))
