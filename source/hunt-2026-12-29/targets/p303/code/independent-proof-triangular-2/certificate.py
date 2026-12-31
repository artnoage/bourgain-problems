from fractions import Fraction as Q
from math import isqrt
def up(x):                                   # rational upper bound of sqrt(x), x >= 0 rational
    k = 10**12; return Q(isqrt(x.numerator*k*k//x.denominator) + 1, k)
L, N = 400, 3
F, g = [Q(1)], [Q(0)]                        # Taylor coefficients of F and Gamma, formula (6.3)
at = lambda a, i: a[i] if i >= 0 else 0
for l in range(1, L+1):
    F.append((-((l-1)**2 - 2*(l-1) - Q(8,9))*at(F,l-1) + ((l-2)**2 + 2*(l-2) - Q(8,9))*at(F,l-2)
              + (l-3)**2*at(F,l-3))/l**2)
    g.append((Q(4,3)*at(F,l-1) - l*F[l] + (l-2)*at(F,l-2) - 2*(l-1)*at(g,l-1) - (l-2)*at(g,l-2))/l)
b = [Q(0)] + [x/2 for x in F[1:]]            # m = 1 + sum b_l w^l
zero = [Q(0)]*(L+1)
def mul(p, q): return [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(N+1)]
def inv(p):
    r = [1/p[0]]
    for k in range(1, N+1): r.append(-sum(p[i]*r[k-i] for i in range(1, k+1))/p[0])
    return r
m = [Q(1)] + b[1:N+1]
D = [x + y/2 for x, y in zip(m, mul(g, g))]  # Delta = m + Gamma^2/2
x, i, p, q = inv(m), inv(D), mul(g, inv(D)), mul(m, inv(D))    # 1/m, 1/Delta, Gamma/Delta, m/Delta
print("1/m", *x, " 1/Delta", *i, " Gamma/Delta", *p, " m/Delta", *q)
S3, C3 = Q(55133,100000), Q(95493,100000)    # sqrt(3)/pi < S3, 3/pi < C3
def bound(p, q, g, c):
    # u = p*n/sqrt2 + q*nu; returns (lower, upper) for sum_{l>=1} |u_l|^2; matrix (6.2) with g for Gamma, |g_l| <= c/l
    P, S = p[:3], q[:3]                      # psi = u truncated at degree 2
    sq = lambda a, d: a*a/2 + d*d            # |a n/sqrt2 + d nu|^2
    A = [sum(b[l-j]*P[j] - g[l-j]*S[j] for j in range(3) if l > j) for l in range(L+1)]
    B = [sum(g[l-j]*P[j] for j in range(3) if l > j)/2 for l in range(L+1)]     # V_l = A_l n/sqrt2 + B_l nu
    low = sum(sq(p[l], q[l]) for l in range(1, N+1))
    lin = sq(P[0], S[0]) + sum(A[l]*p[l]/2 + B[l]*q[l] for l in range(1, N+1))
    quad = sum(sq(P[j], S[j]) for j in range(3)) + 2*sum(A_*P[j]/2 + B_*S[j] for j in range(3) for k in range(j)
           for A_, B_ in [(b[j-k]*P[k] - g[j-k]*S[k], g[j-k]*P[k]/2)])
    defect = sq(P[0], S[0]) - low - 2*lin + quad
    tail = sum((S3*abs(P[j]) + c*up(sq(P[j], S[j])))*up(Q(1,2))*up(Q(1, L-j)) for j in range(3))
    eps = up(sum(sq(A[l], B[l]) for l in range(N+1, L+1)) + tail**2)
    T = (eps + up(eps**2 + defect))**2
    print("lower %.5f  defect %.5f  eps %.5f  upper %.5f" % (low, defect, eps, low + T))
    return low, low + T
low_n = sum(i[l]**2 + p[l]**2/2 for l in range(1, N+1))
a = bound(x, [Q(0)]*4, zero, 0)              # xi = v/sqrt2 (scalar block m)
d = bound(p, q, g, C3)                       # xi = nu
print("R_nn >= %.5f" % low_n)
print(d[1] < Q(1,5), Q(11,50) < 2*a[0], 2*a[1] < Q(3,10), Q(33,100) < low_n)
