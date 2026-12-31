"""Audit 2 of Part 10B, Lemma 57.2: exact expansion of d_x^m f(x,u(x)) as a polynomial in f_{ab} = d_x^a d_s^b f and u_j = d^j u.
Checks, for p = 3..8: (1) all products have sum j_i <= m; (2) in d^p the coefficient of u_p is f_u and at most one factor u_{p-1} occurs otherwise;
(3) in d^{p+1}: coefficient of u_{p+1} = f_u, of u_p = (p+1)(f_xu + f_uu u_1); two factors u_{p-1} only for p = 3, with coefficient 3 f_uu."""
from collections import defaultdict
def step(P):
    R = defaultdict(int)
    for (a, b, js), c in P.items():
        R[(a+1, b, js)] += c
        R[(a, b+1, tuple(sorted(js+(1,))))] += c
        for i in range(len(js)):
            t = list(js); t[i] += 1
            R[(a, b, tuple(sorted(t)))] += c
    return dict(R)
P = {(0, 0, ()): 1}
E = [P]
for m in range(1, 10):
    E.append(step(E[-1]))
for p in range(3, 9):
    A, B = E[p], E[p+1]
    ok = all(sum(js) <= p for (a, b, js) in A) and all(sum(js) <= p+1 for (a, b, js) in B)
    ok &= {k: c for k, c in A.items() if p in k[2]} == {(0, 1, (p,)): 1}
    ok &= all(k[2].count(p-1) <= 1 for k in A)
    ok &= {k: c for k, c in B.items() if p+1 in k[2]} == {(0, 1, (p+1,)): 1}
    ok &= {k: c for k, c in B.items() if p in k[2]} == {(1, 1, (p,)): p+1, (0, 2, (1, p)): p+1}
    two = {k: c for k, c in B.items() if k[2].count(p-1) >= 2}
    ok &= two == ({(0, 2, (2, 2)): 3} if p == 3 else {})
    print("p =", p, ok, " products with two factors u_(p-1) in d^(p+1):", two)
