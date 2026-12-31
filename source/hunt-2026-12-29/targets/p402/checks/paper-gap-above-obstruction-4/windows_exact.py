"""Integer arithmetic of Sections 5, 8, 11, 14: the three windows, the splittings, the compatibility of ranges <= 2L,
the second case of Claim 1 on both sides, Claim 2 at both ends of the window; and the floor identities of Section 1."""
from math import floor
from fractions import Fraction as F
checks = 0
def ok(c, *info):
    global checks; checks += 1
    if not c: raise SystemExit(("FAILED", info))
def splitting(u, v, k, Kp):
    I = []; j = u+12*Kp
    for h in range(k): I.append((j-6*Kp, j)); j += 12*Kp
    ok(I[-1][1]+6*Kp <= v, "splitting", u, v, k, Kp)
    return I
def compatible(u, v, k, Kp, L2):
    sets = [(-10**12, u)]+splitting(u, v, k, Kp)+[(v, 10**12)]
    for (a, b), (c, d) in zip(sets, sets[1:]): ok(c-b >= 6*Kp and 6*Kp > L2, "gap")     # a range of length <= L2 meets at most one set
for d in (5, 6, 7, 8, 9, 10, 13):
    p = -(-(d-1)//3); D = (d+1)*(d+2)//2; m = 2*D
    ok(2 <= p <= d <= 3*p+1 and p-1 == (d-2)//3)
    for k in (1, 2, 5):
        for e1 in (2, 3):                                                               # sigma_1 = (2m)^-e1, sigma_2 = (2m)^-e2
            if F(10*m, (2*m)**e1) > F(1, 100): continue
            for e2 in (e1+1, e1+3):
                K = (2*m)**e2; N0 = 10**4*k*K; s1, s2 = K//(2*m)**e1, K//(2*m)**e2; L = 10*m*s1; l1, l2 = m*s1, m*s2
                ok(100*L <= K and 6*K+1 <= N0 and N0 >= 100*k*K and s1 % (2*l2) == 0)
                for Kp in (K, 3*K): ok((12*k+6)*Kp <= N0-Kp)
                u0, v0 = N0, 2*N0-K; compatible(u0, v0, k, K, 2*L)
                lo, hi = u0-L, v0+L-2*s1                                                # possible j0 (multiples of s1, j0' >= j0+s1, j0'+s1 <= v0+L)
                for j0 in {lo, lo+s1, u0, (lo+hi)//2//s1*s1, hi-s1, hi}:
                    u1, v1 = j0+4*L, j0+4*L+N0-3*K; u2, v2 = j0-L, j0-L+N0-K
                    for (u, v, Kp) in ((u1, v1, 3*K), (u2, v2, K)):
                        ok(u % s1 == 0 and v % s1 == 0 and 2*u >= N0 and v <= 4*N0 and N0-(v-u) == Kp); compatible(u, v, k, Kp, 2*L)
                    for g in (s1, L):                                                    # j0' = j0+g
                        ok(u2 <= j0 and j0+g+s1 < j0+3*L)
                    for j1 in (u1-L, v1+L-2*s1):                                         # second pair, j1'+s1 <= v1+L
                        ok(j0+L+s1 <= j1 and v1+L <= v2 and u2 <= j1 and 4*j1 >= N0 and v1+L <= 5*N0)
                # second case of Claim 1: t in the last block, j' = v+a s1, a <= d+1
                for v_u in (N0-K, N0-3*K):
                    nb = (v_u-1)//l1-1 if v_u % l1 else v_u//l1-2                        # last block starts at u+nb*l1, ends before v
                    i0 = nb*l1; ok(0 < i0 and i0+l1 < v_u and i0+2*l1 >= v_u)
                    for t in (i0, i0+l1-s1):
                        ok(v_u-2*l1 <= t <= v_u-2*s1)
                        for a in (0, d+1): ok(t+s1 <= v_u+a*s1 <= t+L and v_u+a*s1+s1 <= v_u+L and v_u-t-s1+a*s1 <= L)
                    for t in (l1, 2*l1-s1):                                              # mirror image: t in the first block, j = u-(a+1)s1
                        for a in (0, d+1): ok(-(a+1)*s1+s1 <= t <= -(a+1)*s1+L and -(a+1)*s1 > -L)
                ok(4*(N0//2-(d+3)*s1) > N0)
                # Claim 2: [j, j+s1] contains a block of F_2, also for j = u or j+s1 = v
                for v_u in (N0-K, N0-3*K):
                    for j in (0, s1, v_u-s1):
                        blocks = [i for i in range(max(j, 0)//l2, (j+s1)//l2) if 0 < i*l2 and i*l2+l2 < v_u and i*l2 >= j and (i+1)*l2 <= j+s1]
                        ok(blocks, "block", j)
for d in range(5, 3000):
    p = -(-(d-1)//3); ok(p >= 2 and p-1 == (d-2)//3 and d <= 3*p+1 and d > 3*(p-1)+1 and 3*((d-2)//3+1) <= d+1 < 3*((d-2)//3+2))
eq = [d for d in range(5, 3000) if (d-2)//3 == (d-3)//2]
ok(eq == [5, 6, 8]); ok((7-2)//3 == 1 and (7-3)//2 == 2 and (13-2)//3 == 3 and (13-3)//2 == 5)
print(checks, "checks hold; floor((d-2)/3) = floor((d-3)/2) for d >= 5 only for d =", eq)
