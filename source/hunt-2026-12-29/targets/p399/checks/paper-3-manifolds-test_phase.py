"""Formulas of Section 7.4 and 7.6 (theta, vartheta, its derivatives; case (4) for orthogonal circles)."""
import mpmath as mp, random
mp.mp.dps = 40
random.seed(3)
def circ(z0, r, s, orient=1):  # arc length parametrisation
    return z0 + r*mp.e**(1j*orient*s/r)
def Phi(x, y): return mp.log(abs(x-y))
def theta(z1, r1, z2, r2, s, r, o1=1, o2=1):
    x = circ(z1, r1, s, o1); y = circ(z2, r2, r, o2)
    xp = 1j*o1*(x-z1)/r1; yp = 1j*o2*(y-z2)/r2
    return mp.re(xp*yp/(x-y)**2)
def vth(z1, r1, z2, r2, s, r, o1=1, o2=1):
    x = circ(z1, r1, s, o1); y = circ(z2, r2, r, o2)
    xp = 1j*o1*(x-z1)/r1; yp = 1j*o2*(y-z2)/r2
    return mp.arg(xp*yp/(x-y)**2)
def g(z0, r, z): return (abs(z-z0)**2-r**2)/r
err = 0
for _ in range(60):
    z1 = mp.mpc(random.gauss(0,1), random.gauss(0,1)); z2 = mp.mpc(random.gauss(0,1), random.gauss(0,1))
    r1 = mp.mpf(random.uniform(.2,2)); r2 = mp.mpf(random.uniform(.2,2)); s = mp.mpf(random.uniform(0,6)); r = mp.mpf(random.uniform(0,6))
    o1 = random.choice([-1,1]); o2 = random.choice([-1,1])
    x = circ(z1,r1,s,o1); y = circ(z2,r2,r,o2)
    if abs(x-y) < .1: continue
    num = mp.diff(lambda a,b: Phi(circ(z1,r1,a,o1), circ(z2,r2,b,o2)), (s,r), (1,1))
    err = max(err, abs(num-theta(z1,r1,z2,r2,s,r,o1,o2)))
    v = vth(z1,r1,z2,r2,s,r,o1,o2)
    err = max(err, abs(mp.cos(v)/abs(x-y)**2-theta(z1,r1,z2,r2,s,r,o1,o2)))
    if abs(abs(v)-mp.pi) < 1e-6: continue
    dv = mp.diff(lambda a: vth(z1,r1,z2,r2,a,r,o1,o2), s); dw = mp.diff(lambda a: vth(z1,r1,z2,r2,s,a,o1,o2), r)
    err = max(err, abs(abs(dv)-abs(g(z1,r1,y))/abs(x-y)**2), abs(abs(dw)-abs(g(z2,r2,x))/abs(x-y)**2))
print("max error of (7.x) theta = d_s d_r Phi = cos(vth)/|x-y|^2, |d_s vth| = |g_{S1}(y)|/|x-y|^2:", mp.nstr(err, 5))

# orthogonal circles: |z2-z1|^2 = r1^2+r2^2
for _ in range(5):
    z1 = mp.mpc(random.gauss(0,1), random.gauss(0,1)); r1 = mp.mpf(random.uniform(.5,2)); r2 = mp.mpf(random.uniform(.5,2))
    z2 = z1 + mp.sqrt(r1**2+r2**2)*mp.e**(1j*random.uniform(0,6))
    # intersection points
    d = abs(z2-z1); u = (z2-z1)/d; a = (r1**2-r2**2+d**2)/(2*d); hh = mp.sqrt(r1**2-a**2)
    p, q = z1+a*u+1j*hh*u, z1+a*u-1j*hh*u
    s0 = r1*mp.arg((p-z1)/r1); r0 = r2*mp.arg((q-z2)/r2)
    F = lambda s, r: theta(z1,r1,z2,r2,s,r)
    t = F(s0,r0); ts = mp.diff(F,(s0,r0),(1,0)); tr = mp.diff(F,(s0,r0),(0,1)); tsr = mp.diff(F,(s0,r0),(1,1))
    # formula of the paper: 2|<n_{S1}(y), y'>|/|x-y|^4
    y = q; nS1 = (y-z1)/r1; yp = 1j*(y-z2)/r2
    f = 2*abs(mp.re(mp.conj(nS1)*yp))/abs(p-q)**4
    # theta vanishes along S1 x {y}
    m = max(abs(F(s0+k*0.05, r0)) for k in range(-10,11))
    print("orth.: theta, th_s, th_r =", mp.nstr(t,3), mp.nstr(ts,3), mp.nstr(tr,3), " |th_sr| =", mp.nstr(abs(tsr),10), " formula:", mp.nstr(f,10), " max|theta(s',r0)|:", mp.nstr(m,3))
# random pairs: min over W of max(|theta|,|th_s|,|th_r|,|th_sr|)
