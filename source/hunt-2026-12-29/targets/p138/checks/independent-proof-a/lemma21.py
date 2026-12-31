# Exact test of Lemma 2.1 (PROOF.md, Section 2): expansion of (1/2pi) int |u|^{2r} with the mass frozen.
import itertools, sys
from fractions import Fraction
from math import factorial
from collections import defaultdict

def comps(total, nvars):
    if nvars == 1:
        yield (total,); return
    for a in range(total+1):
        for rest in comps(total-a, nvars-1):
            yield (a,)+rest

# polynomials in (M, I_1..I_d): dict {(a, m): coeff}
def padd(p, q, c=1):
    r = defaultdict(Fraction, p)
    for k, v in q.items():
        r[k] += c*v
    return {k: v for k, v in r.items() if v != 0}
def pmul(p, q):
    r = defaultdict(Fraction)
    for (a, m), v in p.items():
        for (b, n), w in q.items():
            r[(a+b, tuple(x+y for x, y in zip(m, n)))] += v*w
    return {k: v for k, v in r.items() if v != 0}

def run(N, r, verbose=True):
    modes = list(range(-N, N+1)); d = len(modes)
    zero = (0,)*d
    al = list(comps(r, d))
    bymom = defaultdict(list)
    for a in al:
        bymom[sum(n*x for n, x in zip(modes, a))].append(a)
    orig = defaultdict(lambda: defaultdict(Fraction))   # k -> {m: coeff}
    fam = {}                                            # (k, m0) -> coeff
    cnt = defaultdict(int)
    for mom, lst in bymom.items():
        for a in lst:
            for b in lst:
                k = tuple(x-y for x, y in zip(a, b)); m = tuple(min(x, y) for x, y in zip(a, b))
                c = Fraction(factorial(r)**2)
                for x in a: c /= factorial(x)
                for x in b: c /= factorial(x)
                orig[k][m] += c
                S = tuple(1 if (kk, mm) == (0, 1) else 0 for kk, mm in zip(k, m))
                m0 = tuple(x-y for x, y in zip(m, S))
                if (k, m0) in fam: assert fam[(k, m0)] == c     # coefficient does not depend on S
                fam[(k, m0)] = c
                cnt[(k, m0)] += 1
    frozen = defaultdict(dict)
    from math import comb
    for (k, m0), c in fam.items():
        t = r - sum(map(abs, k))//2 - sum(m0)
        W = [i for i in range(d) if k[i] != 0 or m0[i] != 0]
        assert cnt[(k, m0)] == comb(d-len(W), t)               # all subsets S of the complement of size t occur
        # power sums
        def unit(i, j):
            v = [0]*d; v[i] = j; return tuple(v)
        p = {}
        for j in range(1, t+1):
            if j == 1:
                q = {(1, zero): Fraction(1)}
            else:
                q = {(0, unit(i, j)): Fraction(1) for i in range(d)}
            for i in W:
                q = padd(q, {(0, unit(i, j)): Fraction(1)}, -1)
            p[j] = q
        e = [{(0, zero): Fraction(1)}]
        for s in range(1, t+1):
            acc = {}
            for j in range(1, s+1):
                acc = padd(acc, pmul(e[s-j], p[j]), Fraction((-1)**(j-1), s))
            e.append(acc)
        term = pmul(e[t], {(0, m0): c})
        frozen[k] = padd(frozen[k], term)
    # check 1: no (0,1)
    bad = [(k, a, m) for k, pol in frozen.items() for (a, m) in pol for kk, mm in zip(k, m) if (kk, mm) == (0, 1)]
    # check 2: identity after M = sum I
    msum = {(0, tuple(1 if i == j else 0 for j in range(d))): Fraction(1) for i in range(d)}
    pw = [{(0, zero): Fraction(1)}]
    for _ in range(r): pw.append(pmul(pw[-1], msum))
    ok = True
    for k in set(orig) | set(frozen):
        back = {}
        for (a, m), v in frozen.get(k, {}).items():
            back = padd(back, pmul(pw[a], {(0, m): v}))
        o = {(0, m): v for m, v in orig.get(k, {}).items() if v != 0}
        if back != o: ok = False
    # low degrees
    deg = defaultdict(set); coefs4 = set(); mx = Fraction(0)
    for k, pol in frozen.items():
        for (a, m), v in pol.items():
            D = sum(map(abs, k)) + 2*sum(m)
            deg[D].add((sum(map(abs, k)), a))
            mx = max(mx, abs(v))
            if D == 4 and sum(map(abs, k)) == 0:
                coefs4.add((tuple(sorted(m)), a, v))
    if verbose:
        print(f"N={N} r={r}: #k={len(frozen)} (0,1)-monomials={len(bad)} identity={ok} degrees={sorted(deg)} deg4,k=0: {coefs4} max|coef|={mx}")
        if 2 in deg: print("   DEGREE 2 PRESENT", deg[2])
    return not bad and ok and 2 not in deg

if __name__ == "__main__":
    allok = True
    for r in (2, 3, 4):
        for N in (1, 2, 3):
            allok &= run(N, r)
    for r in (2, 3):
        for N in (4, 5):
            allok &= run(N, r)
    allok &= run(1, 5); allok &= run(2, 5); allok &= run(1, 6)
    print("ALL OK" if allok else "FAILURE")
