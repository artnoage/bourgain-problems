"""R7, Step 4 in all four quadrants, exact.  Start with the real structure on N_1, go once around the circle with one letter s and one letter e per
quadrant (i_q = 0) and compute for each quadrant
 (1) the cycles of the two letters: +-x and +-(2 delta_0 - x) with <delta_0,x> = 1;
 (2) M0 = c_end c_start (letters only), and Mon = c_end' c_start, where c_end' = T c_end T^(-1) is c_end seen through the path beta that passes on
     the inner side of p_1 (T = twist along delta_0);
 (3) the sign of the form a -> <a,-Mon a>.
usage: t08_corner.py"""
from t06_kappa import T, mul, inv, app, state, step, pair, typ, D0, start
TD = T(D0)
def neg(A): return tuple(tuple(-x for x in r) for r in A)
c = start
for n, w in enumerate(["se", "es", "se", "es"]):
    c0 = c; cyc = []
    for l in w:
        r, v = state(c)[:2]
        cyc.append(v if l == 's' else r)
        c = step(c, l)
    x = cyc[0] if pair(D0, cyc[0]) == 1 else tuple(-t for t in cyc[0])
    y = tuple(2*D0[i]-x[i] for i in range(2))
    ok1 = pair(D0, x) == 1 and cyc[1] in (y, tuple(-t for t in y))
    M0 = mul(c, c0)
    ce = mul(mul(TD, c), inv(TD)); Mon = tuple(tuple(int(t) for t in r) for r in mul(ce, c0))
    tw = mul(mul(TD, mul(T(cyc[1]), T(cyc[0]))), TD)
    mT2 = tuple(tuple(int(t) for t in r) for r in neg(inv(mul(TD, TD))))
    form = {a: pair(a, app(neg(Mon), a)) for a in [(1, 0), (0, 1), (1, 1), (2, -3)]}
    print("quadrant", n+1, typ(state(c0)), "->", typ(state(c)), "cycles", cyc, "x, 2d-x:", ok1, "letters only", M0, "Mon", Mon, "= product of twists", Mon == tw, "= -T^-2", Mon == mT2, "<a,-Mon a>", form)
print("back at the start (up to T^N):", app(c, D0) == app(start, D0), c)
