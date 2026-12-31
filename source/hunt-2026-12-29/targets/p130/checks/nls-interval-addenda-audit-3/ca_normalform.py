#!/usr/bin/env python3
"""
Exact (rational) second order normal form of
    i q_j' = d/d conj(q_j) H,   H = sum_j w_j |q_j|^2 + mean( (b/2)|u|^4 + (f2/3)|u|^6 ),
    u = sum_j q_j e_j(x),
for the three families of eigenfunctions
    N  : e_0=1, e_j=sqrt2 cos jx  (j>=1)
    D  : e_j=sqrt2 sin jx         (j>=1)
computed ONLY from overlap integrals of the e_j (route 1), and compared with the
formulas (3.19), (N.3), (N.4) of the notes, plus the terms with kappa=0, k != 0
which are computed on the circle by enumeration (route 2).

All arithmetic is exact: a coefficient is a pair (Fraction r, parity s) = r*sqrt(2)^s.
b=1; the f2-part is kept separately.
"""
from fractions import Fraction as Fr
from itertools import product, combinations_with_replacement as cwr
from math import factorial
from collections import defaultdict
import sys, time

NEXT = int(sys.argv[1]) if len(sys.argv) > 1 else 5      # external modes 0..NEXT

# ---------------------------------------------------------------- route 1
def overlap(kind, idx):
    """mean over (0,pi) of prod e_j, j in idx, for 4 or 6 indices.
    returns (Fraction r, s): value r*sqrt2^s with s in {0,1}"""
    nz = [j for j in idx if j != 0]
    n = len(nz)
    # prod of 2cos(jx) = sum over signs exp(i (sum +-j) x);  2 sin(jx) = -i(e^{ijx}-e^{-ijx})
    cnt = 0
    for sg in product((1, -1), repeat=n):
        if sum(s*j for s, j in zip(sg, nz)) == 0:
            if kind == 'N':
                cnt += 1
            else:
                p = 1
                for s in sg: p *= s
                cnt += p
    if kind == 'D':
        assert n == len(idx) and n % 2 == 0
        cnt *= (-1)**(n//2)          # (-i)^n
    # e_j = 2cos/sqrt2, so factor 2^{-n/2}
    if n % 2 == 0:
        return (Fr(cnt, 2**(n//2)), 0)
    return (Fr(cnt, 2**((n+1)//2)), 1)

def mult_orders(t):
    """number of different orderings of the multiset t"""
    c = defaultdict(int)
    for x in t: c[x] += 1
    r = factorial(len(t))
    for v in c.values(): r //= factorial(v)
    return r

def build_H4(kind, nmax_int, nmax_ext):
    """H4 = (1/2) sum G_{ijkl} q_i q_j conj(q_k q_l) as dict {(alpha,beta): (r,s)};
    only monomials with at most one letter > nmax_ext."""
    lo = 0 if kind == 'N' else 1
    H = {}
    ext = range(lo, nmax_ext+1)
    allm = range(lo, nmax_int+1)
    # the letters: three external ones and one arbitrary
    seen = set()
    for t3 in cwr(ext, 2):
        for k in ext:
            for l in allm:
                # possibilities: alpha=t3, beta={k,l}; alpha={k,l}, beta=t3
                for (al, be) in ((tuple(sorted(t3)), tuple(sorted((k, l)))),
                                 (tuple(sorted((k, l))), tuple(sorted(t3)))):
                    if (al, be) in seen: continue
                    seen.add((al, be))
                    r, s = overlap(kind, al+be)
                    if r == 0: continue
                    H[(al, be)] = (Fr(1, 2)*r*mult_orders(al)*mult_orders(be), s)
    return H

def D(al, be):
    """{N,X^lam} = -i D X^lam,   D = sum_beta w - sum_alpha w  (k_n = #bar - #unbar)"""
    return sum(j*j for j in be)-sum(j*j for j in al)

def remove(t, x):
    l = list(t); l.remove(x); return tuple(l)

def second_order(kind, next_):
    H4 = build_H4(kind, 3*next_, next_)
    Z4 = defaultdict(Fr)
    osc = {}
    for (al, be), (r, s) in H4.items():
        d = D(al, be)
        if al == be:
            assert s == 0
            Z4[al] += r
        else:
            assert d != 0, ("degree 4 resonance", al, be)
            osc[(al, be)] = (r, s, d)
    # Z6 = average of (1/2){V,F},  F = sum V_lam/(i D) X^lam
    # {G,F} = -i sum_c ( dG/dq_c dF/dqbar_c - dG/dqbar_c dF/dq_c )
    # contribution of (lam1 in V, lam2 in F), both contractions:
    byu = defaultdict(list); byb = defaultdict(list)
    for (al, be), (r, s, d) in osc.items():
        for c in set(al): byu[c].append((al, be, r, s, d, al.count(c)))
        for c in set(be): byb[c].append((al, be, r, s, d, be.count(c)))
    Z6 = defaultdict(Fr)
    mx = next_
    for c in set(byu) | set(byb):
        # dV/dq_c dF/dqbar_c
        for (a1, b1, r1, s1, d1, m1) in byu[c]:
            ra = remove(a1, c)
            if any(x > mx for x in ra+b1): continue
            for (a2, b2, r2, s2, d2, m2) in byb[c]:
                rb = remove(b2, c)
                if any(x > mx for x in a2+rb): continue
                al = tuple(sorted(ra+a2)); be = tuple(sorted(b1+rb))
                if al != be: continue
                assert (s1+s2) % 2 == 0
                f = Fr(2)**((s1+s2)//2)
                # (1/2)*(-i)*(1/(i d2)) = -(1/2)/d2
                Z6[al] += -Fr(1, 2)*r1*r2*m1*m2*f/d2
        # - dV/dqbar_c dF/dq_c
        for (a1, b1, r1, s1, d1, m1) in byb[c]:
            rb = remove(b1, c)
            if any(x > mx for x in a1+rb): continue
            for (a2, b2, r2, s2, d2, m2) in byu[c]:
                ra = remove(a2, c)
                if any(x > mx for x in ra+b2): continue
                al = tuple(sorted(a1+ra)); be = tuple(sorted(rb+b2))
                if al != be: continue
                assert (s1+s2) % 2 == 0
                f = Fr(2)**((s1+s2)//2)
                Z6[al] += +Fr(1, 2)*r1*r2*m1*m2*f/d2
    return Z4, Z6

def mean_u6(kind, next_):
    """average over the angles of (1/3) mean |u|^6"""
    lo = 0 if kind == 'N' else 1
    out = defaultdict(Fr)
    for al in cwr(range(lo, next_+1), 3):
        r, s = overlap(kind, al+al)
        assert s == 0
        out[al] += Fr(1, 3)*r*mult_orders(al)**2
    return out

# ---------------------------------------------------------------- the formulas of the notes
def add(d, key, v): d[tuple(sorted(key))] += v

def formula_319(next_):
    """(3.19) with bhat=1"""
    Z = defaultdict(Fr)
    for l in range(1, next_+1):
        for j in range(1, next_+1):
            if l != j:
                add(Z, (l, l, j), -Fr(1, 8)*(Fr(1, (j-l)**2)+Fr(1, (j+l)**2)))
    for j in range(1, next_+1):
        add(Z, (j, j, j), -Fr(1, 32)*Fr(1, j*j))
    return Z

def formula_N3(next_):
    """(N.3) without b_6"""
    Z = defaultdict(Fr)
    for j in range(1, next_+1):
        add(Z, (0, 0, j), -Fr(1, 2)*Fr(1, j*j))
        add(Z, (0, j, j), -Fr(1, 4)*Fr(1, j*j))
    return Z

# ---------------------------------------------------------------- route 2: the circle
def circle_kappa0(next_, sign, with0):
    """all terms of degree 6 of (1/2){P4,F1} on the circle whose folded index vanishes, evaluated at the
    even (sign=+1) / odd (sign=-1) points, split into k=0 and k != 0.
    P4 = (1/2) sum' u_a u_a' ubar_c ubar_c' ;   -Re sum_n conj(G_n) G^D_n   as in the proof of Lemma 3.12"""
    zk0 = defaultdict(Fr); zk1 = defaultdict(Fr)
    modes = [n for n in range(-next_, next_+1) if (with0 or n != 0)]
    # G_n: ordered pairs (a,a'), c ; n=a+a'-c, n not in {a,a'}
    trip = defaultdict(list)
    for a in modes:
        for a1 in modes:
            for c in modes:
                n = a+a1-c
                if n in (a, a1): continue
                trip[n].append((a, a1, c, n*n+c*c-a*a-a1*a1))
    def val(m):  # amplitude factor of the letter: u_0=q0, u_{+-j}=q_j/sqrt2 (even), odd: q_j/(sqrt2 i), -...
        return (1 if m > 0 else sign) if m != 0 else 1
    for n, L in trip.items():
        # group second factor by |.|
        idx = defaultdict(list)
        for (a, a1, c, d) in L:
            idx[None].append((a, a1, c, d))
        for (a, a1, c, d) in L:            # conj(G_n): ubar_a ubar_a1 u_c
            for (ta, ta1, tc, td) in L:    # G^D_n:      u_ta u_ta1 ubar_tc / td
                un = tuple(sorted((abs(c), abs(ta), abs(ta1))))
                ba = tuple(sorted((abs(tc), abs(a), abs(a1))))
                if un != ba: continue
                nz = sum(1 for x in un if x != 0)
                s = 1
                for x in (a, a1, c, ta, ta1, tc): s *= val(x)
                # each nonzero letter carries 1/sqrt2; (1/i)^3 * conj(1/i)^3 = 1
                v = -Fr(s, 2**nz)*Fr(1, td)
                k = defaultdict(int)
                for x in (a, a1, tc): k[x] += 1
                for x in (c, ta, ta1): k[x] -= 1
                if all(y == 0 for y in k.values()):
                    zk0[un] += v
                else:
                    zk1[un] += v
    return zk0, zk1

def clean(d): return {k: v for k, v in d.items() if v != 0}

if __name__ == '__main__':
    t0 = time.time()
    n = NEXT
    print("external modes up to", n)
    # ---- degree 4
    Z4N, Z6N = second_order('N', n)
    Z4D, Z6D = second_order('D', n)
    # Z4 = b m^2 - (b/4) sum I_j^2 - (b/2) I_0^2
    def z4_formula(lo):
        Z = defaultdict(Fr)
        for i in range(lo, n+1):
            for j in range(lo, n+1): add(Z, (i, j), Fr(1))
        for j in range(max(lo, 1), n+1): add(Z, (j, j), -Fr(1, 4))
        if lo == 0: add(Z, (0, 0), -Fr(1, 2))
        return Z
    print("degree 4, Neumann   = b m^2 - b/4 sum I_j^2 - b/2 I_0^2 :", clean(Z4N) == clean(z4_formula(0)))
    print("degree 4, Dirichlet = b m^2 - b/4 sum I_j^2             :", clean(Z4D) == clean(z4_formula(1)))
    # ---- degree 6, circle
    k0e, k1e = circle_kappa0(n, +1, True)
    k0o, k1o = circle_kappa0(n, -1, False)
    F319 = formula_319(n); FN3 = formula_N3(n)
    S = defaultdict(Fr)
    for d in (F319, FN3):
        for k, v in d.items(): S[k] += v
    print("degree 6, circle, k=0, odd points  = (3.19)        :", clean(k0o) == clean(F319))
    print("degree 6, circle, k=0, even points = (3.19)+(N.3)  :", clean(k0e) == clean(S))
    # terms with kappa=0, k != 0
    ks = clean(k1e); kso = clean(k1o)
    print("kappa=0, k!=0: number of terms (even):", len(ks), " contain the mode 0:", sum(1 for k in ks if 0 in k))
    print("kappa=0, k!=0: odd = -even          :", {k: -v for k, v in ks.items()} == kso)
    print("their supports are {a,l,a+l}        :", all(k[0]+k[1] == k[2] for k in ks))
    print("   list:", {k: str(v) for k, v in sorted(ks.items())})
    # ---- comparison of the two routes
    T = defaultdict(Fr)
    for d in (F319, FN3, ks):
        for k, v in d.items(): T[k] += v
    print("route 1 (overlap integrals), Neumann   = (3.19)+(N.3)+[kappa=0,k!=0]:", clean(Z6N) == clean(T))
    T = defaultdict(Fr)
    for d in (F319, kso):
        for k, v in d.items(): T[k] += v
    print("route 1 (overlap integrals), Dirichlet = (3.19)      +[kappa=0,k!=0]:", clean(Z6D) == clean(T))
    # ---- |u|^6 term with f2:  f2*( 2 m^3 - 3 m sum_n |u_n|^4 + (4/3) sum_n |u_n|^6 ) + mirrored
    U = mean_u6('N', n)
    W = defaultdict(Fr)
    R = range(0, n+1)
    for i in R:
        for j in R:
            for l in R: add(W, (i, j, l), Fr(2))
    for i in R:
        for j in R:
            c = Fr(1) if j == 0 else Fr(1, 2)
            add(W, (i, j, j), -3*c)
    for j in R:
        add(W, (j, j, j), Fr(4, 3)*(1 if j == 0 else Fr(1, 4)))
    diff = {k: U[k]-W[k] for k in set(U) | set(W) if U[k] != W[k]}
    print("|u|^6, Neumann: average - f2(2m^3-3m sum|u_n|^4+4/3 sum|u_n|^6) =", {k: str(v) for k, v in sorted(diff.items())})
    print("   no term with the mode 0:", all(0 not in k for k in diff), "; b_6 = 4/3 f2, coefficient of I_0^3 in the average:", U[(0, 0, 0)])
    print("time %.1fs" % (time.time()-t0))
