"""Lemma 21.3 for ALL B in (Bmin, inf) for which some signed sum of 3, 4 or 5 powers B^{-j}, 0 <= j <= E, vanishes.
(These are exactly the B for which blocks of diameter <= E can occur.)  Evidence, not proof.
For each B the program lemma213 enumerates all k in R_6 with |indices| <= R and all scales L.
A case is flagged if the maximum of log_B(Pi/x^mu) over the later blocks of m exceeds the maximum over the first ones.
usage: python3 manyB.py E R Bmin
"""
import re
import subprocess
import sys
from itertools import product
from multiprocessing import Pool
from sympy import Poly, factor_list, symbols, ZZ
import mpmath as mp
from run213 import setup

x = symbols('x')
E, R, Bmin = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])


def compositions(dim, K):
    if dim == 0:
        yield ()
        return
    for c in range(-K, K + 1):
        for rest in compositions(dim - 1, K - abs(c)):
            yield (c,) + rest


def factors(c):
    """irreducible factors of sum c_j x^(E-j) with a real root > Bmin"""
    p = Poly(list(c), x, domain=ZZ)
    res = []
    for f, _ in factor_list(p)[1]:
        co = tuple(int(a) for a in f.all_coeffs())
        if len(co) == 1:
            continue
        for r in Poly(f, x).nroots(n=20, maxsteps=200):
            if abs(mp.im(r)) < 1e-12 and mp.re(r) > Bmin:
                res.append((co, float(mp.re(r))))
    return res


def run(arg):
    co, B0 = arg
    if co[0] not in (1, -1):
        # not monic: scaled prime field root still works for the zero test if the leading coefficient is invertible;
        # run213.setup needs a monic polynomial, so reverse the roles by an exact rational root if possible
        return (co, B0, None)
    expr = sum(c*x**(len(co) - 1 - i) for i, c in enumerate(co))
    B, P, beta, f = setup(expr if co[0] == 1 else -expr, B0)
    viol = False
    for y in range(1, 80):
        if B**(-y) < 0.5 - 1e-9:
            break
        for z in range(y, 400):
            v = B**(-y) + B**(-z) - 1
            if abs(v) < 1e-10:
                inv = pow(beta, P - 2, P)
                if (pow(inv, y, P) + pow(inv, z, P) - 1) % P == 0:
                    viol = (y, z)
            if v < -1e-9:
                break
    res = []
    for one in (0, 1):
        mu = 3.0 if one else (1.8 if viol else 2.0)
        out = subprocess.run(['./lemma213', repr(B), str(P), str(beta), str(R), str(one), str(mu)], capture_output=True, text=True).stdout
        bl = [float(t) for t in re.search(r'blocks\): (.*)', out).group(1).split()]
        ex = re.search(r'min of log Pi/log x for m>=R/2: ([\d.]+) at (\S+)', out)
        res.append((mu, bl, float(ex.group(1)) if ex else None, ex.group(2) if ex else None))
    return (co, B, viol, res)


if __name__ == '__main__':
    polys = set()
    for c in compositions(E + 1, 5):
        if c[0] > 0 and 3 <= sum(map(abs, c)) <= 5:
            polys.add(c)
    print(f"E={E}: {len(polys)} polynomials", flush=True)
    with Pool(8) as pool:
        roots = {}
        for lst in pool.imap_unordered(factors, sorted(polys), chunksize=50):
            for co, B0 in lst:
                roots[(co, round(B0, 9))] = B0
        jobs = sorted(((co, B0) for (co, _), B0 in roots.items()), key=lambda t: -t[1])
        print(f"{len(jobs)} different numbers B > {Bmin}, among them {sum(1 for co, _ in jobs if co[0] in (1, -1))} algebraic integers", flush=True)
        flagged = skipped = done = nviol = 0
        worst = {}
        for r in pool.imap(run, jobs, chunksize=2):
            if r[2] is None:
                skipped += 1
                continue
            co, B, viol, res = r
            done += 1
            nviol += bool(viol)
            for one, (mu, bl, ex, at) in enumerate(res):
                first, later = max(bl[:3]), max(bl[3:])
                if later > first + 0.5:
                    flagged += 1
                    print("FLAG", co, round(B, 6), viol, "one-sided" if one else "symmetric", mu, bl, ex, at)
                key = (one, mu)
                if ex and (key not in worst or ex < worst[key][0]):
                    worst[key] = (ex, round(B, 6), co, at)
        print(f"done {done} (with (21.5) violated: {nviol}), skipped (leading coefficient not +-1): {skipped}, flagged: {flagged}")
        for k, v in sorted(worst.items()):
            print("   smallest exponent log Pi/log x for m>=R/2:", "one-sided" if k[0] else "symmetric", "mu =", k[1], ":", v)
