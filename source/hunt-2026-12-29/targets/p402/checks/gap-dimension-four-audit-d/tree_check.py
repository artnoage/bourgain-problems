#!/usr/bin/env python3
"""Executable model, by an auditor, of Section 6 of NOTE-GAP-DIMENSION-FOUR.md (the decision tree).

Written from the text only.  A pattern says for every time 0<=i<=5N0 whether i is 0-free, 1-free (and, for Case 2,
w_S-free).  Every pattern satisfies 0-free => 1-free => S-free, as in a class that is not small (6.2, Case 2).
The program runs the tree for BOTH truth values of every statement a, b, c, a-, b-, d, a~, b~.  At every leaf it checks
 * the window is legal (0<=u<v<=4N0, v-u>=N0/2, K_*<=K'<=3K_*),
 * the splitting named in the text exists (3.6), and the ranges of ALL functions used in this branch are compatible with it,
 * every hypothesis on indices of every lemma that is used for the contradiction in this leaf
   (Lemmas 4.2(R)/(L), 5.2, 5.4, 5.4', 5.7(b), 5.9, 5.10, 5.11(a)/(b), Propositions 5.5(c), 5.8, 6.1, 6.2, (6.2)).
Times are exact integers and patterns are run-length coded, so the TRUE lengths (K_S=10^7 kK, N0=10^4 kK_S) are used too.

usage:  tree_check.py N SEED          N patterns for each of 16 choices of the lengths
        tree_check.py --mutants N     negative controls: a deliberately wrong constant must be detected
        tree_check.py --props N       Propositions 6.1 and 6.2 alone, for all z and g allowed by their hypotheses
"""
import bisect, collections, math, random, sys
from multiprocessing import Pool

INF = float('inf')


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


class Lengths:
    def __init__(s, k, K8, K, K3, K4, KS, N0):
        s.k, s.K8, s.K, s.K3, s.K4, s.KS, s.N0 = k, K8, K, K3, K4, KS, N0
        need(K % 4 == 0 and KS % 4 == 0, "divisibility")


def true_lengths(k, K8):
    K = 1000 * K8
    K3 = 100 * k * K
    K4 = 100 * K3
    KS = 1000 * K4
    assert KS == 10**7 * k * K
    return Lengths(k, K8, K, K3, K4, KS, 10**4 * k * KS)


def small_lengths(k, K8=1, tight=False):
    """lengths that are as small as the inequalities used in the text allow (tight: almost no reserve)"""
    K = 8 * K8
    K3 = (36 * k - 18 + 40) * K
    K4 = 3 * K3 + 2 * K if tight else 5 * K3
    KS = 8 * K4 if tight else 20 * K4
    N0 = (36 * k - 18 + 40 + 3) * KS + (0 if tight else KS)
    return Lengths(k, K8, K, K3, K4, KS, N0)


class Runs:
    """a set of integers as a sorted list of disjoint closed intervals"""
    def __init__(s, iv):
        iv = sorted((a, b) for a, b in iv if a <= b)
        out = []
        for a, b in iv:
            if out and a <= out[-1][1] + 1:
                out[-1][1] = max(out[-1][1], b)
            else:
                out.append([a, b])
        s.iv = [tuple(x) for x in out]
        s.A = [a for a, _ in s.iv]

    def has(s, i):
        j = bisect.bisect_right(s.A, i) - 1
        return j >= 0 and s.iv[j][1] >= i

    def first(s, i):
        j = bisect.bisect_right(s.A, i) - 1
        if j >= 0 and s.iv[j][1] >= i:
            return i
        return s.iv[j + 1][0] if j + 1 < len(s.iv) else None

    def last(s, i):
        j = bisect.bisect_right(s.A, i) - 1
        if j < 0:
            return None
        return min(i, s.iv[j][1])

    def within(s, a, b):
        out = []
        j = max(bisect.bisect_right(s.A, a) - 1, 0)
        while j < len(s.iv) and s.iv[j][0] <= b:
            x, y = max(a, s.iv[j][0]), min(b, s.iv[j][1])
            if x <= y:
                out.append((x, y))
            j += 1
        return out


class Tree:
    def __init__(s, L, F0, F1, FS, rng, stats, slack, mut):
        s.L, s.F0, s.F1, s.FS, s.rng, s.stats, s.slack, s.mut = L, F0, F1, FS, rng, stats, slack, mut
        s.T = 5 * L.N0

    def ge(s, a, b, name, unit):
        """need a>=b, and record the smallest reserve in the given unit"""
        d = (a - b) / unit if a != INF else INF
        if d < s.slack.get(name, (INF,))[0]:
            s.slack[name] = (d, a - b)
        need(a >= b, f"{name} ({a} < {b})")

    # ---------------------------------------------------------------- basic notions
    def pure1(s, a, b):
        need(0 <= a and b <= s.T, f"times {a},{b} outside [0,5N0]")
        f = s.F1.first(a)
        return f is None or f > b

    def pure0(s, a, b):
        need(0 <= a and b <= s.T, f"times {a},{b} outside [0,5N0]")
        f = s.F0.first(a)
        return f is None or f > b

    def gap_with(s, i):
        need(not s.F1.has(i), f"gap_with({i}): time is free")
        a = s.F1.last(i)
        need(a is not None, f"gap_with({i}): no 1-free time before")
        o = s.F1.first(i)
        return (a, INF if o is None else o)

    # ---------------------------------------------------------------- windows and splittings
    def window(s, u, v, Ks, zone, funcs, name):
        """funcs: list of (name, a, b), range (a,b].  All intervals I_h of the splitting lie in the zone (zl,zr]."""
        L = s.L
        need(0 <= u < v, f"{name}: 0<=u<v")
        s.ge(4 * L.N0, v, "window: v<=4N0", L.N0)
        s.ge(2 * (v - u), L.N0, "window: v-u>=N0/2", L.N0)
        Kp = L.N0 - (v - u)
        s.ge(Kp, Ks, "window: K'>=K_*", Ks)
        s.ge(3 * Ks, Kp, "window: K'<=3K_*", Ks)
        zl, zr = zone
        I, left = [], zl
        for h in range(L.k):
            I.append((left, left + 6 * Kp))
            left += 12 * Kp
        s.ge(zr, I[-1][1], "splitting: k intervals fit into the zone", Ks)
        s.ge(I[0][0], u + 6 * Kp, "splitting: (3.6) on the left", Ks)
        s.ge(v, zr + 6 * Kp, "splitting: (3.6) on the right", Ks)
        sets = [(-INF, u)] + I + [(v, INF)]
        lens = [2 * L.K] + ([2 * L.KS] if Ks == L.KS else [])
        for (a, b), (c, d) in zip(sets, sets[1:]):
            for ln in lens:
                need(c - b >= ln, f"{name}: basic functions of length {ln} not compatible")
        for nm, a, b in funcs:
            need(a < b, "empty range")
            m = sum(1 for (c, d) in sets if max(a, c) < min(b, d))
            need(m <= 1, f"compatibility: {name}: function {nm} with range ({a},{b}]")
            # the text claims more: these ranges do not meet the zone of the splitting at all
            need(not (max(a, zl) < min(b, zr)), f"compatibility: {name}: range of {nm} meets the zone")
            if b <= zl:
                s.ge(zl, b, "ranges on the left of the zone", Ks)
            else:
                s.ge(a, zr, "ranges on the right of the zone", Ks)
        return Kp

    # ---------------------------------------------------------------- index hypotheses of the lemmas of Sections 4 and 5
    def lemma52(s, u, v):
        need(not s.F1.has(u) and not s.F1.has(v), "Lemma 5.2: ends not pure")

    def lemma510(s, u, v, F):
        need(F.has(u) != F.has(v), "Lemma 5.10: one end free, one pure")

    def prop55(s, u, v, Ks, F):
        fu, fv = F.has(u), F.has(v)
        need(fu or fv, "Prop 5.5: at least one end free")
        uo, vo = u, v
        if not fv:
            c = F.last(v)
            need(c is not None and u < c < v, "Lemma 5.4: c exists")
            s.ge(4 * (c - u), Ks, "Lemma 5.4: c-u>=K_*/4", Ks)
            s.ge(4 * (v - c), Ks, "Lemma 5.4: v-c>=K_*/4", Ks)
            vo = c
        if not fu:
            c = F.first(u)
            need(c is not None and u < c < v, "Lemma 5.4': c' exists")
            s.ge(4 * (c - u), Ks, "Lemma 5.4': c'-u>=K_*/4", Ks)
            s.ge(4 * (v - c), Ks, "Lemma 5.4': v-c'>=K_*/4", Ks)
            uo = c
        return uo, vo

    def prop58(s, u, v, Ks, K8, F):
        uo, vo = s.prop55(u, v, Ks, F)
        return uo + K8, vo - K8

    def in_I(s, I, i, what, F, unit):
        need(F.has(i), f"{what}: {i} not free")
        s.ge(i, I[0], what + ": time>=left end of I", unit)
        s.ge(I[1], i, what + ": time<=right end of I", unit)

    def left_known_N(s, i, u, v, Ks, K8, F):
        uo, vo = s.prop55(u, v, Ks, F)
        s.ge(i, uo + K8, "Prop 5.5(c): i>=u°+K_8", K8)
        s.ge(v, i, "Prop 5.5(c): i<=v", K8)

    def right_known_N(s, i, u, v, Ks, K8, F):
        uo, vo = s.prop55(u, v, Ks, F)
        s.ge(i, u, "Prop 5.5(c): i>=u", K8)
        s.ge(vo - K8, i, "Prop 5.5(c): i<=v°-K_8", K8)

    def lemma42R(s, i, left_times, right_pure1):
        """level w0: free time i; the left data use objects at the times left_times (<=i); the right datum is the line of
        the 1-pure time right_pure1 (>=i+1); all times i+1..right_pure1 must be 0-pure"""
        need(0 <= i < s.T, "Lemma 4.2(R): 0<=i<5N0")
        need(s.F0.has(i), "Lemma 4.2(R): i is 0-free")
        for t in left_times:
            need(0 <= t <= i, "Lemma 4.2(R): left datum is a function of the left letters")
        need(right_pure1 >= i + 1, "Lemma 4.2(R): right datum is a function of the right letters")
        need(not s.F1.has(right_pure1), "Lemma 4.2(R): right time 1-pure")
        need(s.pure0(i + 1, right_pure1), "Lemma 4.2(R): times i+1.. are 0-pure")

    def lemma42L(s, i, right_times, left_pure1):
        need(1 <= i < s.T, "Lemma 4.2(L): 1<=i<5N0")
        need(s.F0.has(i), "Lemma 4.2(L): i is 0-free")
        for t in right_times:
            need(i <= t <= s.T, "Lemma 4.2(L): right datum is a function of the right letters")
        need(left_pure1 <= i - 1, "Lemma 4.2(L): left datum is a function of the left letters")
        need(not s.F1.has(left_pure1), "Lemma 4.2(L): left time 1-pure")
        need(s.pure0(left_pure1, i - 1), "Lemma 4.2(L): times ..i-1 are 0-pure")

    def lemma511a(s, v, j, K8, F):
        need(F.has(v), "Lemma 5.11(a): v free")
        need(v <= j and not F.has(j), "Lemma 5.11(a): j>=v pure")
        s.ge(v + 4 * K8, j, "Lemma 5.11(a): j<=v+4K_8", K8)

    def lemma511b(s, u, j, K8, F):
        need(F.has(u), "Lemma 5.11(b): u free")
        need(0 <= j <= u and not F.has(j), "Lemma 5.11(b): j<=u pure")
        s.ge(j, u - 4 * K8, "Lemma 5.11(b): j>=u-4K_8", K8)

    def leaf(s, name):
        s.stats[name] += 1

    # ---------------------------------------------------------------- Proposition 6.1
    def runs_ok(s, J, side):
        """(B): choose a random v in J with (v-K/4,v] pure, or (B-): a random u in J with [u,u+K/4) pure.  None if impossible"""
        L, q = s.L, s.L.K // 4
        lo, hi = J
        cand = []
        i = lo
        while i <= hi:
            if s.F1.has(i):
                j = bisect.bisect_right(s.F1.A, i) - 1
                i = s.F1.iv[j][1] + 1
                continue
            a = s.F1.last(i)
            o = s.F1.first(i)
            a = -1 if a is None else a          # pure times a+1..o-1
            o = s.T + 1 if o is None else o
            if side == 'v':
                x, y = max(lo, a + q), min(hi, o - 1)
            else:
                x, y = max(lo, a + 1), min(hi, o - q)
            if x <= y:
                cand.append((x, y))
            i = o
        if not cand:
            return None
        x, y = s.rng.choice(cand)
        return s.rng.choice([x, y, s.rng.randint(x, y)])

    def prop61(s, z, g, funcs, tag):
        """returns (v, g_c, [..,b], [..,b,c]) if the branch (B) with b and c true survives, else None"""
        L = s.L
        al, om = g
        need(s.F1.has(z), f"Prop 6.1 hypothesis: z free")
        s.ge(3 * L.N0, z, "Prop 6.1 hypothesis: z<=3N0", L.N0)
        need(s.F1.has(al), "Prop 6.1 hypothesis: alpha free")
        s.ge(al, z, "Prop 6.1 hypothesis: alpha>=z", L.K8)
        s.ge(z + 3 * L.K8, al, "Prop 6.1 hypothesis: alpha<=z+3K_8", L.K8)
        s.ge(om - al, L.K3, "Prop 6.1 hypothesis: |g|>=K_3", L.K3)
        need(s.pure1(al + 1, min(om - 1, s.T)) and (om == INF or s.F1.has(om)), "Prop 6.1 hypothesis: g is a gap")
        for nm, a, b in funcs:
            s.ge(al + 19 * L.K, b, "Prop 6.1 hypothesis: earlier ranges in (-inf,alpha+19K]", L.K)
        zp = al + s.mut.get('zplus', 1) * L.K8
        J = (z + L.N0 - 2 * L.K + s.mut.get('Jshift', 0) * L.K, z + L.N0 - L.K + s.mut.get('Jshift', 0) * L.K)
        zone = (al + 20 * L.K, al + L.K3 - 20 * L.K)
        fr = s.F1.within(*J)
        lo = fr[0][0] if fr else None
        hi = fr[-1][1] if fr else None
        A = bool(fr) and 2 * (hi - lo) >= L.K
        v = s.runs_ok(J, 'v')
        need(A or v is not None, "Prop 6.1: (A) or (B)")
        if A:                                                    # (A)
            v1, v0 = lo, hi
            need(om <= v1, "Prop 6.1(A): omega_g<=v1")
            fa = funcs + [("a" + tag, om - 1 - L.K, v1 + L.K)]
            s.window(z, v0, L.K, zone, fa, tag + "(A) a wrong")
            I = s.prop58(z, v0, L.K, L.K8, s.F1)
            s.in_I(I, om, "(A) omega_g in I", s.F1, L.K8)
            s.in_I(I, v1, "(A) v1 in I", s.F1, L.K8)
            need(not s.F1.has(om - 1) and om - 1 > al, "(A): gap line at omega_g-1")
            s.leaf(tag + "(A) a wrong")
            s.window(zp, v1, L.K, zone, fa, tag + "(A) a true")
            s.lemma510(zp, v1, s.F1)
            need(al < zp < om, "z+ in g")
            s.leaf(tag + "(A) a true")
            if v is None or s.rng.random() < .5:
                return None                                      # finished; otherwise test (B) as well
        # (B)
        need(J[0] <= v <= J[1] and s.pure1(v - L.K // 4 + 1, v), "Prop 6.1(B): v")
        gc = s.gap_with(v)
        ic = gc[0]
        s.ge(4 * (v - ic), L.K, "Prop 6.1(B): v-i_c>=K/4", L.K)
        if gc == g:                                              # (B0)
            s.window(zp, v, L.K, zone, funcs, tag + "(B0)")
            s.lemma52(zp, v)
            need(al < zp < om and al < v < om, "(B0): both ends in g")
            s.leaf(tag + "(B0)")
            return None
        need(ic >= om, "Prop 6.1(B): i_c>=omega_g")
        rb = (om - 1 - L.K, ic + 1 + L.K)
        need(om - 1 <= ic + 1 <= s.T, "interval of b")
        fb = funcs + [("b" + tag,) + rb]
        s.window(zp, v, L.K, zone, fb, tag + "(B1)")             # b wrong
        s.lemma52(zp, v)
        s.leaf(tag + "(B1) b wrong")
        i0 = s.F0.last(ic)                                       # b true
        if s.mut.get('i0first'):
            i0 = s.F0.first(om)
            i0 = i0 if i0 is not None and i0 <= ic else None
        if i0 is None or i0 < om:                                # (6.2): the class is small
            need(s.pure0(om - 1, ic + 1), "(6.2): all times omega-1..alpha'+1 are 0-pure")
            s.window(zp, v, L.K, zone, fb, tag + " small after b")
            s.leaf(tag + " small by (6.2) after b")
            return None
        s.window(z, v, L.K, zone, fb, tag + "(B2)")
        s.B2(z, v, g, gc, i0)
        fc = fb + [("c" + tag,) + rb]
        s.window(z, v, L.K, zone, fc, tag + "(B3)")              # c wrong
        I = s.prop58(z, v, L.K, L.K8, s.F1)
        if om <= ic - L.K8:
            s.in_I(I, om, "(B3) omega_g in I", s.F1, L.K8)
            need(I == (z + L.K8, ic - L.K8), "I in (B3)")
            s.leaf(tag + "(B3) c wrong")
        else:
            s.leaf(tag + "(B3) c void (never wrong)")
        return v, gc, fb, fc

    def B2(s, z, v, g, gc, i0):
        """window (z,v) not good, b true  =>  t_g in N^perp up to w^{1/16}"""
        L = s.L
        al, om = g
        ic = gc[0]
        need(om <= i0 <= ic, "(B2): omega_g<=i_0<=i_c")
        uo, vo = s.prop55(z, v, L.K, s.F1)
        need(uo == z and vo == ic, "u°,v° in (B2)")
        s.left_known_N(i0, z, v, L.K, L.K8, s.F1)
        s.ge(4 * (v - i0), L.K, "(B2): v-i_0>=K/4 for the transport of the chords", L.K)
        s.lemma42R(i0, [om - 1], ic + 1)

    # ---------------------------------------------------------------- Proposition 6.2
    def prop62(s, z, g, funcs, tag):
        L = s.L
        al, om = g
        need(s.F1.has(z), "Prop 6.2 hypothesis: z free")
        s.ge(z, L.N0, "Prop 6.2 hypothesis: z>=N0", L.N0)
        s.ge(4 * L.N0, z, "Prop 6.2 hypothesis: z<=4N0", L.N0)
        need(om != INF and s.F1.has(om), "Prop 6.2 hypothesis: omega_g free")
        s.ge(z, om, "Prop 6.2 hypothesis: omega_g<=z", L.K8)
        s.ge(om, z - 3 * L.K8, "Prop 6.2 hypothesis: omega_g>=z-3K_8", L.K8)
        s.ge(om - al, L.K3, "Prop 6.2 hypothesis: |g|>=K_3", L.K3)
        need(s.F1.has(al) and s.pure1(al + 1, om - 1), "Prop 6.2 hypothesis: g is a gap")
        for nm, a, b in funcs:
            s.ge(a, om - 19 * L.K, "Prop 6.2 hypothesis: earlier ranges in (omega_g-19K,inf)", L.K)
        zm = om - L.K8
        J = (z - L.N0 + L.K, z - L.N0 + 2 * L.K)
        s.ge(J[0], 0, "Prop 6.2: J^->=0", L.K)
        zone = (om - L.K3 + 20 * L.K, om - 20 * L.K)
        fr = s.F1.within(*J)
        lo = fr[0][0] if fr else None
        hi = fr[-1][1] if fr else None
        A = bool(fr) and 2 * (hi - lo) >= L.K
        u = s.runs_ok(J, 'u')
        need(A or u is not None, "Prop 6.2: (A-) or (B-)")
        if A:                                                    # (A-)
            u0, u1 = lo, hi
            need(u1 <= al, "Prop 6.2(A-): u1<=alpha")
            fa = funcs + [("a-" + tag, u1 - L.K, al + 1 + L.K)]
            s.window(u0, z, L.K, zone, fa, tag + "(A-) a- wrong")
            I = s.prop58(u0, z, L.K, L.K8, s.F1)
            s.in_I(I, u1, "(A-) u1 in I", s.F1, L.K8)
            s.in_I(I, al, "(A-) alpha in I", s.F1, L.K8)
            need(not s.F1.has(al + 1) and al + 1 < om, "(A-): gap line at alpha+1")
            s.leaf(tag + "(A-) a- wrong")
            s.window(u1, zm, L.K, zone, fa, tag + "(A-) a- true")
            s.lemma510(u1, zm, s.F1)
            need(al < zm < om, "z- in g")
            s.leaf(tag + "(A-) a- true")
            if u is None or s.rng.random() < .5:
                return None
        need(J[0] <= u <= J[1] and s.pure1(u, u + L.K // 4 - 1), "Prop 6.2(B-): u")
        oc = s.F1.first(u)
        need(oc is not None and oc <= om, "Prop 6.2(B-): omega_c<=omega_g")
        s.ge(4 * (oc - u), L.K, "Prop 6.2(B-): omega_c-u>=K/4", L.K)
        if oc == om:
            s.window(u, zm, L.K, zone, funcs, tag + "(B0-)")
            s.lemma52(u, zm)
            need(al < u < om and al < zm < om, "(B0-): both ends in g")
            s.leaf(tag + "(B0-)")
            return None
        need(oc <= al, "Prop 6.2(B-): omega_c<=alpha")
        fb = funcs + [("b-" + tag, oc - 1 - L.K, al + 1 + L.K)]
        need(0 <= oc - 1 <= al + 1, "interval of b-")
        s.window(u, zm, L.K, zone, fb, tag + "(B1-)")
        s.lemma52(u, zm)
        s.leaf(tag + "(B1-) b- wrong")
        i0 = s.F0.first(oc)
        if i0 is None or i0 > al:
            need(s.pure0(oc - 1, al + 1), "(6.2)-: all times are 0-pure")
            s.window(u, zm, L.K, zone, fb, tag + " small after b-")
            s.leaf(tag + " small by (6.2) after b-")
            return None
        s.window(u, z, L.K, zone, fb, tag + "(B2-)")
        uo, vo = s.prop55(u, z, L.K, s.F1)
        need(uo == oc and vo == z, "u°,v° in (B2-)")
        s.right_known_N(i0, u, z, L.K, L.K8, s.F1)
        s.ge(4 * (i0 - u), L.K, "(B2-): i_0-u>=K/4 for the transport of the chords", L.K)
        s.lemma42L(i0, [al + 1], oc - 1)
        if s.F1.last(u) is None:
            s.stats[tag + "   [(B2-) with u before the first 1-free time: no gap contains u]"] += 1
        return u, fb

    # ---------------------------------------------------------------- the tree
    def run(s):
        L, F1, F0 = s.L, s.F1, s.F0
        N0, K = L.N0, L.K
        f = F1.first(0)
        if f is None or f > N0:                                  # Case 1
            u, v = 0, N0 - 2 * K
            half = (L.K3 - 40 * K) // 2
            s.window(u, v, K, (v // 2 - half, v // 2 + half), [], "Case 1")
            s.lemma52(u, v)
            need(s.pure1(0, N0), "Case 1: one interval of pure times")
            s.leaf("Case 1")
            return
        big = None
        i = N0
        cand = []
        while i <= 2 * N0:
            if F1.has(i):
                j = bisect.bisect_right(F1.A, i) - 1
                i = F1.iv[j][1] + 1
                continue
            g = s.gap_with(i)
            if g[1] - g[0] >= L.K4:
                cand.append(g)
            i = g[1]
        if not cand:
            return s.case2()
        big = s.rng.choice(cand)                                 # the text does not say which long gap is taken
        j = big
        z, t = j
        need(z < 2 * N0 and t > N0, "Case 3: z<2N0, t>N0")
        res = s.prop61(z, j, [], "3")
        if res is None:
            return
        v, gc, fb, fc = res
        ic, oc = gc
        need(t < INF and ic >= t, "Case 3: t<inf, i_c>=t")
        need(fc[0][1] == t - 1 - K and fc[1][2] == ic + 1 + K, "ranges of b,c")
        if ic <= t + s.mut.get('case31', 3) * L.K8:              # Case 3.1
            zp = F0.last(ic)
            need(zp is not None and zp >= t, "Case 3.1: z' exists")
            need(F1.has(zp) and N0 < t <= zp <= ic < v <= 3 * N0, "Case 3.1: order of the times")
            r = s.prop62(zp, j, fc, "3.1")
            if r is None:
                return
            u, fbm = r
            s.window(u, zp, K, (t - L.K3 + 20 * K, t - 20 * K), fbm, "3.1 final")
            s.lemma511a(zp, ic + 1, L.K8, F1)
            s.lemma42R(zp, [t - 1], ic + 1)
            s.leaf("3.1 final (u,z')")
            return
        # Case 3.2
        s.ge(ic - L.K8, t, "Case 3.2: t<=i_c-K_8", L.K8)
        fr = F1.within(ic - 2 * L.K8, ic - L.K8)
        if fr:                                                   # (x1)
            x = 1
            a, b = s.rng.choice(fr)
            i1 = s.rng.choice([a, b, s.rng.randint(a, b)])
            need(t <= i1 <= ic - L.K8, "(x1): i belongs to (6.3)")
        else:                                                    # (x2)
            x = 2
            i1, i5 = s.gap_with(ic - 2 * L.K8)
            need(t <= i1 < ic - 2 * L.K8 and ic - L.K8 < i5 <= ic, "(x2): g_a")
            need(F1.has(i1) and i1 <= ic - L.K8, "(x2): i_1 belongs to (6.3)")
            need(i5 >= i1 + 2, "Lemma 5.7(b): i^+>=i+2")
            i0r = F0.first(i5)
            if i0r is None or i0r > ic:
                need(s.pure0(i5 - 1, ic + 1), "(6.2) in (x2)")
                s.window(z, v, K, (z + 20 * K, z + L.K3 - 20 * K), fc, "x2 small")
                s.leaf("3.2 x2 small by (6.2)")
                return
        if oc - ic >= L.K3 * s.mut.get('gc', 1):                 # Case 3.2.1
            zt = i1 if x == 1 else F0.first(i5)
            need(F1.has(zt) and zt <= ic <= 3 * N0, "3.2.1: z~")
            s.ge(zt, ic - 3 * L.K8, "3.2.1: z~>=i_c-3K_8", L.K8)
            tag = f"3.2.1x{x}"
            r = s.prop61(zt, gc, fc, tag)
            if r is None:
                return
            vt, gct, fbt, _ = r
            s.window(zt, vt, K, (ic + 20 * K, ic + L.K3 - 20 * K), fbt, tag + " final")
            s.B2(zt, vt, gc, gct, F0.last(gct[0]))
            if x == 1:
                need(F1.has(zt), "Lemma 5.9: u=z~ free")
            else:
                need(i1 < i5 - 1 < i5, "(x2): i_5-1 in g_a")
                s.lemma511b(zt, i5 - 1, L.K8, F1)
                s.lemma42L(zt, [ic + 1], i5 - 1)
            s.leaf(tag + " final (z~,v~)")
            return
        # Case 3.2.2
        need(oc < INF and v < oc < v + L.K3, "3.2.2: v<omega_c<v+K_3")
        zs = oc - N0 + 3 * K
        need(z + K <= zs <= z + 2 * K + L.K3, "3.2.2: z+K<=z#<=z+2K+K_3")
        need(z < zs, "3.2.2: z# in j")
        s.ge(t - 1, zs + 2 * L.K3, "3.2.2: z#+2K_3 in j", L.K3)
        Kp = s.window(zs, oc, K, (zs + 20 * K, zs + L.K3 - 20 * K), fc, "3.2.2")
        need(Kp == 3 * K, "3.2.2: K'=3K")
        I = s.prop58(zs, oc, K, L.K8, F1)
        need(I == (t + L.K8, oc - L.K8), "3.2.2: I")
        s.in_I(I, ic, "3.2.2: i_c in I", F1, L.K8)
        if x == 1:
            s.in_I(I, i1, "3.2.2: i in I", F1, L.K8)
        else:
            s.in_I(I, i5, "3.2.2: i_5 in I", F1, L.K8)
            i0 = F0.last(ic)
            need(i5 <= i0 <= ic, "3.2.2: i_0")
            s.lemma42R(i0, [i5, i5 - 1], ic + 1)
        s.leaf(f"3.2.2x{x} (z#,omega_c)")

    def case2(s):
        L = s.L
        N0, KS, K4 = L.N0, L.KS, L.K4
        FS = s.FS
        half = (36 * L.k - 18) * KS // 2 + 1
        mid = (N0 - 2 * KS) // 2
        s.window(0, N0 - 2 * KS, KS, (mid - half, mid + half), [], "Case 2 small after the functions 'w_S-free'")
        u0 = FS.first(N0)
        u1 = FS.first(u0 + KS // 2)
        v0 = FS.last(u0 + N0 - KS)
        v1 = FS.last(v0 - KS // 2)
        need(N0 <= u0 < u1 < v1 < v0 <= 2 * N0, "Case 2: order of the times")
        D, prev = [], None
        for a, b in FS.within(u1, v1):
            if prev is not None:
                s.ge(K4, a - prev, "Case 2: consecutive w_S-free times", K4)
                D.append(("d", prev - KS, a + KS))
            if b > a:
                D += [("d", a - KS, a + 1 + KS), ("d", b - 1 - KS, b + KS)]
            prev = b
        for nm, a, b in D:
            s.ge(3 * KS, b - a, "Case 2: length of the ranges of d <= 3K_S", KS)
        zone = (u1 + 20 * KS, v1 - 20 * KS)
        for (u, v, nm) in ((u0, v0, "Case 2 (u0,v0)"), (u1, v1, "Case 2 (u1,v1)")):
            Kp = s.window(u, v, KS, zone, [], nm)
            sets = [(-INF, u), (v, INF)] + [(zone[0] + 12 * Kp * h, zone[0] + 12 * Kp * h + 6 * Kp) for h in range(L.k)]
            for d in D[:60] + D[-60:]:
                need(sum(1 for (c, e) in sets if max(d[1], c) < min(d[2], e)) <= 1, "compatibility: Case 2: d")
        I = s.prop58(u0, v0, KS, K4, FS)
        s.in_I(I, u1, "Case 2: u1 in I", FS, K4)
        s.in_I(I, v1, "Case 2: v1 in I", FS, K4)
        s.leaf("Case 2 some d wrong (u0,v0)")
        need(FS.has(u1) and FS.has(v1), "Case 2: Lemma 5.9")
        s.leaf("Case 2 all d true (u1,v1)")


# -------------------------------------------------------------------- random patterns
def rnd_len(rng, top):
    return max(1, int(math.exp(rng.uniform(0, math.log(top)))))


def random_pattern(rng, L, kind):
    """returns (F0,F1,FS); the structures are put near the times that the tree looks at, often exactly at the thresholds"""
    N0, K, K8, K3, K4, KS = L.N0, L.K, L.K8, L.K3, L.K4, L.KS
    T = 5 * N0
    free = []
    e = lambda: rng.choice([-1, 0, 0, 0, 1])

    def cluster(c, width, m):
        for _ in range(m):
            a = c + rng.randint(-width, width)
            free.append((a, a + (0 if rng.random() < .6 else rng.randint(0, max(1, width // 3)))))

    if kind == "dense":
        i, n = 0, 0
        st = rng.random() < .5
        top = rng.choice([K, K3, K4, KS, N0])
        while i <= T and n < 400:
            ln = rnd_len(rng, top)
            if st:
                free.append((i, i + ln - 1))
            i += ln
            st = not st
            n += 1
    elif kind == "case2":
        i = 0
        while i <= T:
            ln = rng.randint(1, max(1, N0 // 4))
            free.append((i, i + ln - 1))
            i += ln + rng.choice([K4 - 2, K4 - 1 - 1, rng.randint(1, K4 - 2)])     # |gap|=pure times+1 <= K4-1
    else:
        z = rng.choice([0, rng.randint(0, 2 * N0 - 2), 2 * N0 - 2, rng.randint(0, 10 * K)])
        tl = rng.choice([K4, K4 + rng.randint(0, K4), rng.randint(K4, N0), N0 - rng.randint(0, 3 * K), N0 - 2 * K + e(), rnd_len(rng, N0) + K4])
        t = max(z + tl, N0 + 1)
        free += [(z, z), (t, t)]
        if z > 0 and rng.random() < .7:
            cluster(max(0, z - rng.randint(0, K3)), K3, rng.randint(0, 4))
        if rng.random() < .8:
            free.append((rng.randint(0, N0),) * 2)
        J = (z + N0 - 2 * K, z + N0 - K)
        v = rng.randint(*J)
        mode = rng.randint(0, 7)
        if mode == 0:
            cluster((J[0] + J[1]) // 2, K, rng.randint(1, 8))
        if mode == 1:
            free += [(J[0] + rng.randint(0, 2),) * 2, (J[0] + K // 2 + e(),) * 2]
        if mode >= 2:
            ic = rng.choice([t, t + rng.randint(0, 3 * K8), t + 3 * K8, t + 3 * K8 + 1, t + rng.randint(3 * K8, 6 * K8 + 3), t + rng.randint(0, K3),
                             v - K // 4 + e(), v - K // 2 - rng.randint(0, K3), v - K3 - rng.randint(0, K3), v - K3 + K // 4])
            if ic >= t:
                free.append((ic, ic))
                if rng.random() < .5:
                    free.append((ic - rng.choice([K8, 2 * K8, rng.randint(K8, 2 * K8)]),) * 2)
                if rng.random() < .5:
                    a = ic - rng.choice([K8 - 1, 0, rng.randint(0, K8)])
                    free.append((a, ic if rng.random() < .3 else a))
                if rng.random() < .6:
                    free.append((ic - 2 * K8 - rng.choice([1, 2, rng.randint(1, 3 * K3)]),) * 2)
                oc = ic + rng.choice([K // 4 + rng.randint(1, K), K3 - 1, K3, K3 + 1, K3 + rng.randint(0, K3), rng.randint(K3, 2 * N0), 6 * N0])
                oc = max(oc, v + rng.choice([1, 1, rng.randint(1, K)]))
                free.append((oc, oc))
                zt = rng.choice([ic - 2 * K8, ic - K8, ic, rng.randint(max(0, ic - 2 * K8), ic)])
                cluster(zt + N0 - 3 * K // 2, K, rng.randint(0, 6))
                cluster(zt + N0 - 3 * K, 2 * K, rng.randint(0, 3))
                if rng.random() < .3:
                    free += [(zt + N0 - 2 * K,) * 2, (zt + N0 - 3 * K // 2 + e(),) * 2]
            if rng.random() < .5:
                cluster(t, 4 * K8 + 2, rng.randint(0, 4))
            if rng.random() < .5:
                zz = t + rng.randint(0, 3 * K8)
                cluster(zz - N0 + 3 * K // 2, K, rng.randint(0, 6))
                if rng.random() < .3:
                    free += [(zz - N0 + K,) * 2, (zz - N0 + 3 * K // 2 + e(),) * 2]
        if rng.random() < .9:                                     # keep the gap j=(z,t)
            nf = []
            for a, b in free:
                if b <= z or a >= t:
                    nf.append((a, b))
                else:
                    if a < z:
                        nf.append((a, z))
                    if b > t:
                        nf.append((t, b))
            free = nf
    free = [(max(0, a), min(T, b)) for a, b in free if b >= 0 and a <= T]
    F1 = Runs(free)
    p = rng.choice([0.0, 0.2, 0.5, 0.8, 1.0])
    f0 = []
    for a, b in F1.iv:
        if rng.random() < p:
            if rng.random() < .5 or a == b:
                f0.append((a, b))
            else:
                x, y = sorted((rng.randint(a, b), rng.randint(a, b)))
                f0.append((x, y))
    F0 = Runs(f0)
    fs = list(F1.iv)
    for _ in range(rng.randint(0, 20)):
        a = rng.randint(0, T)
        fs.append((a, min(T, a + rng.randint(0, K4))))
    return F0, F1, Runs(fs)


CONFIGS = []
for _k in (1, 2, 3, 5):
    CONFIGS += [("small k=%d" % _k, small_lengths(_k, 1)), ("tight k=%d" % _k, small_lengths(_k, 2, True)),
                ("true  k=%d K_8=1" % _k, true_lengths(_k, 1)), ("true  k=%d K_8=7" % _k, true_lengths(_k, 7))]


def work(arg):
    ci, n, seed, mut = arg
    name, L = CONFIGS[ci]
    if 'K3' in mut:
        L = Lengths(L.k, L.K8, L.K, L.K3 - mut['K3'] * L.K, L.K4, L.KS, L.N0)
    if 'K4' in mut:
        L = Lengths(L.k, L.K8, L.K, L.K3, 2 * L.K3, L.KS, L.N0)
    if 'N0' in mut:
        L = Lengths(L.k, L.K8, L.K, L.K3, L.K4, L.KS, L.N0 - mut['N0'] * L.KS)
    rng = random.Random((seed + 1) * 1000003 + ci)
    st, slack, fails, ex = collections.Counter(), {}, collections.Counter(), {}
    for _ in range(n):
        kind = rng.choices(["dense", "case2", "built"], [2, 1, 12])[0]
        F0, F1, FS = random_pattern(rng, L, kind)
        try:
            before = sum(st.values())
            Tree(L, F0, F1, FS, rng, st, slack, mut).run()
            if sum(st.values()) == before:
                raise Fail("no leaf reached")
        except Fail as e:
            key = str(e).split(" (")[0]
            fails[key] += 1
            ex.setdefault(key, (name, str(e), F1.iv[:10], F0.iv[:10]))
    return ci, st, slack, fails, ex


def props_work(arg):
    """Propositions 6.1 and 6.2 as stated, for random z and g that satisfy their hypotheses (not only those of the tree)"""
    ci, n, seed, mut = arg
    name, L = CONFIGS[ci]
    rng = random.Random((seed + 7) * 7919 + ci)
    st, slack, fails, ex = collections.Counter(), {}, collections.Counter(), {}
    N0, K, K8, K3 = L.N0, L.K, L.K8, L.K3
    T = 5 * N0
    for _ in range(n):
        side = rng.choice([1, 2])
        free = []
        if side == 1:
            z = rng.choice([0, 1, 3 * N0, 3 * N0 - 1, rng.randint(0, 3 * N0)])
            al = z + rng.choice([0, 3 * K8, rng.randint(0, 3 * K8)])
            om = al + rng.choice([K3, K3 + 1, rng.randint(K3, 3 * K3), rng.randint(K3, 2 * N0), N0 - 2 * K - (al - z), N0 - 3 * K // 2, N0 - K, 9 * N0])
            J0 = z + N0 - 2 * K
            free += [(z, z), (al, al)] + [(x, x) for x in (rng.randint(z, al) for _ in range(rng.randint(0, 3)))]
            ic = J0 + rng.choice([-1, 0, K // 4, K // 4 - 1, -K // 4, rng.randint(-3 * K3, K)])
        else:
            z = rng.choice([N0, N0 + 1, 4 * N0, rng.randint(N0, 4 * N0)])
            om = z - rng.choice([0, 3 * K8, rng.randint(0, 3 * K8)])
            al = om - rng.choice([K3, K3 + 1, rng.randint(K3, 3 * K3), rng.randint(K3, N0 - 4 * K), N0 - 2 * K, N0 - 3 * K // 2, N0 - K])
            if al < 0:
                continue
            J0 = z - N0 + K
            free += [(z, z), (om, om)] + [(x, x) for x in (rng.randint(om, z) for _ in range(rng.randint(0, 3)))]
            free.append((al, al))
            ic = J0 + rng.choice([K, K + 1, 3 * K // 4, 3 * K // 4 + 1, 5 * K // 4, rng.randint(0, 3 * K3)])
        inner = [(ic, ic)] if rng.random() < .8 else []
        for _ in range(rng.choice([0, 1, 2, 3, 8])):
            a = J0 + rng.choice([rng.randint(-2, K + 2), rng.randint(-3 * K, 3 * K), 0, K, K // 2, K // 4])
            inner.append((a, a + rng.choice([0, 0, 0, rng.randint(0, K)])))
        for _ in range(rng.randint(0, 5)):
            a = rng.randint(0, T)
            inner.append((a, a + rnd_len(rng, N0)))
        if side == 1:                                            # keep g=(al,om) a gap
            inner = [(max(a, om), b) for a, b in inner] + [(a, min(b, al - 1)) for a, b in inner if a < z]
            if om <= T:
                free.append((om, om))
        else:
            inner = [(a, min(b, al)) for a, b in inner] + [(max(a, z + 1), b) for a, b in inner if b > z]
        free += [(a, b) for a, b in inner if a <= b]
        free = [(max(0, a), min(T, b)) for a, b in free if b >= 0 and a <= T]
        F1 = Runs(free)
        p = rng.choice([0., .3, .7, 1.])
        F0 = Runs([(a, b) for a, b in F1.iv if rng.random() < p])
        tr = Tree(L, F0, F1, F1, rng, st, slack, mut)
        try:
            if side == 1:
                o = F1.first(al + 1)
                g = (al, INF if o is None else o)
                fs = [("earlier", rng.randint(-K, al), al + 19 * K)]
                r = tr.prop61(z, g, fs, "P6.1")
            else:
                fs = [("earlier", om - 19 * K, rng.randint(om, om + 2 * N0))]
                r = tr.prop62(z, (al, om), fs, "P6.2")
            st["P6.%d survives with b (and c) true" % side if r else "P6.%d finished" % side] += 1
        except Fail as e:
            key = str(e).split(" (")[0]
            fails[key] += 1
            ex.setdefault(key, (name, str(e), side, z, al, om, F1.iv[:10], F0.iv[:10]))
    return ci, st, slack, fails, ex


def runall(n, seed, mut, configs=None, split=1, fn=None):
    tot, fails, ex, slack = collections.Counter(), collections.Counter(), {}, {}
    jobs = [(c, n // split, seed * 100 + j, mut) for c in (configs or range(len(CONFIGS))) for j in range(split)]
    with Pool() as p:
        for ci, st, sl, fa, x in p.imap_unordered(fn or work, jobs):
            tot.update(st)
            fails.update(fa)
            for a, b in x.items():
                ex.setdefault(a, b)
            for a, b in sl.items():
                if b < slack.get(a, (INF,)):
                    slack[a] = b
    return len(jobs) * (n // split), tot, fails, ex, slack


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--mutants':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
        mutants = [
            ("no change", {}, None),
            ("K_3 smaller by K (tight lengths)", {'K3': 1}, [1, 5, 9, 13]),
            ("K_4 = 2K_3 instead of >= 3K_3+2K", {'K4': 1}, [0, 4, 8, 12]),
            ("N_0 smaller by 40K_S (tight lengths, k>=2)", {'N0': 40}, [5, 9, 13]),
            ("J shifted by +K (K'<K)", {'Jshift': 1}, None),
            ("J shifted by -3K (K'>3K)", {'Jshift': -3}, None),
            ("z+ = alpha+3000K_8", {'zplus': 3000}, [2, 6, 10, 14]),
            ("Case 3.1 for i_c<=t+5K_8", {'case31': 5}, None),
            ("Case 3.2.1 already for |g_c|>=K_3/2", {'gc': .5}, None),
            ("i_0 = first (not last) 0-free time in (B2)", {'i0first': 1}, None)]
        for nm, m, cf in mutants:
            N, tot, fails, ex, _ = runall(n, 5, m, cf)
            print("%-48s %7d patterns, %7d failures" % (nm, N, sum(fails.values())))
            for a, b in fails.most_common(4):
                print("        %7d  %s" % (b, a))
        return
    if len(sys.argv) > 1 and sys.argv[1] == '--props':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
        N, tot, fails, ex, slack = runall(n, 3, {}, fn=props_work)
        print("Propositions 6.1 and 6.2 alone:", N, "patterns, failures:", sum(fails.values()))
        for a, b in fails.most_common():
            print("  FAIL", b, a, ex[a])
        for a, b in sorted(tot.items()):
            print("  %10d  %s" % (b, a))
        for a, b in sorted(slack.items()):
            print("  %12.4f %14s  %s" % (b[0], b[1], a))
        return
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    N, tot, fails, ex, slack = runall(n, seed, {}, split=8 if n >= 8000 else 1)
    print("lengths:", "; ".join(a for a, _ in CONFIGS))
    print("patterns:", N, "  leaves visited:", sum(b for a, b in tot.items() if '[' not in a), "  failures:", sum(fails.values()))
    for a, b in fails.most_common():
        print("  FAIL", b, a, ex[a])
    print("leaves (both truth values of every statement):")
    for a, b in sorted(tot.items()):
        print("  %10d  %s" % (b, a))
    print("smallest reserve found in each inequality (in the unit natural for it; second number: integer reserve):")
    for a, b in sorted(slack.items()):
        print("  %12.4f %14s  %s" % (b[0], b[1], a))


if __name__ == "__main__":
    main()
