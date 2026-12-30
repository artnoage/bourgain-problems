"""Random tests (floating point, sanity only) of
 (7.1), Lemma 6, Lemma 7, identity (8.1), the tangent/orthogonality statement in Lemma 11,
 the chord-tangent relation dir(x)+dir(y)=2 arg(x-y) and the measure bound for the degenerate set used in the audit's
 own second derivation (Claim A)."""
import numpy as np
rng = np.random.default_rng(11)
cn = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)

class Circ:            # g(z)=a|z|^2+2Re(conj(b) z)+e, |b|^2-ae=1
    def __init__(s, a, b, e): s.a, s.b, s.e = a, b, e
    g = lambda s, z: s.a*np.abs(z)**2+2*np.real(np.conj(s.b)*z)+s.e
    n = lambda s, z: s.a*z+s.b
    def pts(s, m, R):  # m points of the circle in B(0,R) (random)
        if abs(s.a) < 1e-12:
            t = rng.uniform(-R, R, m); return -s.e/2*s.b + 1j*s.b*t
        c, r = -s.b/s.a, 1/abs(s.a); th = rng.uniform(0, 2*np.pi, 40*m); z = c+r*np.exp(1j*th)
        z = z[np.abs(z) < R]; return z[:m]
def circ(c, r): a = 1/r; return Circ(a, -c*a, a*abs(c)**2-1/a)
def through(z1, z2, z3):
    A = np.array([[abs(z)**2, 2*z.real, 2*z.imag, 1] for z in (z1, z2, z3)])
    v = np.linalg.svd(A)[2][-1]; a, bx, by, e = v; q = bx*bx+by*by-a*e
    return Circ(a/np.sqrt(q), (bx+1j*by)/np.sqrt(q), e/np.sqrt(q))

# (7.1)
m1 = 0; lo = 9; hi = 0
for _ in range(3000):
    c = circ(cn(1)[0]*3, 10**rng.uniform(-2, 3)); z = cn(50)*3
    d = np.abs(np.abs(z+c.b/c.a)-1/abs(c.a)); g = c.g(z)
    m1 = max(m1, np.max(np.abs(np.abs(c.n(z))**2-1-c.a*g)/(1+np.abs(c.a*g))))
    lo = min(lo, np.min(np.abs(g)/d)); hi = max(hi, np.max(np.abs(g)/(d*(2+abs(c.a)*d))))
print("(7.1): identity error %.1e, |g|/dist >= %.6f, |g|/(dist(2+|a|dist)) <= %.6f" % (m1, lo, hi))

# Lemma 6: two normalised functions, small at three points with mutual distance >= d; ratio of |g1 -+ g2| to rho d^-4
def lemma6(trials=20000):
    best = 0; W = 4*np.exp(2j*np.pi*np.arange(24)/24)
    for _ in range(trials):
        d = 10**rng.uniform(-2, 0)
        while True:
            w = (rng.uniform(-1, 1, 3)+1j*rng.uniform(-1, 1, 3))*(4 if rng.random() < .5 else min(4, 3*d))/1.5
            if min(abs(w[0]-w[1]), abs(w[0]-w[2]), abs(w[1]-w[2])) >= d and np.abs(w).max() < 4: break
        rho = d**4*10**rng.uniform(-4, -1.5)
        cs = []
        for _l in range(2):      # circle through three points at distance ~ rho from w_i
            cs.append(through(*(w+rho/3*np.exp(2j*np.pi*rng.random(3)))))
        if max(np.abs(cs[0].g(w)).max(), np.abs(cs[1].g(w)).max()) > rho: continue
        e = min(max(np.abs(cs[0].g(W)-s*cs[1].g(W)).max(), np.abs(cs[0].n(W)-s*cs[1].n(W)).max(), abs(cs[0].g(0j)-s*cs[1].g(0j))) for s in (1, -1))
        best = max(best, e/(rho*d**-4))
    return best
print("Lemma 6: max |g1-+g2|/(rho d^-4) over random configurations: %.3f" % lemma6())

# Lemma 7: diameter of the clusters of {|g_C|,|g_C'|<=rho, |Im(n n')|>=phi} in the unit disc, relative to (rho/phi)^{1/4}
def lemma7(trials=3000, m=4000):
    best = 0
    for _ in range(trials):
        c1 = circ(cn(1)[0], 10**rng.uniform(-1.3, 1.5)); p = c1.pts(1, 1.0)
        if len(p) == 0: continue
        # second circle nearly tangent to the first at p
        n = c1.n(p[0]); n /= abs(n); ang = 10**rng.uniform(-2.5, 0); r2 = 10**rng.uniform(-1.3, 1.5)*rng.choice([-1, 1])
        c2 = circ(p[0]+r2*n*np.exp(1j*ang), abs(r2))
        rho = 10**rng.uniform(-7, -2); phi = min(1, 10**rng.uniform(-2, 0)*ang*3)
        z = c1.pts(m, 1.0); z = np.concatenate([z, p+rho*cn(m)/2, c2.pts(m, 1.0)])
        if len(z) == 0: continue
        z = z+rho*rng.uniform(-1, 1, len(z))*np.exp(2j*np.pi*rng.random(len(z)))/2
        ok = (np.abs(z) < 1) & (np.abs(c1.g(z)) <= rho) & (np.abs(c2.g(z)) <= rho) & (np.abs(np.imag(c1.n(z)*np.conj(c2.n(z)))) >= phi)
        z = z[ok]
        if len(z) < 2: continue
        # smallest radius such that two discs centred at points of the set cover it (greedy farthest point)
        z1 = z[0]; z2 = z[np.argmax(np.abs(z-z1))]; z1 = z[np.argmax(np.abs(z-z2))]
        R = np.minimum(np.abs(z-z1), np.abs(z-z2)).max()
        best = max(best, R/(rho/phi)**.25)
    return best
print("Lemma 7: max covering radius/(rho/phi)^(1/4): %.3f" % lemma7())

# (8.1)
u, v, u0, v0 = cn(4, 100000)
U = (u-u0)/(u-v0); V = (v-v0)/(u0-v)
print("(8.1): max error %.1e" % np.max(np.abs(np.log(np.abs(u-v))-np.log(np.abs(u-v0))-np.log(np.abs(u0-v))+np.log(np.abs(u0-v0))-np.log(np.abs(1+U*V)))[np.abs(1+U*V) > 1e-4]))

# Lemma 11: tangent of C2=U^{-1}(l) at x0 is orthogonal to the degenerate direction theta* ; and degenerate direction really degenerates
mx = 0; mxd = 0
for _ in range(2000):
    x0, yJ = cn(2); al = np.exp(1j*rng.uniform(0, np.pi)); w0 = cn(1)[0]*.2
    Ui = lambda w: (w*x0-yJ)/(w-1)                 # inverse of U(y)=(y-yJ)/(y-x0)
    big = np.array([1e6, -1e6]); y = Ui(w0+al*big); tang = np.angle(y-x0)
    theta = np.angle(yJ-x0)+np.pi/2-np.angle(al)
    mx = max(mx, np.max(np.abs(np.cos(tang-theta))))
    # points y,y' on C2, x moving from x0 in direction theta: derivative of log|x-y|-log|x-y'| must vanish at x0
    t = rng.normal(size=2); y, y1 = Ui(w0+al*t); dirv = np.exp(1j*theta)
    der = np.real(dirv/(x0-y))-np.real(dirv/(x0-y1)); mxd = max(mxd, abs(der)/(abs(1/(x0-y))+abs(1/(x0-y1))))
print("Lemma 11: |cos(tangent of C2 at x0, theta*)| <= %.1e ; derivative of the phase in direction theta* <= %.1e (relative)" % (mx, mxd))

# chord-tangent relation and mixed derivative
mx = 0
for _ in range(2000):
    c = circ(cn(1)[0], 10**rng.uniform(-1, 1)); z = c.pts(2, 50)
    if len(z) < 2: continue
    d1, d2 = np.angle(c.n(z))+np.pi/2; mx = max(mx, abs(np.sin(d1+d2-2*np.angle(z[0]-z[1]))))
print("chord-tangent relation: error %.1e" % mx)

# Claim A: measure of the degenerate set for a pair of circles, uniform in the pair. Measures: Cantor measure of dimension delta on arcs
def cantor(n, ratio):     # points of the middle Cantor set on [0,1] with contraction ratio
    x = np.array([.5])
    for _ in range(n): x = np.concatenate([x*ratio, 1-ratio+x*ratio])
    return x
delta = .5; X = cantor(11, 2**(-1/delta))
print("Claim A (delta=%.1f): sup over random and adversarial pairs of circles of (mu x mu)(Z_eta) / eta^(delta/5)" % delta)
for eta in [1e-1, 1e-2, 1e-3, 1e-4]:
    best = 0; bm = 0
    for tr in range(600):
        c1 = circ(cn(1)[0], 10**rng.uniform(-.3, 1.5)); p = c1.pts(1, 2.)
        if len(p) == 0: continue
        n = c1.n(p[0]); n /= abs(n); ang = rng.choice([np.pi/2, 10**rng.uniform(-4, 0)]); r2 = 10**rng.uniform(-.3, 1.5)*rng.choice([-1, 1])
        c2 = circ(p[0]+r2*n*np.exp(1j*ang), abs(r2))
        R1, R2 = 1/abs(c1.a), 1/abs(c2.a); o1, o2 = -c1.b/c1.a, -c2.b/c2.a
        a1 = np.angle(p[0]-o1)+(X-rng.choice([0, .5, rng.random()]))*min(2/R1, 6)*rng.choice([-1, 1]); a2 = np.angle(p[0]-o2)+(X-rng.choice([0, .5, rng.random()]))*min(2/R2, 6)
        x = o1+R1*np.exp(1j*a1); y = o2+R2*np.exp(1j*a2)
        D = x[:, None]-y[None, :]
        Gm = np.abs(np.cos((a1[:, None]+a2[None, :]+np.pi)-2*np.angle(D))) <= eta
        Z = np.mean(Gm & (np.abs(D) > .2)); bm = max(bm, Z); best = max(best, Z/eta**(delta/5))
    print("   eta=%.0e  max measure %.4f   ratio %.3f" % (eta, bm, best))
