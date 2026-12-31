"""The order (3.2) of NOTE-GAP-ABOVE-OBSTRUCTION.md: every inequality between the
exponents that is used in Sections 3-7 is written down, with its place and with the
pair of neighbouring or distant constants that implies it, and is checked
 (i)  formally: the two constants stand in (3.2) in the order that is claimed,
 (ii) for one explicit choice of all numbers (sample values N0L, CL, C1 for the
      constants in Lojasiewicz's inequality and in Lemma 2.2; Q large).
x is an exponent: a number <= rho^x with larger x is smaller.
mpmath numbers have an unbounded range of exponents.  Written by an AI agent.
"""
import sys
from mpmath import mp, mpf, floor, log, ceil

mp.dps = 60
CHAIN = ['w', 'c0', 'c1', 'cC', 'c2', 'c2p', 's2p', 'b2p', 's2', 'c1p', 's1p', 'b1p', 's1', 'bl', 'bC', 'b', 'b0']
pos = {n: i for i, n in enumerate(CHAIN)}


def build(d, beta, NL, CL, C1, logQ):
    p = -(-(d - 1) // 3)
    D = (d + 1) * (d + 2) // 2
    m = 2 * D
    Q = mpf(10) ** logQ
    v = {'b0': mpf(1) / 100}
    for i in range(len(CHAIN) - 2, -1, -1):
        up = v[CHAIN[i + 1]] / Q
        if CHAIN[i][0] == 's':                      # sigma: a power of 1/(2m)
            k = int(ceil(-log(up) / log(2 * m)))
            up = mpf(2 * m) ** (-k)
            v['k_' + CHAIN[i]] = k                  # sigma = (2m)^(-k), k an exact integer
        v[CHAIN[i]] = up
    return p, D, m, v


def check(d, beta, NL, CL, C1, logQ):
    p, D, m, v = build(d, beta, NL, CL, C1, logQ)
    T3 = mpf(3)
    w, c0, c1, cC, c2, c2p, s2p, b2p, s2, c1p, s1p, b1p, s1, bl, bC, b, b0 = (v[n] for n in CHAIN)
    dv = d + 2                                                # dim V
    Mv = 4 * dv
    De = D * D                                                # dim End(g)
    Q1 = max(8 * 21 * T3 ** dv, 41 * p / beta, 8 * T3 ** dv + 2, 26 * (p + 2) * 4, mpf(200))
    bZ = b0 * mpf(Mv) ** (-dv) / 16
    bCo = bC * mpf(4 * De) ** (-De) / 8
    Q3 = 2 * T3 ** dv * (T3 ** dv + 2) ** (d + 3)
    small = lambda bb: bb * (mpf(4 * D) ** (-D) / 32) ** (2 * m + 2) / 10   # worst exponent of "F-small"
    csharp = lambda c: 2 * T3 ** D * (T3 ** D + 2) ** (m + 1) * c
    cnat = lambda c: max(4 * C1 * csharp(c), 5 * csharp(c) / beta) + csharp(c)
    b_ = lambda bb, j: bb * (mpf(4 * D) ** (-D) / 32) ** j
    brk = lambda a: (mpf(Mv) ** (-dv) / 32) ** a * b0
    cbr = lambda a: (T3 ** dv + 2) ** (a + 1) * c0
    Q2 = 3 * CL + 4
    tab = []

    def add(place, text, lhs, rhs, *pairs):
        """claim: lhs < rhs, implied by the pairs (x << y)"""
        tab.append((place, text, bool(lhs < rhs), pairs))
    # Section 3
    add('3.2', 'L <= K*/100: 10 m s1 <= 1/100', 10 * m * s1, b0 * (1 + mpf(10) ** -30), ('s1', 'b0'))
    add('3.3', 'splitting: 54(k+1) <= 5000k; 2L < 6K*', 20 * m * s1, mpf(6), ('s1', 'b0'))
    add('3.4', 'bl < bC° = c(d) bC', bl, bCo, ('bl', 'bC'))
    add('3.4', 'third window: 6L+s1 <= 2K*', 60 * m * s1 + s1, mpf(2), ('s1', 'b0'))
    add('3.6 I', '40 p w/beta < b0', 41 * p * w / beta, b0, ('w', 'b0'))
    add('3.6 II', '20*3^(d+2) w < beta b0 M^-(d+2): dim >= p+2', 20 * T3 ** dv * w, beta * b0 * mpf(Mv) ** (-dv), ('w', 'b0'))
    add('3.6 II', 'Q1 w < 2 b0', Q1 * w, 2 * b0, ('w', 'b0'))
    add('3.7', 'b < bZ', b, bZ, ('b', 'b0'))
    add('L 3.2(a)', '1/4 < 1/2-4b0', mpf(1) / 4, mpf(1) / 2 - 4 * b0)
    add('L 3.2(b)', '30 m s1 <= 3/100, 1/4 < 1/2-2b0-3/100', 30 * m * s1 + 2 * b0 + mpf(1) / 4, mpf(1) / 2, ('s1', 'b0'))
    # Section 4 for the four families
    fam = {'F1': ('c1', 's1', 'b'), 'F2': ('c2', 's2', 'b'), "F1'": ('c1p', 's1p', 'b1p'), "F2'": ('c2p', 's2p', 'b2p')}
    for name, (cn, sn, bn) in fam.items():
        c, s, bb = v[cn], v[sn], v[bn]
        add('4.1 ' + name, 'b < 1/4', bb, mpf(1) / 4, (bn, 'b0'))
        add('4.1 ' + name, '2s < 4b^(j)-b^(j+1), j <= 2m+1', 2 * s, 4 * b_(bb, 2 * m + 1) - b_(bb, 2 * m + 2), (sn, bn))
        add('4.1 ' + name, 'Q1 w < 2c  (F_1 is larger than the exceptional sets)', Q1 * w, 2 * c, ('w', cn))
        add('4.1 ' + name, '5c <= c^(0) and 2c^(a+1)-3^D c^(a) > c^(a+1)', 5 * c, (T3 ** D + 2) * c * (1 + mpf(10) ** -30))
        add('L 4.2 ' + name, '2c < csharp', 2 * c, csharp(c))
        add('P 4.3 ' + name, '4 C1 csharp <= s, c_nat < s/2', 2 * cnat(c), s, (cn, sn))
        add('L 2.2 ' + name, 'r^s <= theta^(p+8), theta=rho^{8 csharp/beta}', 8 * (p + 8) * csharp(c) / beta, s, (cn, sn))
        add('P 4.3 ' + name, 'loss: Q2 s < small/(2 N)', Q2 * s, small(bb) / (2 * NL), (sn, bn))
        add('L 1.5 ' + name, 'nu=rho^{8 s}: C*8 s < small/(2N)', 8 * CL * s, small(bb) / (2 * NL), (sn, bn))
        add('L 1.5 ' + name, 'nu=rho^{c_nat}: C c_nat < s/(4N)', CL * cnat(c), s / (4 * NL), (cn, sn))
        add('4.2 ' + name, 'r^{-4l}: 4 m s < small/(2N)', 4 * m * s, small(bb) / (2 * NL), (sn, bn))
    add('4.2/7 F2', 'values of f_t: (3^{D*D}+1) cC <= c2', (T3 ** De + 1) * cC, c2, ('cC', 'c2'))
    # Section 5 for F1 with F1', F2 with F2'
    for name, (cn, sn, bn), (cpn, spn, bpn) in (('F1', fam['F1'], fam["F1'"]), ('F2', fam['F2'], fam["F2'"])):
        c, s, bb, cp, sp, bp = v[cn], v[sn], v[bn], v[cpn], v[spn], v[bpn]
        add('5 ' + name, "F-small is F'-small; rho^{s/2} is F'-small", bp, min(small(bb), s / 2), (bpn, sn), (sn, bn))
        add('5 ' + name, "bZ-300 m s'-Q1 w >= b'", bp + 300 * m * sp + Q1 * w, bZ, (spn, 'b0'), (bpn, 'b0'), ('w', 'b0'))
        add('L 5.3 ' + name, "Q1^2 w, csharp <= csharp'", max(Q1 ** 2 * w, csharp(c)), csharp(cp), ('w', cpn), (cn, cpn))
        add('L 5.3 ' + name, "4 csharp' < beta c_nat'", 4 * csharp(cp), beta * cnat(cp))
        add('L 5.3 ' + name, "c_nat' < s'/2", cnat(cp), sp / 2, (cpn, spn))
        add('5 St.1 ' + name, "b' < s/(4N)", bp, s / (4 * NL), (bpn, sn))
        add('5 St.1 ' + name, "s/(4N) < small: from V^ to V", s / (4 * NL), small(bb), (sn, bn))
        add('5 St.1 ' + name, "2 c'^(0)-2csharp > 2c'", 2 * csharp(c) + 2 * cp, 2 * (T3 ** D + 2) * cp, (cn, cpn))
        add('5 St.1 ' + name, "C c_nat' < min(small', s'/2)/N", CL * cnat(cp), min(small(bp), sp / 2) / NL, (cpn, spn), (spn, bpn))
        add('5 St.2 ' + name, "200 m s' < bZ/2", 200 * m * sp, bZ / 2, (spn, 'b0'))
        add('5 St.2 ' + name, 'Case II again: 8 Q1 3^(d+2) w < beta (bZ/2) M^-(d+2)', 8 * Q1 * T3 ** dv * w,
            beta * bZ / 2 * mpf(Mv) ** (-dv), ('w', 'b0'))
        add('5 St.2 ' + name, "n(Z1): 3 Q1^2 w <= c_nat'", 3 * Q1 ** 2 * w, cnat(cp), ('w', cpn))
        add('5 St.2/3 ' + name, "small'-8 m s' >= 50 m s'; 92 m s'-2 Q1 w >= 50 m s'", 58 * m * sp, small(bp), (spn, bpn))
        add('5 St.2/3 ' + name, "2 Q1 w < 42 m s'", 2 * Q1 * w, 42 * m * sp, ('w', spn))
        add('5 St.2/3 ' + name, "eta<1: C c_nat' < 50 m s'/N", CL * cnat(cp), 50 * m * sp / NL, (cpn, spn))
        assert v['k_' + spn] >= v['k_' + sn] + 1    # s/l' = (2m)^(k'-k)/m is an integer
        add('5 St.3 ' + name, "102 l' < l; s is a multiple of l'", 102 * m * sp, m * s, (spn, sn))
        add('5 end ' + name, "2 Q1 w < c, c'", 2 * Q1 * w, min(c, cp), ('w', cn), ('w', cpn))
    # Section 6
    add('(6.2)', 'c_nat <= s1', max(cnat(c1), cnat(c2)), s1, ('c1', 's1'), ('c2', 's1'))
    add('(6.2)', 'bl <= small', bl, small(b), ('bl', 'b'))
    add('(6.4)', 'bC <= small', bC, small(b), ('bC', 'b'))
    add('(6.4)', '2 csharp < cC', 2 * csharp(c1) + c1, cC, ('c1', 'cC'))
    add('(6.4)', 'bl < bC°', bl, bCo, ('bl', 'bC'))
    add('6.3', 'r^{-4l}: 4 m s1 + bl < small', 4 * m * s1 + bl, small(b), ('s1', 'b'), ('bl', 'b'))
    add('6.4', '2 Q1 w < c1', 2 * Q1 * w, c1, ('w', 'c1'))
    add('6.4', 'b < b^[a], a <= d+3', b, brk(d + 3), ('b', 'b0'))
    add('6.4 Z', '12 w < c0', max(12, Q1) * w, c0, ('w', 'c0'))
    add('6.4 Z', 'c^[a] < c1/2, Q3 c0 < c1', max(2 * cbr(d + 2), Q3 * c0), c1, ('c0', 'c1'))
    add('6.4 Z1', '2 s1 < 4b^[a+1]-b^[a+2]', 2 * s1, 3 * brk(d + 4), ('s1', 'b0'))
    add('6.4 Z2', 'Q3 c0 < beta b^[a] M^-(d+2)', Q3 * c0, beta * brk(d + 2) * mpf(Mv) ** (-dv), ('c0', 'b0'))
    add('6.4 Z2', '5 Q3 c0/beta <= s1', 5 * Q3 * c0 / beta, s1, ('c0', 's1'))
    add('6.4 Z3', 'Q3 c0 + c0 < 2 cC', Q3 * c0 + c0, cC, ('c0', 'cC'))
    add('(6.5)', 'loss r^{-L}: 10 m s1 < 3 b^[a+1]', 10 * m * s1, 3 * brk(d + 2), ('s1', 'b0'))
    add('(6.6)', '2 L: 20 m s1 + bl < small', 20 * m * s1 + bl, small(b), ('s1', 'b'), ('bl', 'b'))
    add('6.4 B', '3 Q1 w < c1', 3 * Q1 * w, c1, ('w', 'c1'))
    # Section 7
    add('L 7.1', 'Q2 s2 + C s1 < bl/(..N)', NL * (Q2 * s2 + 8 * CL * s1 + 80 * m * s1), bl / (4 * NL ** 2), ('s2', 's1'), ('s1', 'bl'))
    add('7', 's1 is a multiple of 2 m s2: s2 <= s1/(2m)', 2 * m * s2 * (1 - mpf(10) ** -30), s1, ('s2', 's1'))
    add('7', 'typical for F2: 2 Q1 w < c2', 2 * Q1 * w, c2, ('w', 'c2'))
    add('7 (I),(II)', 'loss r^{-4L}: 40 m s1 + bl < small', 40 * m * s1 + bl, small(b), ('s1', 'b'), ('bl', 'b'))
    ok1 = all(t[2] for t in tab)
    ok2 = all(pos[x] < pos[y] for t in tab for (x, y) in t[3])
    return tab, ok1, ok2, v


if __name__ == "__main__":
    for d in (5, 6, 7, 8, 9, 10, 13):
        D = (d + 1) * (d + 2) // 2
        for beta in (mpf(1) / 9, mpf(1) / 1000):
            for logQ in (int(6 * D * D * 1.2 * (1 + D ** 0.1) + 60 * D * D),):
                tab, ok1, ok2, v = check(d, beta, mpf(10) ** 6, mpf(10) ** 6, mpf(10) ** 6, logQ)
                bad = [t[:2] for t in tab if not t[2]]
                print(f"d={d:2d} beta={mp.nstr(beta,3)} Q=10^{logQ}: {len(tab)} inequalities, all true: {ok1}; "
                      f"order in (3.2) as claimed: {ok2}; omega=10^{int(log(v['w'],10))}")
                if bad: print("   FALSE:", bad)
    # which pairs of (3.2) are used?
    tab, *_ = check(7, mpf(1) / 9, mpf(10) ** 6, mpf(10) ** 6, mpf(10) ** 6, 200000)
    used = {}
    for t in tab:
        for pr in t[3]:
            used.setdefault(pr, []).append(t[0])
    nb = [(CHAIN[i], CHAIN[i + 1]) for i in range(len(CHAIN) - 1)]
    print("neighbouring pairs that are not used directly:", [q for q in nb if q not in used])
    if '-v' in sys.argv:
        for t in tab: print(t[0], '|', t[1], '|', ', '.join(f"{x}<<{y}" for x, y in t[3]))
