#!/usr/bin/env python3
"""Test of the lower bound of Lemma 6.5 for the nonlinear problem itself: standing wave u = e^{-i mu t} phi(x) which bifurcates from the mode 1,
|q_1|^2 = I_1; frequencies nu_j of the linearized equation (high precision); divisors of quadruples of the other modes
   (nu_a+nu_b-nu_c-nu_d)/(I_1^2 kappa.z)   ->   -(b^2/4)(1 + O(a^-2) + O(I_1)),   exact limit I_1->0 from (3.19):  -(b^2/8) sum kappa_j G_1(j^2)/kappa.z
and the expansion of nu_h + mu - h^2 in even powers of 1/h."""
import mpmath as mp
import sys
mp.mp.dps = 40
N = 64           # sine modes of the linearization
J = 25           # largest mode of phi

def conv(x, y, R):
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            k = i+j
            if abs(k) <= R: out[k] = out.get(k, mp.mpf(0))+a*b
    return out
def lin(*ts):
    out = {}
    for c, x in ts:
        for k, v in x.items(): out[k] = out.get(k, mp.mpf(0))+c*v
    return out
# odd real function phi = sqrt2 sum q_j sin jx.  Work with phi/i : coefficients p_n = q_|n| sgn(n)/sqrt2 ; phi = sum_n (p_n/i) e^{inx};  phi^2 = - sum (p*p)_n e^{inx}
def standing(I1, b, f2):
    q = {1: mp.sqrt(I1)}
    mu = mp.mpf(1)
    for it in range(60):
        p = {}
        for j, v in q.items(): p[j] = v/mp.sqrt(2); p[-j] = -v/mp.sqrt(2)
        sq = {k: -v for k, v in conv(p, p, 2*N+2).items()}          # phi^2
        g = conv(lin((b, sq), (f2, conv(sq, sq, 2*N+2))), p, J)      # f(phi^2) phi  (divided by the same 1/i)
        gj = {j: g.get(j, mp.mpf(0))*mp.sqrt(2) for j in range(1, J+1, 2)}
        mu_new = 1+gj[1]/q[1]
        qn = {1: q[1]}
        for j in range(3, J+1, 2): qn[j] = -gj[j]/(j*j-mu_new)
        d = abs(mu_new-mu)+sum(abs(qn[j]-q.get(j, 0)) for j in qn)
        q, mu = qn, mu_new
        if d < mp.mpf(10)**(-36): break
    p = {}
    for j, v in q.items(): p[j] = v/mp.sqrt(2); p[-j] = -v/mp.sqrt(2)
    sq = {k: -v for k, v in conv(p, p, 2*N+2).items()}
    sq2 = conv(sq, sq, 2*N+2)
    f = lin((b, sq), (f2, sq2)); h = lin((2*b, sq), (4*f2, sq2))      # f(phi^2), 2 f'(phi^2) phi^2
    return q, mu, f, h
def mat(V, shift):
    A = mp.matrix(N, N)
    for i in range(1, N+1):
        for j in range(1, N+1):
            A[i-1, j-1] = V.get(i-j, mp.mpf(0))-V.get(i+j, mp.mpf(0))+((i*i-shift) if i == j else 0)
    return A
def freqs(I1, b, f2):
    q, mu, f, h = standing(I1, b, f2)
    Lm = mat(f, mu); Lp = mat(lin((1, f), (1, h)), mu)
    e, U = mp.eigsy(Lm)
    e = [mp.mpf(0) if abs(x) < mp.mpf(10)**(-25) else x for x in e]
    R = U*mp.diag([mp.sqrt(x) for x in e])*U.T
    w = mp.eigsy(R*Lp*R, eigvals_only=True)
    nu = sorted(mp.sqrt(abs(x)) for x in w)
    return mu, {j+1: nu[j] for j in range(N)}, abs(nu[0])           # nu[0]=0 is the mode 1 itself
G = lambda l, j: mp.mpf(1)/(j-l)**2+mp.mpf(1)/(j+l)**2
Q = [(2, 11, 5, 10), (2, 9, 6, 7), (3, 11, 7, 9), (4, 13, 8, 11), (5, 14, 10, 11), (5, 20, 8, 19), (8, 29, 11, 28), (7, 24, 15, 20), (10, 35, 13, 34)]
for b, f2, I1 in ((1, 0, '0.01'), (-1, 0, '0.01'), (1, 1, '0.01'), (1, -1, '0.01'), (1, 1, '0.001'), (1, 1, '0.1'), (1, 5, '0.01')):
    I = mp.mpf(I1)
    mu, nu, z0 = freqs(I, mp.mpf(b), mp.mpf(f2))
    print(f"f(y) = {b} y + {f2} y^2, I_1 = {I1}: mu = {mp.nstr(mu, 12)}, nu_1 = {mp.nstr(z0, 3)}")
    for a, B, c, d in Q:
        assert a*a+B*B == c*c+d*d
        kz = mp.mpf(1)/a**2+mp.mpf(1)/B**2-mp.mpf(1)/c**2-mp.mpf(1)/d**2
        div = nu[a]+nu[B]-nu[c]-nu[d]
        lim = -(G(1, a)+G(1, B)-G(1, c)-G(1, d))/8
        print(f"   ({a},{B};{c},{d}): divisor/I_1^2 = {mp.nstr(div/I**2, 8)}, limit by (3.19) {mp.nstr(lim*b*b, 8)};  divisor/(I_1^2 kappa.z) = {mp.nstr(div/I**2/kz, 7)}, bound of Lemma 6.5: {-b*b/25.}")
    # even expansion: fit nu_h+mu-h^2 = c0+c1/h+c2/h^2+c3/h^3+c4/h^4+... on h=20..26
    hs = list(range(20, 28)); n = len(hs)
    A = mp.matrix(n, n); r = mp.matrix(n, 1)
    for i, h in enumerate(hs):
        r[i] = nu[h]+mu-h*h
        for k in range(n): A[i, k] = mp.mpf(h)**(-k)
    c = mp.lu_solve(A, r)
    print("   nu_h+mu-h^2 = sum c_k h^-k, interpolation at h=20..27: c0..c4 =", [mp.nstr(c[k], 6) for k in range(5)], f"; c2/I_1^2 = {mp.nstr(c[2]/I**2, 7)}, c4/c2 = {mp.nstr(c[4]/c[2], 5)} (text: -1/4, 3)")
