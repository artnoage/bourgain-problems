"""Numerical check of the case list in the SECOND derivation of Lemma 21.3 (evidence, not proof).

For all k in R_6 with |indices| <= R and all L in {|q_i|}: m = largest index m <= L with hat k_m != 0 and vanishing head
(exact zero test modulo a 61-bit prime), O = outer indices, core = inner indices without pairs u,-u.
Recorded: which (|O|, |core|) occur, and the maxima of m-p, m-2p, m-5p in the single cases.
usage: python3 second_derivation.py R
"""
import sys
from collections import defaultdict
from math import sqrt
from multiprocessing import Pool
from run213 import CASES, setup


def sextuples(R):
    by = defaultdict(list)
    for a in range(-R, R + 1):
        for b in range(a, R + 1):
            for c in range(b, R + 1):
                by[(a + b + c, a*a + b*b + c*c)].append((a, b, c))
    out = []
    for lst in by.values():
        for i in range(len(lst)):
            si = set(lst[i])
            for j in range(i + 1, len(lst)):
                if not si & set(lst[j]):
                    out.append((lst[i], lst[j]))
    return out


def analyse(args):
    name, one, R = args
    poly, b0, viol = CASES[name]
    B, P, beta, f = setup(poly, b0)
    inv = pow(beta, P - 2, P)
    pw = [1]
    for _ in range(R + 1):
        pw.append(pw[-1]*inv % P)
    stat = defaultdict(lambda: [0, -10**9, None])

    def rec(key, val, ex):
        s = stat[key]
        s[0] += 1
        if val > s[1]:
            s[1], s[2] = val, ex

    for plus, minus in SEX:
        idx = [(q, 1) for q in plus] + [(q, -1) for q in minus]
        hat = defaultdict(int)
        for q, s in idx:
            if one and q < 0:
                continue
            hat[abs(q)] += s
        mods = sorted(j for j in hat if hat[j])
        for L in sorted({abs(q) for q, _ in idx}):
            head, m, tot = 0, None, 0
            for j in mods:
                if j > L:
                    break
                if head == 0:
                    m = j
                head = (head + hat[j]*pw[j]) % P
            if head == 0:
                continue                      # x = 0 (or no index <= L)
            inner = [(q, s) for q, s in idx if (0 <= q < m if one else abs(q) < m)]
            outer = [(q, s) for q, s in idx if not (0 <= q < m if one else abs(q) < m)]
            core = inner[:]
            if not one:
                changed = True
                while changed:
                    changed = False
                    for i in range(len(core)):
                        for j in range(i + 1, len(core)):
                            if core[i][0] == -core[j][0] and core[i][1] == -core[j][1] and core[i][0] != 0:
                                del core[j], core[i]
                                changed = True
                                break
                        if changed:
                            break
            nO, nC = len(outer), len(core)
            ex = (plus, minus, L, m)
            assert not (nC and nC < 3), ex
            if one:
                low = min((q for q, _ in inner), default=m)
                rec((f"one-sided |O|={nO} core={nC}: max m-min(inner)"), m - low, ex)
                if nO >= 4:
                    assert not inner, ex
                continue
            if nO >= 4:
                rec(f"|O|>=4 core={nC}", 0, ex)
                continue
            assert nC >= 3, ex
            p = min(abs(q) for q, _ in core)
            sgn = next(s for q, s in core if abs(q) == p)
            if nO == 1:
                rec(f"|O|=1 core={nC}: max m-p", m - p, ex)
            elif nO == 2:
                assert nC == 4, ex
                if outer[0][1] == outer[1][1]:
                    rec("|O|=2 equal signs: max m-p", m - p, ex)
                else:
                    # alpha = q1-q2, q1 has the sign of the smallest modulus of the core
                    A = 0
                    for q, s in core:
                        A -= s*sgn*(1 if q > 0 else -1 if q < 0 else 1)
                    if A == 0:
                        rec("|O|=2 opposite signs, A'=0: max m-p", m - p, ex)
                    else:
                        rec("|O|=2 opposite signs, A'!=0: max m-2p", m - 2*p, ex)
                        rec("|O|=2 opposite signs, A'!=0: max p", p, ex)
            else:
                assert viol and nC == 3, ex
                o = sgn
                qs = [q for q, s in outer if s == o]
                q3 = [q for q, s in outer if s == -o]
                assert len(qs) == 2 and len(q3) == 1
                q1, q2 = qs
                e = q1 + q2 - q3[0]
                s2 = q1*q1 + q2*q2 - q3[0]**2
                assert 2*(q1 - e)*(q2 - e) == e*e - s2
                others = sorted(abs(q) for q, s in core if s == -o)
                y, z = others[0] - p, others[1] - p
                prod = (q1 - e)*(q2 - e)
                if abs(e) == 3*p + y + z:
                    assert prod == (2*p + y)*(2*p + z)
                    rec("|O|=3, e=+-(3p+y+z): max m-5p", m - 5*p, ex)
                else:
                    good = {p + y + z: y*z, abs(p + y - z): -z*(2*p + y), abs(p + z - y): -y*(2*p + z)}
                    assert abs(e) in good and prod in good.values(), ex
                    rec("|O|=3, other e: max (m-p)/sqrt(p+1)", (m - p)/sqrt(p + 1), ex)
    return name, one, B, dict(stat)


if __name__ == '__main__':
    R = int(sys.argv[1])
    SEX = sextuples(R)
    print(f"R={R}: {len(SEX)} sextuples", flush=True)
    names = ['2 (1,1)', 'golden (1,2)', '(1,3)', '(2,2) sqrt2', 'plastic (2,3)', 'tribonacci (1=B^-1+B^-2+B^-3)', '1+sqrt2', 'golden^2', 'pi', 'e^0.5']
    with Pool(8) as pool:
        for name, one, B, st in pool.imap(analyse, [(n, o, R) for n in names for o in (0, 1)]):
            print(f"### {name}  B={B:.6f}  {'one-sided' if one else 'symmetric'}")
            for k in sorted(st):
                c, v, ex = st[k]
                print(f"   {k}: {v:.3f}   ({c} cases)  at +{ex[0]} -{ex[1]} L={ex[2]} m={ex[3]}")
            sys.stdout.flush()
