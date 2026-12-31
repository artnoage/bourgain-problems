#!/usr/bin/env python3
"""Run the decision tree of Section 6 of NOTE-GAP-EVEN-DIMENSIONS.md on random and on
adversarial patterns of free and pure times, with every truth value of the statements a, b, c,
a^-, b^-, a~, b~, d.  Integers only.

A pattern is a function  {0,...,5N0} -> {'0','1','S','P'}:
  '0' : 0-free (so 1-free, so w_S-free)
  '1' : 1-free, 0-pure
  'S' : 1-pure, but w_S-free
  'P' : pure at all levels.
The rules "1-pure => 0-pure", "1-free => w_S-free" of 6.2 are built in (all other classes are small).

What is checked at each leaf: the window is legal, a splitting with all I_h in the region named in the
text exists, EVERY range used so far meets at most one of the k+2 sets, and every statement on indices
that the proof uses (existence and distances of c, c', membership in I, existence and position of i_0,
hypotheses of Lemmas 4.2, 5.4, 5.4', 5.9, 5.10, 5.11, of Propositions 6.1, 6.2).
"""
import random, sys, bisect
from collections import Counter

INF = float('inf')


class Par:
    def __init__(s, K8, K, K3, K4, KS, N0, k):
        s.K8, s.K, s.K3, s.K4, s.KS, s.N0, s.k = K8, K, K3, K4, KS, N0, k
        s.K8S = K4      # K_8 of the scale K_S

    @staticmethod
    def true(K8, k):
        K = 1000 * K8
        K3 = 100 * k * K
        K4 = 100 * K3
        KS = 1000 * K4
        return Par(K8, K, K3, K4, KS, 10 ** 4 * k * KS, k)

    @staticmethod
    def scaled(K8, m, k):
        """K8 << K only by the factor m >= 8 (divisible by 4); the other lengths are as small as the
        proof allows (all inequalities of the text that are used are asserted in the run)."""
        K = m * K8
        K3 = (2 * k - 1) * 18 * K + 40 * K
        K4 = 2 * K + 3 * K3
        KS = 6 * K4
        N0 = ((2 * k - 1) * 18 + 43) * KS
        return Par(K8, K, K3, K4, KS, N0, k)


class Pat:
    """run-length encoded pattern"""
    def __init__(s, n, st='P'):
        s.n = n                      # last time (5N0)
        s.b = [0]
        s.s = [st]

    def state(s, i):
        return s.s[bisect.bisect_right(s.b, i) - 1]

    def put(s, a, e, st):
        """set the times a..e (inclusive) to st"""
        a = max(a, 0); e = min(e, s.n)
        if a > e:
            return
        after = s.state(e + 1) if e < s.n else None
        i = bisect.bisect_left(s.b, a)
        j = bisect.bisect_right(s.b, e + 1) if e < s.n else len(s.b)
        nb = [a]; ns = [st]
        if after is not None:
            nb.append(e + 1); ns.append(after)
        s.b[i:j] = nb
        s.s[i:j] = ns

    def runs(s, a, e):
        """runs (x,y,state) inside [a,e]"""
        i = bisect.bisect_right(s.b, a) - 1
        while i < len(s.b) and s.b[i] <= e:
            x = max(a, s.b[i]); y = min(e, (s.b[i + 1] - 1) if i + 1 < len(s.b) else s.n)
            yield x, y, s.s[i]
            i += 1

    def first(s, a, e, lev):
        if a > e: return None
        for x, y, st in s.runs(a, e):
            if st in lev: return x
        return None

    def last(s, a, e, lev):
        if a > e: return None
        i = bisect.bisect_right(s.b, e) - 1
        while i >= 0:
            x = max(a, s.b[i]); y = min(e, (s.b[i + 1] - 1) if i + 1 < len(s.b) else s.n)
            if y < a: return None
            if s.s[i] in lev: return y
            i -= 1
        return None

    def none(s, a, e, lev):
        return s.first(a, e, lev) is None


F0 = ('0',)
F1 = ('0', '1')
FS = ('0', '1', 'S')


class Fail(Exception):
    pass


def need(c, msg):
    if not c:
        raise Fail(msg)


class Run:
    def __init__(s, P, pat, rng, stat, all_choices=False):
        s.P, s.pat, s.rng, s.stat = P, pat, rng, stat

    # ---- windows -------------------------------------------------------------------------------
    def window(s, u, v, scale, region, used, tag):
        """legal window, splitting in the region, all ranges compatible"""
        P = s.P
        Ks = P.K if scale == 'K' else P.KS
        need(0 <= u < v <= 4 * P.N0, tag + ': 0<=u<v<=4N0')
        need(2 * (v - u) >= P.N0, tag + ': v-u>=N0/2')
        Kp = P.N0 - (v - u)
        need(Ks <= Kp <= 3 * Ks, tag + ": K_*<=K'<=3K_*")
        A, B = region
        L = 6 * Kp
        slack = (B - A) - (2 * P.k - 1) * L
        need(slack >= 0, tag + ': no room for the intervals I_h')
        for mode in range(3):          # leftmost, rightmost, random position of the intervals
            if mode == 0: sh = [0] * P.k
            elif mode == 1: sh = [slack] * P.k
            else: sh = sorted(s.rng.randint(0, slack) for _ in range(P.k))
            I = [(A + 2 * L * h + sh[h], A + 2 * L * h + sh[h] + L) for h in range(P.k)]
            need(I[0][0] >= A and I[-1][1] <= B, tag + ': I_h not in the region')
            need(u + L <= I[0][0], tag + ': (3.6) left')
            for h in range(P.k - 1):
                need(I[h][1] + L <= I[h + 1][0], tag + ': (3.6) middle')
            need(I[-1][1] + L <= v, tag + ': (3.6) right')
            sets = [(-INF, u)] + I + [(v, INF)]
            for name, lo, hi in used:
                c = sum(1 for a, b in sets if lo < b and hi > a)
                need(c <= 1, tag + ': range of ' + name + ' not compatible')
            # basic functions (and w_S-functions): ranges of length 2K (2K_S)
            m = 2 * P.K if scale == 'K' else 2 * P.KS
            for a, b in zip(sets, sets[1:]):
                need(b[0] - a[1] >= m, tag + ': basic functions not compatible')
        s.stat[tag] += 1

    # ---- gaps ----------------------------------------------------------------------------------
    def nextfree(s, i):
        r = s.pat.first(i, 5 * s.P.N0, F1)
        return INF if r is None else r

    def is1free(s, i): return s.pat.state(i) in F1
    def is0free(s, i): return s.pat.state(i) in F0
    def pure1(s, a, e): return s.pat.none(a, e, F1)
    def pure0(s, a, e): return s.pat.none(a, e, F0)

    # ---- Proposition 6.1 -----------------------------------------------------------------------
    def prop61(s, z, g, used, tag, with_c=True):
        P = s.P; N0, K, K8, K3 = P.N0, P.K, P.K8, P.K3
        al, om = g
        need(z <= 3 * N0 and s.is1free(z) and s.is1free(al), tag + ': z,alpha 1-free, z<=3N0')
        need(z <= al <= z + 3 * K8, tag + ': z<=alpha<=z+3K8')
        need(om - al >= K3, tag + ': |g|>=K3')
        for name, lo, hi in used:
            need(hi <= al + 19 * K, tag + ': earlier range ' + name + ' beyond alpha+19K')
        zp = al + K8
        J0, J1 = z + N0 - 2 * K, z + N0 - K
        region = (al + 20 * K, al + K3 - 20 * K)
        f, l = s.pat.first(J0, J1, F1), s.pat.last(J0, J1, F1)
        if f is not None and 2 * (l - f) >= K:
            v1, v0 = f, l
            need(om <= v1, tag + '(A): omega_g<=v1')
            a = ('a' + tag, om - 1 - K, v1 + K)
            # a wrong: (z,v0) good
            s.window(z, v0, 'K', region, used + [a], tag + '(A) a wrong')
            lo, hi = z + K8, v0 - K8
            need(lo <= om <= hi and lo <= v1 <= hi, tag + '(A): omega_g, v1 in I')
            need(om - al >= 2, tag + '(A): gap has length >= 2')
            # a true: (z+,v1) good
            s.window(zp, v1, 'K', region, used + [a], tag + '(A) a true')
            need(al < zp < om and s.is1free(v1), tag + '(A): z+ in g, v1 free')
            return None
        # case (B)
        cand = []
        if f is None: cand.append(J1)
        else:
            if 4 * (f - J0) >= K: cand.append(f - 1)
            if 4 * (J1 - l) >= K: cand.append(J1)
        need(cand, tag + ': neither (A) nor (B)')
        v = s.rng.choice(cand)
        need(4 * (v - J0 + 1) >= K and s.pure1(v - K // 4 + 1, v), tag + '(B): K/4 pure times')
        ic = s.pat.last(0, v, F1)
        need(ic is not None and 4 * (v - ic) >= K, tag + '(B): v-i_c>=K/4')
        oc = s.nextfree(v)
        if ic == al:
            s.window(zp, v, 'K', region, used, tag + '(B0)')
            need(al < zp < om and al < v < om, tag + '(B0): both ends in g')
            return None
        need(ic >= om and om < v, tag + ': i_c>=omega_g')
        b = ('b' + tag, om - 1 - K, ic + 1 + K)
        need(om - 1 <= ic + 1 <= v, tag + ': interval of b')
        s.window(zp, v, 'K', region, used + [b], tag + '(B1) b wrong')
        need(al < zp < om, tag + '(B1): z+ in g')
        # b true
        i0 = s.pat.last(om, ic, F0)
        if i0 is None:
            s.window(z, v, 'K', region, used + [b], tag + ' small by (6.2)')
            return None
        # (B2): hypotheses of Lemma 5.4 with c=i_c, and of Lemma 4.2(R) at i0
        need(4 * (ic - z) >= K and 4 * (v - ic) >= K and s.pure1(ic + 1, v), tag + '(B2): Lemma 5.4')
        need(z + K8 <= i0 <= v and om - 1 < i0, tag + '(B2): N and t_g known from the left at i0')
        need(s.is0free(i0) and s.pure0(i0 + 1, ic + 1) and i0 + 1 <= ic + 1, tag + '(B2): (R)')
        need(5 * (v - i0) >= K, tag + '(B2): v-i0>=K/5')
        used2 = used + [b]
        s.window(z, v, 'K', region, used2, tag + '(B2)')
        if with_c:
            c = ('c' + tag, om - 1 - K, ic + 1 + K)
            s.window(z, v, 'K', region, used2 + [c], tag + '(B3) c wrong')
            i = s.pat.first(om, ic - K8, F1)
            if i is not None:
                need(z + K8 <= om <= ic - K8, tag + '(B3): omega_g in I')
            else:
                s.stat[tag + '(B3) c empty'] += 1
            used2 = used2 + [c]
        return dict(v=v, ic=ic, oc=oc, i0=i0, used=used2, region=region)

    # ---- Proposition 6.2 -----------------------------------------------------------------------
    def prop62(s, z, g, used, tag):
        P = s.P; N0, K, K8, K3 = P.N0, P.K, P.K8, P.K3
        al, om = g
        need(N0 <= z <= 4 * N0 and s.is1free(z), tag + ': z 1-free, N0<=z<=4N0')
        need(z - 3 * K8 <= om <= z and om - al >= K3, tag + ': z-3K8<=omega_g<=z')
        for name, lo, hi in used:
            need(lo >= om - 19 * K, tag + ': earlier range ' + name + ' before omega_g-19K')
        zm = om - K8
        J0, J1 = z - N0 + K, z - N0 + 2 * K
        region = (om - K3 + 20 * K, om - 20 * K)
        f, l = s.pat.first(J0, J1, F1), s.pat.last(J0, J1, F1)
        if f is not None and 2 * (l - f) >= K:
            u0, u1 = f, l
            need(u1 <= al, tag + '(A-): u1<=alpha')
            a = ('a-' + tag, u1 - K, al + 1 + K)
            s.window(u0, z, 'K', region, used + [a], tag + '(A-) a wrong')
            lo, hi = u0 + K8, z - K8
            need(lo <= al <= hi and lo <= u1 <= hi, tag + '(A-): alpha,u1 in I')
            s.window(u1, zm, 'K', region, used + [a], tag + '(A-) a true')
            need(al < zm < om, tag + '(A-): z- in g')
            return None
        cand = []
        if f is None: cand.append(J0)
        else:
            if 4 * (f - J0) >= K: cand.append(J0)
            if 4 * (J1 - l) >= K: cand.append(l + 1)
        need(cand, tag + ': neither (A-) nor (B-)')
        u = s.rng.choice(cand)
        need(s.pure1(u, u + K // 4 - 1) and u + K // 4 - 1 <= J1, tag + '(B-): K/4 pure times')
        oc = s.nextfree(u)
        need(oc <= om and 4 * (oc - u) >= K, tag + '(B-): omega_c')
        if oc == om:
            s.window(u, zm, 'K', region, used, tag + '(B0-)')
            need(al < u < om and al < zm < om, tag + '(B0-): both ends in g')
            return None
        need(oc <= al, tag + '(B-): omega_c<=alpha')
        b = ('b-' + tag, oc - 1 - K, al + 1 + K)
        s.window(u, zm, 'K', region, used + [b], tag + '(B1-) b wrong')
        i0 = s.pat.first(oc, al, F0)
        if i0 is None:
            s.window(u, z, 'K', region, used + [b], tag + ' small by (6.2)-')
            return None
        need(4 * (oc - u) >= K and 4 * (z - oc) >= K and s.pure1(u, oc - 1), tag + "(B2-): Lemma 5.4'")
        need(u <= i0 <= z - K8 and al + 1 > i0 and i0 >= 1, tag + '(B2-): known from the right at i0')
        need(s.is0free(i0) and s.pure0(oc - 1, i0 - 1), tag + '(B2-): (L)')
        need(5 * (i0 - u) >= K, tag + '(B2-): i0-u>=K/5')
        if s.pat.last(0, u, F1) is None: s.stat[tag + '(B-) u before the first 1-free time'] += 1
        s.window(u, z, 'K', region, used + [b], tag + '(B2-)')
        return dict(u=u, oc=oc, i0=i0, used=used + [b], region=region)

    # ---- the tree ------------------------------------------------------------------------------
    def tree(s):
        P = s.P; N0, K, K8, K3, K4, KS = P.N0, P.K, P.K8, P.K3, P.K4, P.KS
        pat = s.pat
        # small classes after the basic functions / after the w_S-functions
        mid = (N0 // 2 - 6 * P.k * 12 * K, N0 // 2 + 6 * P.k * 12 * K)
        s.window(0, N0 - 2 * K, 'K', mid, [], 'small, basic functions')
        if pat.none(0, N0, F1):
            s.window(0, N0 - 2 * K, 'K', mid, [], 'Case 1')
            return
        # gaps with a time in [N0,2N0]
        gaps = []
        i = N0
        while i <= 2 * N0:
            q = pat.last(i, 2 * N0, ('S', 'P')) if False else None
            # first 1-pure time >= i
            x = pat.first(i, 2 * N0, ('S', 'P'))
            if x is None: break
            al = pat.last(0, x, F1); om = s.nextfree(x)
            if al is not None: gaps.append((al, om))
            i = om if om != INF else INF
        long = [g for g in gaps if g[1] - g[0] >= K4]
        if not long:
            s.case2(gaps)
            return
        s.case3(s.rng.choice(long))

    def case2(s, gaps):
        P = s.P; N0, K4, KS = P.N0, P.K4, P.KS
        pat = s.pat
        fr = lambda a, e: pat.first(a, e, FS)
        la = lambda a, e: pat.last(a, e, FS)
        s.window(0, N0 - 2 * KS, 'KS', (12 * KS, N0 - 20 * KS), [], 'small, w_S-functions')
        u0 = fr(N0, 2 * N0); need(u0 is not None, 'Case 2: u0')
        u1 = fr(u0 + (KS + 1) // 2, 2 * N0); v0 = la(N0, u0 + N0 - KS); need(v0 is not None and u1 is not None, 'Case 2')
        v1 = la(N0, v0 - (KS + 1) // 2)
        need(N0 <= u0 < u1 < v1 < v0 <= 2 * N0, 'Case 2: order')
        # consecutive w_S-free times in [N0,2N0] have distance <= K4
        prev = None
        mx = 0
        for x, y, st in pat.runs(N0, 2 * N0):
            if st in FS:
                if prev is not None: mx = max(mx, x - prev)
                prev = y
        need(mx <= K4, 'Case 2: distance of consecutive w_S-free times')
        region = (u1 + 20 * KS, v1 - 20 * KS)
        # statements d(i,i+): all ranges of length <= 2K_S+K_4; test those at critical places
        used = []
        crit = [u1, v1, region[0], region[1], (u1 + v1) // 2] + [s.rng.randint(u1, v1) for _ in range(3)]
        for c in crit:
            a = la(u1, c); b = fr(a + 1, v1) if a is not None else None
            if a is not None and b is not None:
                need(b - a <= K4, 'Case 2: i+-i<=K4')
                used.append(('d', a - KS, b + KS))
        # the ranges are only bounded in length; the text claims every range of length <= 3K_S is fine
        need(2 * KS + K4 <= 3 * KS, 'Case 2: length of the ranges')
        for (u, v, tag) in ((u0, v0, 'Case 2 d wrong'), (u1, v1, 'Case 2 d true')):
            Kp = N0 - (v - u)
            need(6 * Kp >= 3 * KS, tag + ': 3K_S<=6K\'')
            s.window(u, v, 'KS', region, used, tag)
        need(u0 + K4 <= u1 and v1 <= v0 - K4, 'Case 2: [u1,v1] in I')

    def case3(s, j):
        P = s.P; N0, K, K8, K3, K4 = P.N0, P.K, P.K8, P.K3, P.K4
        pat = s.pat
        z, t = j
        need(z < 2 * N0 and t > N0, 'Case 3: z<2N0<..., t>N0')
        r = s.prop61(z, j, [], '6.1')
        if r is None: return
        v, ic, oc, used, reg1 = r['v'], r['ic'], r['oc'], r['used'], r['region']
        need(t < INF and ic >= t, 'Case 3: i_c>=t')
        gclen = oc - ic
        if ic <= t + 3 * K8:
            # Case 3.1
            zz = pat.last(t, ic, F0); need(zz is not None, 'Case 3.1: z\' exists')
            need(N0 < t <= zz <= ic < v <= 3 * N0, 'Case 3.1: order')
            q = s.prop62(zz, j, used, '3.1/6.2')
            if q is None: return
            need(s.is0free(zz) and s.pure0(zz + 1, ic + 1), 'Case 3.1: (R) at z\'')
            need(zz <= ic + 1 <= zz + 4 * K8 and s.pure1(ic + 1, ic + 1), 'Case 3.1: 5.11(a)')
            need(t - 1 < zz and zz < ic + 1, 'Case 3.1: left/right')
            s.window(q['u'], zz, 'K', q['region'], q['used'], 'Case 3.1 final')
            return
        need(t <= ic - K8, 'Case 3.2: t in [t,i_c-K8]')
        i = pat.first(ic - 2 * K8, ic - K8, F1)
        if i is not None and s.rng.random() < .5: i = pat.last(ic - 2 * K8, ic - K8, F1)
        x1 = i is not None
        if x1:
            need(t <= i <= ic - K8, '(x1): i in [t,i_c-K8]')
        else:
            i1 = pat.last(t, ic - 2 * K8 - 1, F1); i5 = pat.first(ic - K8 + 1, ic, F1)
            need(i1 is not None and i5 is not None and i5 - i1 >= 2 and s.pure1(i1 + 1, i5 - 1), '(x2): gap g_a')
            need(t <= i1 <= ic - K8, '(x2): i1 in the range of c')
            if pat.none(i5, ic, F0):
                s.window(z, v, 'K', reg1, used, '(x2) small by (6.2)')
                return
        tag = '3.2.1' if gclen >= K3 else '3.2.2'
        tag += ' x1' if x1 else ' x2'
        if gclen >= K3:
            zt = i if x1 else pat.first(i5, ic, F0)
            need(ic - 3 * K8 <= zt <= ic <= 3 * N0, tag + ': hypotheses of 6.1')
            q = s.prop61(zt, (ic, oc), used, tag + '/6.1~', with_c=False)
            if q is None: return
            if not x1:
                need(zt - 4 * K8 <= i5 - 1 < zt and i1 < i5 - 1 and s.pure1(i5 - 1, i5 - 1), tag + ': 5.11(b)')
                need(s.is0free(zt) and s.pure0(i5 - 1, zt - 1) and zt >= 1 and ic + 1 > zt, tag + ': (L) at z~')
            s.window(zt, q['v'], 'K', q['region'], q['used'], tag + ' final')
            return
        # 3.2.2
        need(oc < INF and v < oc < v + K3 and s.is1free(oc), tag + ': omega_c')
        zs = oc - N0 + 3 * K
        need(z + K <= zs <= z + 2 * K + K3, tag + ': z#')
        need(z < zs and zs + 2 * K3 < t, tag + ': z#..z#+2K3 in j')
        region = (zs + 20 * K, zs + K3 - 20 * K)
        s.window(zs, oc, 'K', region, used, tag + ' final')
        need(s.pure1(zs, t - 1) and s.is1free(t) and 4 * (t - zs) >= K and 4 * (oc - t) >= K, tag + ": Lemma 5.4'")
        lo, hi = t + K8, oc - K8
        need(lo <= ic <= hi and oc - ic >= 2, tag + ': i_c in I')
        if x1:
            need(lo <= i <= hi, tag + ': i in I')
        else:
            need(lo <= i5 <= hi, tag + ': i5 in I')
            i0 = pat.last(i5, ic, F0)
            need(i5 - 1 < i0 <= ic and s.pure0(i0 + 1, ic + 1), tag + ': (R) at i0')


# ---- generators ---------------------------------------------------------------------------------
def crit_len(P, rng):
    base = [1, 2, P.K8, 2 * P.K8, 3 * P.K8, 4 * P.K8, P.K // 4, P.K // 2, P.K, 2 * P.K, 3 * P.K, 20 * P.K,
            P.K3, 2 * P.K3, P.K4, P.KS // 2, P.KS, 2 * P.KS, P.N0 // 2, P.N0]
    x = rng.choice(base) + rng.choice([-2, -1, -1, 0, 0, 0, 1, 1, 2])
    if rng.random() < .3:
        x = int(2 ** (rng.random() * (P.N0.bit_length())))
    return max(1, x)


def rs(rng, kind):
    if kind == 'f': return rng.choice('01')
    return rng.choice('SP')


def background(P, rng, pat, nruns, a=0, e=None):
    e = pat.n if e is None else e
    i = a
    kind = rng.choice('fp')
    for _ in range(nruns):
        L = crit_len(P, rng)
        if kind == 'f' and rng.random() < .5: L = rng.choice([1, 1, 2, 3])
        pat.put(i, min(e, i + L - 1), rs(rng, kind))
        i += L
        kind = 'p' if kind == 'f' else ('f' if rng.random() < .85 else 'p')
        if i > e: return


def near(P, rng, pat, i, w):
    """a random microscopic pattern on [i-w,i+w]"""
    x = i - w
    while x <= i + w:
        L = max(1, crit_len(P, rng) if rng.random() < .3 else rng.randint(1, 3))
        L = min(L, w)
        pat.put(x, min(x + L - 1, i + w), rng.choice('0011SP'))
        x += L


def gen_case3(P, rng):
    N0, K, K8, K3, K4 = P.N0, P.K, P.K8, P.K3, P.K4
    pat = Pat(5 * N0, rng.choice('01SP'))
    if rng.random() < .7: background(P, rng, pat, rng.randint(1, 60))
    z = rng.choice([rng.randint(0, 2 * N0 - 1), 0, N0 - K4 + rng.randint(0, 3), N0, 2 * N0 - 1, rng.randint(0, N0)])
    # length of j
    L = rng.choice([K4, K4 + 1, K4 + rng.randint(0, K4), N0 - 2 * K - rng.randint(-3, 3), N0 // 2, N0 - 3 * K, rng.randint(K4, N0)])
    t = z + L
    if t <= N0: t = N0 + rng.randint(1, max(2, N0 // 2))
    if rng.random() < .1: t = z + N0 + rng.randint(0, N0)
    # left of z
    if rng.random() < .5 and z > 0: background(P, rng, pat, rng.randint(1, 30), 0, z - 1)
    J0, J1 = z + N0 - 2 * K, z + N0 - K
    # between t and J1 and beyond
    if rng.random() < .8 and t < J1: background(P, rng, pat, rng.randint(1, 40), t, J1)
    # position of i_c, of the pure interval in J
    mode = rng.random()
    if mode < .8:
        # force case (B): pure block around v
        side = rng.choice('lr')
        if side == 'r':
            v = J1; lo = J1 - rng.choice([K // 4, K // 4 + 1, K // 2, K]) + 1
        else:
            v = J0 + rng.choice([K // 4, K // 4 + 1, K // 2]) - 1; lo = J0
        far = rng.random()
        if far < .5: ic = lo - 1 - rng.choice([0, 0, 1, rng.randint(0, 3 * K)])
        else: ic = t + rng.choice([0, 1, K8 - 1, K8, K8 + 1, 2 * K8, 3 * K8 - 1, 3 * K8, 3 * K8 + 1, 3 * K8 + 2, 4 * K8, K, K3])
        glen = rng.choice([K3 - 1, K3, K3 + 1, K3 // 2, K, INF, K4, N0, N0 - 2 * K + rng.randint(-2, 2), rng.randint(1, 2 * K3)])
        oc = max(v + 1, ic + glen)
        if oc == INF or oc > 5 * N0:
            pat.put(ic + 1, 5 * N0, rs(rng, 'p')); oc = INF
        else:
            pat.put(ic + 1, int(oc) - 1, rs(rng, 'p'))
            pat.put(int(oc), int(oc), rs(rng, 'f'))
            if rng.random() < .7: background(P, rng, pat, rng.randint(1, 30), int(oc) + 1)
        # microscopic pattern before i_c
        if ic > t:
            m = rng.random()
            if m < .5:
                near(P, rng, pat, ic - rng.randint(0, 3 * K8), rng.choice([1, 2, K8, 2 * K8]))
            if m > .3:
                # force x2
                i5 = ic - rng.randint(0, max(0, K8 - 1)); i1 = ic - 2 * K8 - rng.choice([1, 1, 2, K8, K])
                pat.put(max(t, i1), max(t, i1), rs(rng, 'f'))
                pat.put(max(t, i1) + 1, i5 - 1, rs(rng, 'p'))
                pat.put(i5, i5, rs(rng, 'f'))
            pat.put(ic + 1, v, rs(rng, 'p'))
            pat.put(ic, ic, rs(rng, 'f'))
        elif ic == t:
            pat.put(ic, ic, rs(rng, 'f'))
        # second window for g_c long
        if oc == INF or oc - ic >= K3:
            jj = ic - rng.randint(0, 2 * K8) + N0 - 2 * K
            for _ in range(rng.randint(0, 6)):
                x = jj + rng.choice([0, K // 4, K // 2, K, rng.randint(-K, 2 * K)]) + rng.randint(-2, 2)
                if oc != INF and x > oc:
                    ln = rng.choice([1, K // 4, K // 2, 3 * K, K3])
                    pat.put(x, x + ln, rng.choice('0011SP'))
    elif mode < .95:
        # case (A)
        a = J0 + rng.randint(0, K // 2); b = a + K // 2 + rng.choice([-1, 0, 1, rng.randint(0, K // 2)])
        pat.put(a, a, rs(rng, 'f')); pat.put(b, b, rs(rng, 'f'))
    # j itself
    pat.put(z, z, rs(rng, 'f'))
    pat.put(z + 1, t - 1, rs(rng, 'p'))
    if t <= 5 * N0: pat.put(t, t, rs(rng, 'f'))
    # J^- (left part for Prop. 6.2) if it lies left of z
    zz = t + rng.randint(0, 3 * K8)
    JJ = zz - N0 + K
    if JJ < z:
        for _ in range(rng.randint(0, 6)):
            x = JJ + rng.choice([0, K // 4, K // 2, K, rng.randint(-K, 2 * K)]) + rng.randint(-2, 2)
            ln = rng.choice([1, K // 4, K // 2, 3 * K, K3])
            if 0 <= x and x + ln < z: pat.put(x, x + ln, rng.choice('0011SP'))
        if rng.random() < .3: pat.put(0, min(z - 1, max(0, JJ + rng.randint(0, 2 * K))), rs(rng, 'p'))
    return pat


def gen_case2(P, rng):
    N0, K4, KS = P.N0, P.K4, P.KS
    pat = Pat(5 * N0, rng.choice('01'))
    background(P, rng, pat, rng.randint(0, 10), 0, N0 - 1)
    pat.put(rng.randint(0, N0), rng.randint(0, N0), '1')
    pat.put(N0 - rng.randint(0, 3 * K4), 5 * N0, rng.choice('01'))
    for c in [N0, N0 + KS // 2, 2 * N0 - KS, 2 * N0 - 3 * KS // 2, 2 * N0] + [rng.randint(N0, 2 * N0) for _ in range(5)]:
        x = c + rng.randint(-2 * K4, 2 * K4)
        L = K4 - rng.choice([1, 1, 2, 3, rng.randint(1, K4 - 1)])
        # a gap (x-1, x+L) of length L+1 <= K4-... : times x..x+L-1 pure, length of the gap L+1
        L = min(L, K4 - 2)
        pat.put(x - 1, x - 1, '1'); pat.put(x + L, x + L, '1')
        pat.put(x, x + L - 1, rng.choice('SP'))
        if rng.random() < .5: pat.put(x + rng.randint(0, L - 1), x + rng.randint(0, L - 1), 'S')
        pat.put(x - 1, x - 1, rng.choice('01')); pat.put(x + L, x + L, rng.choice('01'))
    return pat


def gen_free(P, rng):
    pat = Pat(5 * P.N0, rng.choice('01SP'))
    background(P, rng, pat, rng.randint(1, 200))
    return pat


def main(nn, seed=1, verbose=True):
    rng = random.Random(seed)
    stat = Counter(); bad = []
    pars = [Par.true(1, 1), Par.true(3, 1), Par.true(2, 2), Par.true(1, 3), Par.true(1000, 2),
            Par.scaled(1, 8, 1), Par.scaled(1, 12, 1), Par.scaled(2, 8, 2), Par.scaled(5, 20, 3), Par.scaled(1, 40, 2)]
    for it in range(nn):
        P = pars[it % len(pars)]
        g = rng.random()
        pat = gen_case3(P, rng) if g < .75 else (gen_case2(P, rng) if g < .85 else gen_free(P, rng))
        r = Run(P, pat, rng, stat)
        try:
            r.tree()
            stat['patterns finished'] += 1
        except Fail as e:
            bad.append((it, str(e), vars(P), pat))
            stat['FAIL ' + str(e)] += 1
    if verbose:
        for k in sorted(stat): print(f'{stat[k]:9d}  {k}')
        print('patterns:', nn, ' failures:', len(bad))
    return stat, bad


if __name__ == '__main__':
    nn = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    main(nn, seed)
