"""Numerical test of Theorem B (Section 3 of RESULT.md), two levels of the construction with TOY parameters
(the divisibility relations r_1 p_1 | q_2 | r_2, q_1 | r_1 hold exactly, the growth conditions only partly).
All phases are computed with exact integers.
"""
import numpy as np
from fractions import Fraction as Fr
rng = np.random.default_rng(7)

p1, q1 = 17, 8
r1 = q1*40                       # q1 | r1
p2 = 1009
q2 = r1*p1                       # r1 p1 | q2   (toy: smallest multiple)
r2 = q2*4*p2*p2                  # q2 | r2, large
print("p1,q1,r1,p2,q2,r2 =", p1, q1, r1, p2, q2, r2)
Ncell = q2*p2                    # cells of v_2; also a refinement of the cells of v_1 (q1 p1 | q2)
assert Ncell % (q1*p1) == 0
idx = np.arange(Ncell, dtype=np.int64)
v2 = ((idx % p2)**2) % p2
idx1 = idx // (Ncell//(q1*p1))
v1 = ((idx1 % p1)**2) % p1
# E = [0,1] minus neighbourhoods of the grid points; relative radius rho*(cell length) at level 2, level 1 as in the text
rho1 = Fr(1, 2**4)/(q1*p1); rho2 = Fr(1, 2**5)/(q2*p2)
left = idx/Ncell
g1 = np.round(left*(q1*p1))/(q1*p1)
mid = (idx+0.5)/Ncell
keep = np.abs(mid-np.round(mid*(q1*p1))/(q1*p1)) > float(rho1)     # level 1 removal (up to one cell)
frac2 = 1-2*float(rho2)*Ncell                                      # portion of each cell kept in level 2
wE = keep*frac2
measE = wE.mean()
print("|E| ~", measE)

# ---------- S(lambda,m) for integer m through FFT, lambda arbitrary real -----------
# phases: lambda*phi_1 = lambda v1/(r1 p1), lambda*phi_2 = lambda v2/(r2 p2); lambda given by exact fraction
def phase(lam, v, den):
    # table over residues
    vals = np.unique(v)
    tab = np.zeros(vals.max()+1)
    for x in vals: tab[x] = float((lam*int(x)/den) % 1)
    return tab[v]
def spectrum(lam):
    ph = phase(lam, v1, r1*p1)+phase(lam, v2, r2*p2)
    W = wE*np.exp(2j*np.pi*ph)
    F = np.fft.fft(W)/Ncell      # F[m] ~ int e(..)e(-m y) up to the cell factor sinc(m/Ncell) and a phase
    m = np.fft.fftfreq(Ncell, 1/Ncell)
    return m, np.abs(F)*np.abs(np.sinc(m/Ncell))

def report(lam, name):
    m, A = spectrum(lam)
    out = [f"{name:34s} |S(lam,0)|={A[0]:.4f}"]
    for M in (1, 50, 2000, 20000, 200000):
        out.append(f"M={M}: {A[np.abs(m)>=M].max():.4f}")
    print("  ".join(out))
print("\nsup over |m|>=M of |S(lambda,m)|   (Gauss size p2^-1/2 = %.4f, p1^-1/2 = %.4f)" % (p2**-.5, p1**-.5))
report(Fr(0), "lambda=0")
report(Fr(q2), "lambda=q2  [(**)_1 fails here]")
report(Fr(q2*3), "lambda=3q2")
report(Fr(r2), "lambda=r2 (t_2=1/p2)")
report(Fr(5*r2), "lambda=5r2")
report(Fr(r2*p2, 3), "lambda=r2p2/3")
report(Fr(r1), "lambda=r1 (t_1=1/p1)")
for k in range(6):
    e = rng.uniform(np.log(1.0), np.log(float(r2*p2)))
    lam = Fr(int(np.exp(e)*1000), 1000)
    report(lam, f"random lambda={float(lam):.3e}")

# scan for the largest value with |m|>=2000 (integers m) over many lambda
best = (0, None)
for k in range(150):
    e = rng.uniform(np.log(float(q2)), np.log(float(r2*p2)))
    lam = Fr(int(np.exp(e)))
    if k % 3 == 0: lam = Fr(q2)*int(lam/q2+1)
    m, A = spectrum(lam)
    v = A[np.abs(m) >= 2000].max()
    if v > best[0]: best = (v, float(lam))
print("scan 150 lambdas: sup_{|m|>=2000} =", best)

# ---------- (3.5): T_w(F_2,G_2)(x) versus I_0 c_2(-q_2 x) ------------------
def T(x, K, n=40000):
    """x = Fraction. y = -x + j/q2 + th/(q2 K), j random, th uniform; exact arithmetic for the phases."""
    tot = 0j; cnt = 0
    den = 2**60
    for _ in range(n):
        j = int(rng.integers(-1, 2*q2+1)); th = Fr(int(rng.integers(0, den)), den)
        y = -x+Fr(j, q2)+th/(q2*K)
        if not (0 <= y < 1): continue
        cnt += 1
        # membership in E (levels 1, 2)
        a = y*q1*p1; d = abs(a-round(a))/(q1*p1)
        if d < rho1: continue
        a = y*q2*p2; d = abs(a-round(a))/(q2*p2)
        if d < rho2: continue
        V1 = (int(p1*((q1*y) % 1))**2) % p1; V2 = (int(p2*((q2*y) % 1))**2) % p2
        phi = Fr(V1, r1*p1)+Fr(V2, r2*p2)
        if ((q2*(x+y+phi)) % 1) < Fr(1, K):
            tot += np.exp(2j*np.pi*float((r2*phi) % 1))
    return tot/cnt
print("\n(3.5): K = k p2 with k=20")
I0 = measE
for _ in range(8):
    x = Fr(int(rng.integers(0, 2**60)), 2**60)
    c = np.exp(2j*np.pi*((int(p2*((-q2*x) % 1))**2) % p2)/p2)
    t = T(x, 20*p2, 4000)
    print(f"x={float(x):.6f}  T={t:.4f}  I0*c2(-q2 x)={I0*c:.4f}  |diff|={abs(t-I0*c):.4f}")
