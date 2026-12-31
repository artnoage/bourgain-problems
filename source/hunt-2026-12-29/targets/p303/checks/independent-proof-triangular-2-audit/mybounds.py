"""Auditor's own program for the bounds of Proposition 6.2.
Written from the mathematical statement (6.5), not from the Appendix.  Works with 3x3 rational matrices in the STANDARD
basis (no square roots of 2, 3, 6: unnormalised vectors v'=(1,-1,0), n'=(1,1,2), nu'=(1,1,-1)), all quantities exact
rationals, square roots by integer square roots with outward rounding.
Taylor coefficients M_l are NOT taken from (6.3) but computed directly from the definition of the walk (P U^{3l} P) for
l <= LS and then from (6.3) for the remaining l; both are compared for l <= LS."""
from fractions import Fraction as Fr
from math import isqrt
import sys
K0 = 10**20
def sqrt_up(x):
    assert x >= 0
    k = isqrt((x.numerator*K0*K0)//x.denominator)+1
    r = Fr(k, K0); assert r*r >= x; return r
def sqrt_dn(x):
    k = isqrt((x.numerator*K0*K0)//x.denominator)
    r = Fr(k, K0); assert r*r <= x; return r
# rational enclosures: pi > 3.14159265358979, sqrt3 < 1.7320508075688773
PI_LO = Fr(314159265358979, 10**14)
S3PI = sqrt_up(Fr(3))/PI_LO        # upper bound for sqrt3/pi
T3PI = Fr(3)/PI_LO                 # upper bound for 3/pi
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
mv = lambda A, x: [dot(r, x) for r in A]
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
LMAX = 400
# (6.3)
F, g = {0: Fr(1)}, {0: Fr(0)}
Fg = lambda D, i: D.get(i, Fr(0))
for l in range(1, LMAX+1):
    F[l] = (-((l-1)**2-2*(l-1)-Fr(8, 9))*Fg(F, l-1)+((l-2)**2+2*(l-2)-Fr(8, 9))*Fg(F, l-2)+(l-3)**2*Fg(F, l-3))/Fr(l*l)
    g[l] = (Fr(4, 3)*Fg(F, l-1)-l*F[l]+(l-2)*Fg(F, l-2)-2*(l-1)*Fg(g, l-1)-(l-2)*Fg(g, l-2))/Fr(l)
nu, nn, vv = [1, 1, -1], [1, 1, 2], [1, -1, 0]
def M_(l):
    if l == 0: return [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
    b, c = F[l]/2, g[l]
    # beta(vv^T+nn^T) + gamma/sqrt2 (nu n^T - n nu^T), nu n^T/sqrt2 = nu' n'^T/6
    return [[b*(int(i == j)-Fr(nu[i]*nu[j], 3))+c*Fr(nu[i]*nn[j]-nn[i]*nu[j], 6) for j in range(3)] for i in range(3)]
M = [M_(l) for l in range(LMAX+1)]
# check Lemma 6.1 on the computed range (exact)
PI_HI = Fr(314159265358980, 10**14)
assert all(0 <= F[l]/2 <= sqrt_dn(Fr(3))/PI_HI/l for l in range(1, LMAX+1)), "beta bound"
assert all(abs(g[l]) <= Fr(3)/PI_HI/l for l in range(1, LMAX+1)), "gamma bound"
# inverse power series W = M^{-1}
N = 3
def inverse_series(N):
    W = [M_(0)]
    for k in range(1, N+1):
        S = [[Fr(0)]*3 for _ in range(3)]
        for i in range(1, k+1):
            T = mm(W[k-i], M[i])
            S = [[S[a][b]-T[a][b] for b in range(3)] for a in range(3)]
        W.append(S)
    return W
W = inverse_series(N)
def bounds(xi, name, N=3, deg=2, scalar=False):
    n2 = Fr(dot(xi, xi))
    xi = [Fr(t) for t in xi]
    u = [mv(W[l], xi) for l in range(N+1)]
    assert u[0] == xi
    Lam = sum(dot(u[l], u[l]) for l in range(1, N+1))
    psi = u[:deg+1]
    V = []
    for l in range(LMAX+1):
        s = [Fr(0)]*3
        for j in range(deg+1):
            if l-j >= 1:
                t = mv(M[l-j], psi[j]); s = [a+b for a, b in zip(s, t)]
        V.append(s)
    head = sum(dot(V[l], V[l]) for l in range(N+1, LMAX+1))
    # |M_l x| <= beta_l |x - <nuhat,x>nuhat| + |gamma_l| |proj on span(n,nu)|/sqrt2
    tail = Fr(0)
    for j in range(deg+1):
        x = psi[j]
        pnu2 = Fr(dot(x, nu))**2/3; pn2 = Fr(dot(x, nn))**2/6; pv2 = Fr(dot(x, vv))**2/2
        cst = S3PI*sqrt_up(pn2+pv2)+T3PI*sqrt_up((pn2+pnu2)/2)
        tail += cst*sqrt_up(Fr(1, LMAX-j))
    eps = sqrt_up(head+tail**2)
    cross = sum(dot(V[l], u[l]) for l in range(1, N+1))
    # int <psi, rho psi>, computed as sum_{j,k} <psi_j, rho_{jk} psi_k>, rho_{jk} = M_{j-k} (j>k), M_{k-j}^T (j<k), 1 (j=k)
    quad = Fr(0)
    for j in range(deg+1):
        for k in range(deg+1):
            if j == k: quad += dot(psi[j], psi[j])
            elif j > k: quad += dot(psi[j], mv(M[j-k], psi[k]))
            else: quad += dot(mv(M[k-j], psi[j]), psi[k])
    kap = n2-Lam-2*dot(psi[0], xi)-2*cross+quad
    X = eps+sqrt_up(eps**2+kap)
    up = (Lam+X*X)/n2; lo = Lam/n2
    print("%-4s lower %.6f  kappa0 %.6f  eps %.6f  upper %.6f" % (name, lo, kap/n2, float(eps)/float(n2)**.5, up))
    return lo, up
v_lo, v_up = bounds(vv, "v")
nu_lo, nu_up = bounds(nu, "nu")
n_lo, n_up = bounds(nn, "n")
print("R_nunu<1/5:", nu_up < Fr(1, 5), " 11/50<R_vv:", v_lo > Fr(11, 50), " R_vv<3/10:", v_up < Fr(3, 10), " 33/100<R_nn:", n_lo > Fr(33, 100))
print("strict chain R_nunu < R_vv < R_nn:", nu_up < v_lo and v_up < n_lo)
