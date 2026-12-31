"""Random search for the extremal distances used in the cases II.1(a),(b), III.1 and in Lemma 6.1 (beta) (all lengths in units of R resp. rho).
Data: x=0, |x'|<=R, |y-x|<=delta/20, |y'-x'|<=delta'/20, |x-x(o)|<=2 delta, |delta-delta'|<=R; ruler points within 2*(radius) of x(o)."""
import random, math
rng = random.Random(1)
def vec(r):
    a = rng.uniform(0, 2*math.pi); return (r*math.cos(a), r*math.sin(a))
def add(*v): return (sum(a[0] for a in v), sum(a[1] for a in v))
def d(a, b=(0, 0)): return math.hypot(a[0]-b[0], a[1]-b[1])
m = dict(a_y=0, a_y1=0, b_y=0, b_y1=0, b_ratio=0, b_y_over_dp=0, iii=0)
for _ in range(2000000):
    R = 1.0
    ext = lambda s: s if rng.random() < .7 else s*rng.random()
    xp = vec(ext(R))
    # case (a): delta, delta' <= 3R
    de = ext(3*R); dp = min(3*R, max(0, de+rng.choice([-1, 1, 0])*R))
    y = vec(ext(de/20)); yp = add(xp, vec(ext(dp/20))); o = vec(ext(2*de))
    m['a_y'] = max(m['a_y'], d(y, o)); m['a_y1'] = max(m['a_y1'], d(yp, o))
    # case (b): one of them > 3R, both >= 2R
    de = 2+rng.expovariate(1/3.); dp = de+rng.uniform(-1, 1) if rng.random() < .3 else de+rng.choice([-1, 1])
    if max(de, dp) > 3 and min(de, dp) >= 2:
        y = vec(ext(de/20)); yp = add(xp, vec(ext(dp/20))); o = vec(ext(2*de))
        m['b_y'] = max(m['b_y'], d(y, o)/de); m['b_y1'] = max(m['b_y1'], d(yp, o)/de)
        m['b_y_over_dp'] = max(m['b_y_over_dp'], d(yp, o)/dp); m['b_ratio'] = max(m['b_ratio'], de/dp)
    m['iii'] = max(m['iii'], d(vec(ext(R/20)), xp))
print("II.1(a): |y-x(o)|<=6.15:", round(m['a_y'], 4), " |y'-x(o)|<=7.15:", round(m['a_y1'], 4))
print("II.1(b): |y-x(o)|/delta<=2.05:", round(m['b_y'], 4), " |y'-x(o)|/delta<=2.575:", round(m['b_y1'], 4),
      " |y'-x(o)|/delta'<=3.55:", round(m['b_y_over_dp'], 4), " delta/delta'<=1.5:", round(m['b_ratio'], 4))
print("III.1: |y-x'|<=1.05:", round(m['iii'], 4))
