# Second derivation of (5.1): W_h = span of the evaluations f -> f(A_lam(w)^T xi, A_lam'(w)^T xi'), w in {a,b}^h, in the dual of P (dim 9).
# Claim: dim W_h is non-decreasing in h, and W_h = P* for h >= 27, all lam != lam', all xi, xi' != 0.
# Exact rational arithmetic; also special values (y=lam-b in {0,+-1,+-2}, lam'=-lam, xi=xi', xi=e1, e2).
from flint import fmpq, fmpq_mat
import itertools, random
random.seed(2)
F = fmpq
def ev(p, pp):
    a, b = p; c, d = pp
    u = [a*a, a*b, b*b]; v = [c*c, c*d, d*d]
    return [x*y for x in u for y in v]
def step(points, la, lap, letters):
    out = []
    for (p, pp) in points:
        for v in letters:
            # A^T = ((e-v,1),(-1,0))
            out.append((((la-v)*p[0]+p[1], -p[0]), ((lap-v)*pp[0]+pp[1], -pp[0])))
    return out
def reduce(points):
    """keep a subset of points whose evaluations form a basis of the span (enough for the recursion W_{h+1} = sum T_v W_h)"""
    keep = []; rows = []
    r = 0
    for q in points:
        M = fmpq_mat(len(rows)+1, 9, [x for row in rows for x in row]+ev(*q))
        if M.rank() > r:
            r += 1; keep.append(q); rows.append(ev(*q))
        if r == 9: break
    return keep
vals = [F(0), F(1), F(-1), F(2), F(-2), F(1, 2), F(-1, 2), F(3, 2), F(3), F(-3), F(5, 7), F(-11, 13), F(1, 1000)]
vecs = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(-1)), (F(2), F(1)), (F(1), F(2)), (F(3), F(-7))]
hist = {}; worst = []; notmono = 0; cnt = 0
for letters in [(F(0), F(1)), (F(1), F(-1)), (F(0), F(3)), (F(2), F(-2)), (F(0), F(1, 5)), (F(1), F(-2))]:
    for la in vals:
        for lap in vals:
            if la == lap: continue
            for xi in vecs:
                for xip in (vecs if (la+lap == 0 or lap-la == 1) else random.sample(vecs, 2)+[xi]):
                    pts = [(xi, xip)]; d = 1; h = 0; dims = [1]
                    while d < 9 and h < 40:
                        pts = reduce(step(pts, la, lap, letters)); h += 1
                        if len(pts) < d: notmono += 1
                        d = len(pts); dims.append(d)
                    cnt += 1
                    hist[h] = hist.get(h, 0)+1
                    if h >= 8: worst.append((h, letters, la, lap, xi, xip, dims))
print('cases', cnt, ' smallest h with W_h = P*: histogram', dict(sorted(hist.items())), ' monotonicity violated:', notmono)
worst.sort(key=lambda t: -t[0])
for w in worst[:8]: print('  h=%d letters=%s lam=%s lam\'=%s xi=%s xi\'=%s dims=%s' % (w[0], [str(x) for x in w[1]], w[2], w[3], [str(x) for x in w[4]], [str(x) for x in w[5]], w[6]))
# comparison: lam = lam', xi = xi' (excluded in Lemma 6): the span stays in a space of dimension 5
for letters in [(F(0), F(1)), (F(1), F(-1))]:
    pts = [((F(1), F(2)), (F(1), F(2)))]; dims = [1]
    for h in range(30):
        pts = reduce(step(pts, F(1, 2), F(1, 2), letters)); dims.append(len(pts))
    print('lam=lam\', xi=xi\': dims', dims)
