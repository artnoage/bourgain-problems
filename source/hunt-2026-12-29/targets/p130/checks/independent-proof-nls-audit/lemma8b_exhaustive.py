"""Lemma 8(b), exhaustive: all ell with |ell|_1 = 4 (labels <= 60) and 6 (labels <= 16), sum ell_j = 0 and |sum ell_j j^2| <= 1/4+|ell|_1/4
(necessary for |ell.omega| <= 1/4): largest label <= 2 d max(1,nu_3)^2 with d=|ell|_1 ?  Report the worst ratio."""
import itertools
def run(k, J):
    n = 0; worst = (0, None); bad = 0
    from collections import defaultdict
    by = defaultdict(list)
    for c in itertools.combinations_with_replacement(range(1, J+1), k): by[sum(x*x for x in c)].append(c)
    keys = sorted(by); lim = (1+2*k)/4
    for s in keys:
        for ds in range(-int(lim), int(lim)+1):
            for a in by[s]:
                for b in by.get(s+ds, ()):
                    if set(a) & set(b): continue
                    nu = sorted(a+b, reverse=True); n += 1
                    r = nu[0]/(2*2*k*max(1, nu[2])**2); bad += r > 1
                    if r > worst[0]: worst = (r, (a, b))
    print(f"|ell|_1={2*k}, labels<={J}: {n} near-resonant ell, violations {bad}, worst ratio {worst}")
run(2, 60); run(3, 16)
