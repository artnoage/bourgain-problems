#!/usr/bin/env python3
"""Complement to check_two_modes.py.
(A) low modes (1,3) with |q_3|^2 = 0.35 |q_1|^2 (0.6 is close to the zero 2/3 of the divisor 2 I_1 - 3 I_3 of the resonance
    3*3^2 - 2*1^2 = 5^2, |kappa| = 6; the fixed point iteration for U did not converge there), implicit diagonal term.
(B) low modes (1,2): quadruples with c-a << a (cluster) and with b >> a."""
import check_two_modes as T
from mpmath import mp, mpf, sqrt, nstr
def low(l1, l2, p1, p2, b, f2):
    NM, KM, conv = T.NM, T.KM, T.conv
    r = {}
    for (l, k, p) in ((l1, 0, p1), (l2, 1, p2)):
        r[l, k] = p/sqrt(mpf(2)); r[-l, k] = -r[l, k]
    w1, w2 = mpf(l1)**2, mpf(l2)**2
    for it in range(200):
        rb = {(-n, -k): x for (n, k), x in r.items()}
        Y = conv(r, rb, 2*NM, 2*KM); Y2 = conv(Y, Y, 2*NM, 2*KM) if f2 else {}
        F = {q: b*Y.get(q, 0)+f2*Y2.get(q, 0) for q in set(Y) | set(Y2)}
        V00 = 2*b*Y[0, 0] + 3*f2*Y2.get((0, 0), 0)
        N = conv(F, r, NM, KM)
        w1n = l1**2 + N[l1, 0]/r[l1, 0]; w2n = l2**2 + N[l2, 1]/r[l2, 1]
        new = {(l1, 0): r[l1, 0], (-l1, 0): r[-l1, 0], (l2, 1): r[l2, 1], (-l2, 1): r[-l2, 1]}
        for (n, k), x in N.items():
            if (n, k) in new or n == 0: continue
            d = n*n - w1n - k*(w2n-w1n) + V00
            new[n, k] = -(x - V00*r.get((n, k), 0))/d
        new = {q: x for q, x in new.items() if abs(x) > T.EPS}
        err = max(abs(new.get(q, 0)-r.get(q, 0)) for q in set(new) | set(r)) + abs(w1n-w1)+abs(w2n-w2)
        r, w1, w2 = new, w1n, w2n
        if err < mpf(10)**(-44): break
    rb = {(-n, -k): x for (n, k), x in r.items()}
    Y = conv(r, rb, 2*NM, 2*KM); Y2 = conv(Y, Y, 2*NM, 2*KM) if f2 else {}
    V = {q: 2*b*Y.get(q, 0)+3*f2*Y2.get(q, 0) for q in set(Y) | set(Y2)}
    rr = {q: -x for q, x in conv(r, r, 2*NM, 2*KM).items()}
    Wa = {q: b*x for q, x in rr.items()}
    if f2:
        for q, x in conv(Y, rr, 2*NM, 2*KM).items(): Wa[q] = Wa.get(q, 0)+2*f2*x
    return r, w1, w2, V, Wa, err

def run(l1, l2, b, f2, eps, ratio, quads):
    p1, p2 = sqrt(mpf(eps)), sqrt(mpf(eps)*mpf(ratio))
    r, w1, w2, V, W, err = low(l1, l2, p1, p2, mpf(b), mpf(f2))
    c2 = sum(x*x for (s, k), x in V.items() if s)/4 - sum(x*x for x in W.values())/2
    lead = -mpf(b)**2/4*(p1**4+p2**4)
    print(f"low modes ({l1},{l2}) b={b} f2={f2} |q_l1|^2={eps} |q_l2|^2={ratio}*{eps}: residual {nstr(err,2)}, |u-harmonic (5,3)| = {nstr(abs(r.get((5,3),0)),3)}, c2 = {nstr(c2,12)}, (c2-lead)/A^3 = {nstr((c2-lead)/mpf(eps)**3,6)}", flush=True)
    for Q in quads:
        assert Q[0]**2+Q[1]**2 == Q[2]**2+Q[3]**2
        x = [T.nu(j, w1, w2, V, W) for j in Q]
        kz = mpf(1)/Q[0]**2+mpf(1)/Q[1]**2-mpf(1)/Q[2]**2-mpf(1)/Q[3]**2
        s = (x[0]+x[1]-x[2]-x[3])/kz
        print(f"     {str(Q):<44} kappa.z = {nstr(kz,5):>11}  quotient to (*) {nstr(s/c2,12):>16}  a^2(quotient-1) = {nstr((s/c2-1)*Q[0]**2,6)}", flush=True)
def fam(a): return (a, 3*a+5, a+3, 3*a+4)
print("(A)")
for (b, f2) in ((1, 0), (1, 3), (-1, 2)):
    for eps in ("0.01", "0.001"):
        run(1, 3, b, f2, eps, "0.35", [fam(300), fam(10**4), fam(10**6)])
print("(B)")
cl = (10081, 10367, 10225, 10225)
a, c = 1000, 31007; N = c*c-a*a
far = (a, (N+1)//2, c, (N-1)//2)
for (b, f2) in ((1, 0), (1, 3)):
    run(1, 2, b, f2, "0.001", "0.6", [cl, far])
