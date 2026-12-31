#!/usr/bin/env python3
"""Exact checks for NOTE-PART-7.md, Sections 40.1, 40.3, 40.5 (auditor 2).  Only integers and Fractions."""
from fractions import Fraction as Fr
from collections import defaultdict
import itertools, random

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)

PLUS, MINUS = (0, 4, 7, 11), (1, 2, 9, 10)
def q(t):
    v = defaultdict(int)
    for a in PLUS: v[t+a] += 1
    for b in MINUS: v[t+b] -= 1
    return dict(v)
def scal(c, v): return {n: c*x for n, x in v.items()}
def add(*vs):
    w = defaultdict(int)
    for v in vs:
        for n, x in v.items(): w[n] += x
    return {n: x for n, x in w.items() if x}
def D(c): return scal(2, q(24*c+1))
def Y(c): return scal(2, q(24*c+13))
def b(c): return 24*c+4
def cell(n): return (n-1)//24

# ------------------------------------------------------------------ 40.1
def nu_j(c):
    x, nu = c+1, 0
    while x % 2 == 0: x //= 2; nu += 1
    return nu, (x-1)//2
def succ(c): return c + 2**(nu_j(c)[0]+1)

C = 4000
check("supports of D_c, Y_c as listed, disjoint, without b_c, inside the cell",
      all(set(D(c)) == {24*c+n for n in (1,2,3,5,8,10,11,12)} and
          set(Y(c)) == {24*c+n for n in (13,14,15,17,20,22,23,24)} and
          not set(D(c)) & set(Y(c)) and b(c) not in set(D(c)) | set(Y(c)) and
          {cell(n) for n in list(D(c))+list(Y(c))+[b(c)]} == {c} for c in range(200)))
check("(40.1): moments r=0..3 vanish, r=4 does not",
      all(sum(n**r*x for n, x in v.items()) == 0 for c in range(60) for v in (D(c), Y(c)) for r in range(4))
      and all(sum(n**4*x for n, x in v.items()) != 0 for c in range(60) for v in (D(c), Y(c))))
check("c+1 = 2^nu(2j+1); c^+ has the same nu and j+1", all(
      2**nu_j(c)[0]*(2*nu_j(c)[1]+1) == c+1 and nu_j(succ(c)) == (nu_j(c)[0], nu_j(c)[1]+1) for c in range(C)))
terms = defaultdict(list)
for c in range(C):
    terms[c].append(c); terms[succ(c)].append(c)
check("every cell occurs in at most two terms (own, predecessor)",
      all(len(terms[c]) == (2 if nu_j(c)[1] > 0 else 1) for c in range(C)))
check("chain nu=0 is c_j=2j; chain nu: c_j=2^nu(2j+1)-1",
      all(nu_j(2**nu*(2*j+1)-1) == (nu, j) for nu in range(8) for j in range(40)))

# monomials of the term with index c: (coefficient, exponent vector k, gamma-exponents)
def gam(v, p): return {n: p for n in v}
def term(c):
    p = succ(c); d, y, dp, yp = D(c), Y(c), D(p), Y(p)
    return [(Fr(1), add(d, scal(-2, dp)), {}),
            (Fr(1), dict(yp), {b(c): 1}),
            (Fr(1), add(yp, scal(-1, y)), {**gam(d,1), **gam(y,1), **gam(yp,1)}),
            (Fr(1), add(yp, y, scal(-1, d)), {**gam(y,1), **gam(yp,1)}),
            (Fr(-1,2), add(scal(2, yp), scal(-1, d)), gam(y,2)),
            (Fr(-1,2), add(d, scal(-2, y)), gam(yp,2))]
def degree(k, g): return sum(abs(x) for x in k.values()) + 2*sum(g.values())
degs = {tuple(degree(k, g) for _, k, g in term(c)) for c in range(300)}
check("degrees 48, 18, 80,80,80,80: " + str(degs), degs == {(48,18,80,80,80,80)})
def mod_exp(k, g):
    """exponent of gamma_n in |monomial|: |k_n|/2 + g_n"""
    w = defaultdict(Fr)
    for n, x in k.items(): w[n] += Fr(abs(x), 2)
    for n, x in g.items(): w[n] += x
    return {n: x for n, x in w.items() if x}
good = True
for c in range(100):
    p = succ(c); T = term(c)
    G = {**gam(D(c),1), **gam(Y(c),2), **gam(Y(p),2)}
    good &= all(mod_exp(k, g) == G for _, k, g in T[2:])
    good &= mod_exp(T[0][1], T[0][2]) == {**gam(D(c),1), **gam(D(p),2)}
    good &= mod_exp(T[1][1], T[1][2]) == {b(c): 1, **gam(Y(p),1)}
    A, B = add(Y(p), scal(-1, Y(c))), add(Y(p), Y(c), scal(-1, D(c)))
    good &= T[2][1] == A and T[3][1] == B and T[4][1] == add(A, B) and T[5][1] == add(A, scal(-1, B))
check("moduli and phases in R_c: G cos A, G cos B, -G/2 cos(A+B), -G/2 cos(A-B)", good)
# identity (35.5) as an identity of Laurent polynomials in e^{iA}, e^{iB}
def lp_mul(p, q_):
    r = defaultdict(Fr)
    for (a, b_), x in p.items():
        for (c_, d_), y in q_.items(): r[(a+c_, b_+d_)] += x*y
    return {k: v for k, v in r.items() if v}
def lp_add(*ps):
    r = defaultdict(Fr)
    for f, p in ps:
        for k, v in p.items(): r[k] += f*v
    return {k: v for k, v in r.items() if v}
def cos_(a, b_): return lp_add((Fr(1,2), {(a,b_): Fr(1)}), (Fr(1,2), {(-a,-b_): Fr(1)}))
one = {(0,0): Fr(1)}
lhs = lp_add((1, one), (-1, lp_mul(lp_add((1, one), (-1, cos_(1,0))), lp_add((1, one), (-1, cos_(0,1))))))
rhs = lp_add((1, cos_(1,0)), (1, cos_(0,1)), (Fr(-1,2), cos_(1,1)), (Fr(-1,2), cos_(1,-1)))
check("identity (35.5)", lhs == rhs)
check("every exponent k has moments 0..3 equal to zero (translations, phases, and also n^2, n^3)",
      all(sum(n**r*x for n, x in k.items()) == 0 for c in range(60) for _, k, _ in term(c) for r in range(4)))
check("every monomial contains each of its modes at least twice",
      all(abs(k.get(n, 0)) + 2*g.get(n, 0) >= 2 for c in range(100) for _, k, g in term(c) for n in set(k) | set(g)))
best = (Fr(0), None)
for c in range(C):
    for c1 in terms[c]:
        for c2 in (c1, succ(c1)):
            r = Fr(24*c+24, 24*c2+1)
            if r > best[0]: best = (r, (24*c+24, 24*c2+1))
check("max n/n' over cells which occur in a common term is 72: " + str(best), best[0] == 72)

# ------------------------------------------------------------------ S_n of q, table, sums
def S(v, n): return sum(x for k, x in v.items() if k >= n)
t = 7
sig = {a: S(q(t), t+a) for a in range(-3, 16)}
check("Lemma 40.2(a)", {a: x for a, x in sig.items() if x} == {1:-1, 8:-1, 9:-1, 3:1, 4:1, 11:1})
special = (4, 7)
Jb = {a: (2 if a in special else 1) for a in PLUS+MINUS}
w = {a: sum(x for k, x in Jb.items() if k >= a) for a in range(12)}
sg = {a: x for a, x in sig.items() if x}
check("w_a table", {a: w[a] for a in sg} == {1:9, 3:7, 4:7, 8:3, 9:3, 11:1})
check("sums with sigma, w", [sum(sg.values()), sum(a*x for a, x in sg.items()), sum(x*w[a] for a, x in sg.items()),
      sum(a*x*w[a] for a, x in sg.items()), sum(x*w[a]**2 for a, x in sg.items()), sum(x**3 for x in sg.values()),
      sum(x*x for x in sg.values()), sum(a*x*x for a, x in sg.items()), sum(x*x*w[a] for a, x in sg.items())]
      == [0,0,0,0,0,0,6,36,30])
check("special modes are +5,+8,+17,+20 in the cell", {1+a for a in special} | {13+a for a in special} == {5,8,17,20})

# ------------------------------------------------------------------ E_4 as a function of the actions, three ways
def tails(g, N): 
    s = [Fr(0)]*(N+3)
    for n in range(N, 0, -1): s[n] = s[n+1] + g.get(n, Fr(0))
    return s
def E4_text(g, N):
    s = tails(g, N); E2 = sum(n*x for n, x in g.items())
    return E2*E2/2 + sum(n**3*x for n, x in g.items()) - 3*sum((n-Fr(1,2))*s[n]**2 for n in range(1, N+1)) + sum(s[n]**3 for n in range(1, N+1))
def E4_trace(g, N):
    """E4 - E2^2/2 = (tr L^4 - tr L'^4)/4, spec L = {n - S_{n+1}: 0<=n<=N}, spec L' = {n - S_n: 1<=n<=N}"""
    s = tails(g, N); E2 = sum(n*x for n, x in g.items())
    return E2*E2/2 + Fr(1,4)*(sum((n-s[n+1])**4 for n in range(0, N+1)) - sum((n-s[n])**4 for n in range(1, N+1)))
def E_res(g, N, k):
    """E_k = sum_n lambda_n^k |<1|f_n>|^2 with |<1|f_n>|^2 = residues of prod(lambda_{n-1}+1+z)/prod(lambda_n+z)"""
    s = tails(g, N); lam = [n - s[n+1] for n in range(N+1)]
    tot = Fr(0)
    for n in range(N+1):
        num = den = Fr(1)
        for p in range(1, N+1): num *= lam[p-1] + 1 - lam[n]
        for p in range(N+1):
            if p != n: den *= lam[p] - lam[n]
        tot += lam[n]**k * num/den
    return tot
random.seed(5)
good = True
for _ in range(40):
    N = random.randint(1, 9)
    g = {n: Fr(random.randint(0, 40), random.randint(1, 12)) for n in range(1, N+1)}
    s = tails(g, N)
    good &= E_res(g, N, 0) == 1 and E_res(g, N, 1) == 0
    good &= E_res(g, N, 2) == sum(n*x for n, x in g.items())
    good &= E_res(g, N, 3) == sum(n*n*x for n, x in g.items()) - sum(x*x for x in s)
    good &= E_res(g, N, 4) == E4_text(g, N) == E4_trace(g, N)
check("(40.17), (B3), (B4) from the residues, 40 random rational sequences", good)

# ------------------------------------------------------------------ the change of E_4 with the real J^0, including the switch mode
def J0(m, rho, nu=0):
    cs = [2**nu*(2*j+1)-1 for j in range(m+2)]
    rj = [max(Fr(1, 2**j), rho) for j in range(m+2)]
    J = {}
    for j in range(m+1):
        for n in D(cs[j]): J[n] = (12 if (n-24*cs[j]-1) in special else 6)*rj[j]
    for j in range(m+2):
        for n in Y(cs[j]): J[n] = (12 if (n-24*cs[j]-13) in special else 6)*rj[j]
    J[b(cs[m])] = rho
    return J, cs, rj
def gamma(m, rho, P, kappa, nu=0):
    J, cs, rj = J0(m, rho, nu)
    v = add(*[scal(P[j], D(cs[j])) for j in range(m+1)], *[scal(P[m+1+j], Y(cs[j])) for j in range(m+2)])
    return {n: kappa*(J[n] + v.get(n, 0)) for n in J}
def dE4_formula(m, rho, P, Q, kappa):
    """text: -k^2 p^2(72t'+396) + k^3 p^2(2160 rho_j+72R) + exact switch correction, differences Q minus P"""
    J, cs, rj = J0(m, rho)
    tot = Fr(0)
    for idx in range(2*m+3):
        j = idx if idx <= m else idx-m-1
        tp = 24*cs[j] + (1 if idx <= m else 13)
        R = sum(x for n, x in J.items() if n > tp+11)
        for p, sgn in ((Q[idx], 1), (P[idx], -1)):
            x = -kappa**2*p*p*(72*tp+396) + kappa**3*p*p*(2160*rj[j]+72*R)
            if idx == m:   # switch mode at t'+3
                A = {a: 6*rj[m]*w[a]+R for a in (1, 3)}
                x += -3*kappa**2*sum((tp+a-Fr(1,2))*4*p*sg[a]*rho for a in (1,3))
                x += kappa**3*sum(3*((A[a]+rho)**2-A[a]**2)*2*p*sg[a] + 3*rho*4*p*p for a in (1,3))
            tot += sgn*x
    return tot
good = True
for m in (1, 2, 3):
    for _ in range(3):
        rho, kappa = Fr(1, random.randint(5, 40)), Fr(random.randint(1, 30), 10)
        rj = J0(m, rho)[2]
        lim = [rj[j] for j in range(m+1)] + [rj[j] for j in range(m+2)]
        P = [x*Fr(random.randint(-104, 104), 100) for x in lim]; Q = [x*Fr(random.randint(-104, 104), 100) for x in lim]
        g0, g1 = gamma(m, rho, P, kappa), gamma(m, rho, Q, kappa); N = max(g0)
        good &= all(x > 0 for x in g0.values()) and all(x > 0 for x in g1.values())
        d = E4_trace(g1, N) - E4_trace(g0, N)
        good &= d == dE4_formula(m, rho, P, Q, kappa)
        good &= sum(n**3*x for n, x in g0.items()) == sum(n**3*x for n, x in g1.items())
        # H_BO changes by -24 k^2(|Q|^2-|P|^2)
        H = lambda g: sum(n*n*x for n, x in g.items()) - sum(x*x for x in tails(g, N))
        good &= H(g1) - H(g0) == -24*kappa**2*(sum(x*x for x in Q) - sum(x*x for x in P))
check("block formula for the change of E_4 (with the exact switch correction) and of H_BO, m=1,2,3", good)

# ------------------------------------------------------------------ limit
geo = lambda x: 1/(1-x)                 # sum x^j
geo1 = lambda x: x/(1-x)**2             # sum j x^j
q4, q8 = Fr(1,4), Fr(1,8)
A1 = 3456*geo1(q4)+468*geo(q4); A2 = q4*((72*13+396)+(72*61+396)); A3 = 15120*geo(q8); A4 = q4*(2160+72*120 + Fr(1,2)*(2160+72*120))
check(f"2160, 1530, 17280, 4050: {A1}, {A2}, {A3}, {A4}", (A1, A2, A3, A4) == (2160, 1530, 17280, 4050))
muN2, mu02 = 1/(geo(q4)+Fr(1,2)), 1/geo(q4)
check("mu_0^2 = 3/4, mu_N^2 = 6/11", (mu02, muN2) == (Fr(3,4), Fr(6,11)))
k2 = -(muN2*(A1+A2)-mu02*A1); k3 = muN2*(A3+A4)-mu02*A3
check(f"limit of the change of E_4: {k2} k^2 + {k3} k^3", (k2, k3) == (Fr(-4320,11), Fr(-14580,11)))
print("     4320/11 =", float(Fr(4320,11)), "  14580/11 =", float(Fr(14580,11)))
# third way: in the limit dE_4 = - sum d(lambda_n^3)
B1 = 3456*geo1(q4)+(72+360)*geo(q4); B2 = q4*((72*13+360)+(72*61+360))
check("the same from -sum d(lambda_n^3)", -(muN2*(B1+B2)-mu02*B1) == Fr(-4320,11))
check("0.68: 2(0.35-rho/25)>=0.68 for rho<=1/4; 0.738^2<6/11<0.739^2",
      2*(Fr(35,100)-Fr(1,4)/25) >= Fr(68,100) and Fr(738,1000)**2 < Fr(6,11) < Fr(739,1000)**2)
check("list (ii)", sorted(Y(0)) == [13,14,15,17,20,22,23,24])
check("list (iii)", [n for n in range(0, 60) if S(Y(0), n+1) != 0] == [13,15,16,20,21,23] and all(abs(S(Y(0), n+1)) == 2 for n in (13,15,16,20,21,23)))
check("no other block contributes to these S_{n+1}", all(S(v, n+1) == 0 for c in range(0, 40) for v in ([D(c)] + ([Y(c)] if c else [])) for n in (13,15,16,20,21,23)))
check("exponents 31+204(2s+3) = 408s+643; 4*41+40 = 204", all(31+204*(2*s+3) == 408*s+643 for s in range(20)) and 4*41+40 == 204)
check("12*rho + 2/50*rho <= 13 rho;  12+sqrt3 < 14;  12+2*1.04 <= 17", 12+Fr(2,50) <= 13 and 3 < 4 and 12+Fr(208,100) <= 17)

# convergence for the exact J^0 with P=mu_0 v_0, mu_N v_N (rational approximations of the squares enter only through mu^2)
def limit_check(m, rho):
    J, cs, rj = J0(m, rho); tot2 = tot3 = Fr(0)
    v0 = [Fr(1,2**j) for j in range(m+1)] + [Fr(0)]*(m+2)
    vN = [Fr(1,2**j) for j in range(m+1)] + [Fr(1,2), Fr(1,2)] + [Fr(0)]*m
    for idx in range(2*m+3):
        j = idx if idx <= m else idx-m-1
        tp = 24*cs[j] + (1 if idx <= m else 13); R = sum(x for n, x in J.items() if n > tp+11)
        d = Fr(6,11)*vN[idx]**2 - Fr(3,4)*v0[idx]**2
        tot2 += -d*(72*tp+396); tot3 += d*(2160*rj[j]+72*R)
    return float(tot2), float(tot3)
for m, rho in ((3, Fr(1,50)), (6, Fr(1,2000)), (10, Fr(1,10**5)), (16, Fr(1,10**7))):
    print("     m=%d rho=%s: coefficients of k^2, k^3:" % (m, rho), limit_check(m, rho))
print("ALL OK" if ok else "SOME CHECK FAILED")
