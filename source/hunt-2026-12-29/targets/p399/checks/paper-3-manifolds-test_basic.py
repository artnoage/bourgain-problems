import numpy as np, mpmath as mp, math
rng = np.random.default_rng(1)
ok = True
def check(name, cond, extra=""):
    global ok
    ok = ok and bool(cond)
    print(("OK   " if cond else "FAIL ") + name, extra)

# ---------- 3.1 equations of circles
def geq(z0, r, sign=1):
    # normalised equation (a,b,e)
    return (sign*1/r, -sign*z0/r, sign*(abs(z0)**2-r*r)/r)
def g(c, z): return c[0]*abs(z)**2 + 2*(np.conj(c[1])*z).real + c[2]
def n(c, z): return c[0]*z + c[1]
bad = 0
for _ in range(20000):
    z0 = rng.normal()+1j*rng.normal(); r = np.exp(rng.normal()); s = rng.choice([-1,1])
    c = geq(z0, r, s); z = rng.normal()*3+1j*rng.normal()*3
    d = abs(abs(z-z0)-r)
    if abs(abs(c[1])**2-c[0]*c[2]-1) > 1e-9*(1+abs(c[1])**2): bad += 1
    if abs(abs(n(c,z))**2-1-c[0]*g(c,z)) > 1e-8*(1+abs(n(c,z))**2): bad += 1
    if not (d*(1-1e-9) <= abs(g(c,z))+1e-12 and abs(g(c,z)) <= d*(2+d/r)*(1+1e-9)+1e-12): bad += 1
    rho = np.exp(rng.normal()); ze = rng.normal()+1j*rng.normal()
    c2 = (rho*c[0], n(c,z), g(c,z)/rho)
    if abs(g(c, z+rho*ze)/rho - g(c2, ze)) > 1e-7*(1+abs(g(c2,ze))): bad += 1
    if abs(n(c, z+rho*ze)-n(c2,ze)) > 1e-8*(1+abs(n(c2,ze))): bad += 1
check("(3.1)-(3.3) normal, gdist, rescale", bad == 0, f"bad={bad}")

# ---------- Lemma 3.6 (JQ)
E = np.concatenate([np.linspace(-0.375, 0.375, 20001), 0.375+np.logspace(-9, 8, 40001)])
Q = 7/(np.sqrt(E+8)+np.sqrt(E+1))
J = np.where(E <= 0.375, 2*np.sqrt(E+0.375), 0.75/(np.sqrt(E+0.375)+np.sqrt(np.maximum(E-0.375,0))))
hull = np.where(E <= 0.375, np.sqrt(E+8)+np.sqrt(E+0.375), np.sqrt(E+8)-np.sqrt(np.maximum(E-0.375,0)))
check("(JQ) |Q|>=|J|/2", (Q >= J/2-1e-12).all(), f"min |Q|/|J| = {np.min(Q/np.maximum(J,1e-300)):.4f}")
check("(JQ) hull<=3|Q|<=6", (hull <= 3*Q*(1+1e-6)).all() and (3*Q <= 6).all(), f"max hull/Q={np.max(hull/Q):.4f}, 3|Q|max={3*Q.max():.4f}")
print("   |Q| at -3/8, 3/8:", 7/(math.sqrt(7.625)+math.sqrt(.625)), 7/(math.sqrt(8.375)+math.sqrt(1.375)))
print("   ratio Q/J at 3/8+:", (7/.75)*math.sqrt(.75)/(math.sqrt(8.375)+math.sqrt(1.375)), " last quotient at 3/8:", (math.sqrt(8.375)+math.sqrt(1.375))/math.sqrt(1.375))
check("8/sqrt(65)<1", 8/math.sqrt(65) < 1, f"{8/math.sqrt(65):.5f}")
# slope estimate on Q: s/r <= 3 L2^{-1/2} whenever |J|>=2 L2 H, r>=L2 H
bad = 0; worst = 0
for _ in range(200000):
    L2 = 65*np.exp(rng.exponential(2)); H = 1.0; r = L2*H*np.exp(rng.exponential(3)); Ee = rng.choice([-0.375+0.75*rng.random(), 0.375+np.exp(rng.normal()*4)])
    j = 2*math.sqrt(Ee+.375) if Ee <= .375 else .75/(math.sqrt(Ee+.375)+math.sqrt(Ee-.375))
    if j*math.sqrt(r*H) < 2*L2*H: continue
    smax = math.sqrt(Ee+8)*math.sqrt(r*H)
    worst = max(worst, smax/r*math.sqrt(L2)); bad += smax/r > 3/math.sqrt(L2)*(1+1e-12)
check("slope on Q <= 3 L2^{-1/2}", bad == 0, f"worst constant {worst:.4f}")

# ---------- (4.x) strip and caps
bad = 0
for _ in range(400000):
    de = rng.random()/16; r = 1.0; th = np.array([1.0, 0.0]); 
    x = rng.uniform(-1.3, 1.3, 2)
    z = 0.5*r*th; r1 = (0.5+2*de)*r; r2 = (0.5+de)*r
    nx = np.linalg.norm(x)
    if np.linalg.norm(x-z) < r1 and nx >= r:
        t = x[0]
        bad += not ((1-2*de-4*de*de)*r < t < (1+2*de)*r)
    # caps
    rad = r*(1+0.5*de*rng.random()); ph = rng.uniform(0, 2*np.pi); X = rad*np.array([np.cos(ph), np.sin(ph)])
    dphi = 2*np.arcsin(de/2)*rng.uniform(-1, 1); T = np.array([np.cos(ph+dphi), np.sin(ph+dphi)])
    bad += not (np.linalg.norm(X-0.5*r*T) < r2+1e-12)
check("(strip),(caps)", bad == 0, f"bad={bad}")
check("strip width 4d+4d^2<=5d for d<=1/16", 4+4/16 <= 5)

# ---------- F_S in Lemma 4.5: bounds with the worst admissible phi^q = (1+5|z|^2/k0^2)^{-2}
bad = 0; worst = 0; worst2 = 0
for _ in range(400000):
    k0 = rng.random()*0.999+1e-3; a = rng.uniform(-1, 1); e = k0*np.exp(rng.exponential(1.5))*rng.choice([-1, 1])
    if 1+a*e < 0: continue
    b = math.sqrt(1+a*e)*np.exp(1j*rng.uniform(0, 2*np.pi))
    # either random zeta or zeta in S^{(2H)} region
    ze = np.exp(rng.normal()*2)*np.exp(1j*rng.uniform(0, 2*np.pi))*k0**rng.random()
    gp = a*abs(ze)**2+2*(np.conj(b)*ze).real+e; gm = a*abs(ze)**2-2*(np.conj(b)*ze).real+e
    dec = (1+5*abs(ze)**2/k0**2)**-2
    v = abs(gp*gm/e**2)*dec
    worst = max(worst, v); bad += v > 1+1e-12
    # small factor
    w = abs(gm)/abs(e)/(2*(1+5*abs(ze)**2/k0**2)); worst2 = max(worst2, w); bad += w > 1+1e-12
check("|F_S|<=1 and |g(-z)|/|e| <= 2(1+5|z|^2/k0^2)", bad == 0, f"worst {worst:.4f}, {worst2:.4f}")

# ---------- constants of Section 8/9
check("tau", abs(-1/1300+1/5200+3/15600+1/10400+3/10400) < 1e-15)
check("8*148*16/15<1300", 8*148*16/15 < 1300, f"{8*148*16/15}")
check("(L): (1/2-19/64)/2 > 1/20 and .35>1/20", (0.5-19/64)/2 > 1/20, f"{(0.5-19/64)/2}")
check("3/4*15/16>0.7", 0.75*15/16 > .7)
# E1 appendix: 2^N>=4(1+2 pi lam), N=ceil(4 pi e(lam+1))
lam = np.linspace(0, 200, 4001)[1:]; N = np.ceil(4*np.pi*np.e*(lam+1))
check("appendix choice of N", ((1-N)*np.log(2)+np.log(1+2*np.pi*lam) <= np.log(.5)).all())
print("ALL OK" if ok else "SOME FAILED")
