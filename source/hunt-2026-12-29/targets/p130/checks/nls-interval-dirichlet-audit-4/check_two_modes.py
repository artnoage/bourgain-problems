#!/usr/bin/env python3
"""Second derivation of Lemma 6.5, numerical control with TWO low modes l1 < l2 (needed for class (3): k' != 0).
U = exp(-i w1 t) V(t,x), V periodic in t with frequency Delta = w2 - w1: quasi-periodic solution of
     i u_t = -u_xx + f(|u|^2) u, f(y) = b y + f2 y^2, odd in x.
Linearization at U:  i w_t = -w_xx + V w + W conj(w),  V = f + y f', W = f' U^2, y = |U|^2.
WKB for a high plane wave n:  nu_n = n^2 + c0 + c2/n^2 + O(n^-4),
     c2 = (1/4) < (V - <V>_x)^2 > - (1/2) < |W|^2 >            (*)
Test: (kappa.nu)/(kappa.z) -> c2 for quadruples (a,3a+5;a+3,3a+4), a up to 10^6, and c2 = -(b^2/4) sum I_l^2 + O(A^3).
An odd power 1/n that survives for +n and -n would give a term growing like a.   60 digits, evidence only."""
from mpmath import mp, mpf, sqrt, nstr
import sys
mp.dps = 60
NM, KM = 12, 4
EPS = mpf(10)**(-48)

def conv(P, Q, smax, kmax, sgn=1):
    R = {}
    for (s, k), x in P.items():
        for (t, l), y in Q.items():
            u, v = s+t, k+l
            if abs(u) <= smax and abs(v) <= kmax:
                R[u, v] = R.get((u, v), 0) + x*y
    return {q: x for q, x in R.items() if abs(x) > EPS}

def low(l1, l2, p1, p2, b, f2):
    r = {}
    for (l, k, p) in ((l1, 0, p1), (l2, 1, p2)):
        r[l, k] = p/sqrt(mpf(2)); r[-l, k] = -r[l, k]
    w1, w2 = mpf(l1)**2, mpf(l2)**2
    for it in range(80):
        rb = {(-n, -k): x for (n, k), x in r.items()}
        Y = conv(r, rb, 2*NM, 2*KM)
        Y2 = conv(Y, Y, 2*NM, 2*KM) if f2 else {}
        F = {q: b*Y.get(q, 0)+f2*Y2.get(q, 0) for q in set(Y) | set(Y2)}
        N = conv(F, r, NM, KM)
        w1n = l1**2 + N[l1, 0]/r[l1, 0]; w2n = l2**2 + N[l2, 1]/r[l2, 1]
        new = {(l1, 0): r[l1, 0], (-l1, 0): r[-l1, 0], (l2, 1): r[l2, 1], (-l2, 1): r[-l2, 1]}
        for (n, k), x in N.items():
            if (n, k) in new or n == 0: continue
            d = n*n - w1n - k*(w2n-w1n)
            new[n, k] = -x/d
        new = {q: x for q, x in new.items() if abs(x) > EPS}
        err = max(abs(new.get(q, 0)-r.get(q, 0)) for q in set(new) | set(r)) + abs(w1n-w1)+abs(w2n-w2)
        r, w1, w2 = new, w1n, w2n
        if err < mpf(10)**(-46): break
    rb = {(-n, -k): x for (n, k), x in r.items()}
    Y = conv(r, rb, 2*NM, 2*KM); Y2 = conv(Y, Y, 2*NM, 2*KM) if f2 else {}
    V = {q: 2*b*Y.get(q, 0)+3*f2*Y2.get(q, 0) for q in set(Y) | set(Y2)}
    rr = {q: -x for q, x in conv(r, r, 2*NM, 2*KM).items()}                  # U^2 = - sum r r'
    Wa = {q: b*x for q, x in rr.items()}
    if f2:
        for q, x in conv(Y, rr, 2*NM, 2*KM).items(): Wa[q] = Wa.get(q, 0)+2*f2*x
    return r, w1, w2, V, Wa, err

def nu(j, w1, w2, V, W, S=12, K=4):
    De = w2-w1
    A = {(0, 0): mpf(1)}; B = {}
    nuv = mpf(j)**2 - w1
    Vl = list(V.items()); Wl = list(W.items())
    for it in range(60):
        NA, NB = {}, {}
        for (n, k), x in A.items():
            for (s, l), v in Vl:
                q = (n+s, k+l)
                if abs(q[0]) <= S and abs(q[1]) <= K: NA[q] = NA.get(q, 0)+v*x
            for (s, l), v in Wl:
                q = (n-s, k-l)
                if abs(q[0]) <= S and abs(q[1]) <= K: NB[q] = NB.get(q, 0)+v*x
        for (n, k), x in B.items():
            for (s, l), v in Vl:
                q = (n-s, k-l)
                if abs(q[0]) <= S and abs(q[1]) <= K: NB[q] = NB.get(q, 0)+v*x
            for (s, l), v in Wl:
                q = (n+s, k+l)
                if abs(q[0]) <= S and abs(q[1]) <= K: NA[q] = NA.get(q, 0)+v*x
        new = mpf(j)**2 - w1 + NA.get((0, 0), 0)
        A2 = {(0, 0): mpf(1)}; B2 = {}
        for (n, k), x in NA.items():
            if (n, k) == (0, 0): continue
            y = x/(new + k*De - (mpf(j)+n)**2 + w1)
            if abs(y) > mpf(10)**(-56): A2[n, k] = y
        for (n, k), x in NB.items():
            y = -x/(new + k*De + (mpf(j)+n)**2 - w1)
            if abs(y) > mpf(10)**(-56): B2[n, k] = y
        d = abs(new-nuv); nuv, A, B = new, A2, B2
        if d < mpf(10)**(-46)*mpf(j)**2: break
    return nuv + w1

if __name__ == "__main__":
    for (l1, l2) in ((1, 2), (1, 3)):
        for (b, f2) in ((1, 0), (1, 3), (-1, 2)):
            for eps in ("0.01", "0.001"):
                p1, p2 = sqrt(mpf(eps)), sqrt(mpf(eps)*mpf('0.6'))
                r, w1, w2, V, W, err = low(l1, l2, p1, p2, mpf(b), mpf(f2))
                c2 = sum(x*x for (s, k), x in V.items() if s)/4 - sum(x*x for x in W.values())/2
                lead = -mpf(b)**2/4*(p1**4+p2**4)
                print(f"low modes ({l1},{l2}) b={b} f2={f2} |q_l1|^2={eps}, |q_l2|^2=0.6*{eps}: residual {nstr(err,2)}, c2 formula (*) = {nstr(c2,12)}, "
                      f"-(b^2/4) sum I^2 = {nstr(lead,8)}, (c2-lead)/A^3 = {nstr((c2-lead)/mpf(eps)**3,6)}", flush=True)
                for a in (30, 300, 3000, 10**5, 10**6):
                    Q = (a, 3*a+5, a+3, 3*a+4)
                    x = [nu(j, w1, w2, V, W) for j in Q]
                    kz = mpf(1)/Q[0]**2+mpf(1)/Q[1]**2-mpf(1)/Q[2]**2-mpf(1)/Q[3]**2
                    s = (x[0]+x[1]-x[2]-x[3])/kz
                    print(f"     a={a:<8d} (kappa.nu)/(kappa.z) = {nstr(s,14):>22}   quotient to (*) {nstr(s/c2,12)}   a^2(quotient-1) = {nstr((s/c2-1)*a*a,6)}", flush=True)
