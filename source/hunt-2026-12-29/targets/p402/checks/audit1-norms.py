"""norm of B_T on L^2(mu) for adversarial families, all with the same delta; local decay exponents between successive T."""
import numpy as np, time, sys
from psnorm import *
target = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
Tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20
def fam_circle(u, tilt=0.0):          # symmetric triple on the unit circle; tilt pushes a 4th disc off the circle
    c = np.exp(2j*np.pi*np.arange(3)/3)/np.cos(u); r = np.full(3, np.tan(u)); return c, r
def fam_orth(s, a=1.35):              # discs on R (centres +-1) and on iR (centres +-ia); no common orthogonal circle
    return np.array([1, -1, 1j*a, -1j*a]), s*np.array([0.60, 0.60, 0.80, 0.55])
def fam_diag(s, L=1.0, m=3):          # pairs of discs on vertical lines, the pairs arranged on the diagonal
    c = []; 
    for j in range(m):
        z = (j-(m-1)/2)*L*np.exp(1j*np.pi/4)*2.2
        c += [z+0.55j, z-0.55j]
    return np.array(c), s*np.tile([0.5, 0.42], m)
def fam_near(s, eta):                 # four discs centred near the real line, two of them moved off by eta
    return np.array([-3, -1+1j*eta, 1, 3.1-1j*eta]), s*np.array([0.9, 0.8, 0.95, 0.85])
def fam_gen(s):
    return np.array([0, 2+0.3j, 0.7+1.9j, -1.6+1.2j, -0.5-2.0j]), s*np.array([0.8, 0.75, 0.7, 0.72, 0.85])
def tuned(f, lo, hi):
    s = tune(lambda s: delta(*f(s)), lo, hi, target, 30); return f(s), s
fams = [("Fuchsian (circle)", lambda u: fam_circle(u), 0.05, np.pi/3-1e-3)]
fams += [("two orthogonal lines", lambda s: fam_orth(s), 0.05, 0.999)]
for L in (1.0, 3.0): fams += [("vertical pairs on a diagonal L=%g" % L, (lambda L: lambda s: fam_diag(s, L))(L), 0.05, 1.0)]
for eta in (0.0, 0.01, 0.1): fams += [("near Fuchsian eta=%g" % eta, (lambda e: lambda s: fam_near(s, e))(eta), 0.05, 1.05)]
fams += [("generic 5 discs", fam_gen, 0.05, 1.0)]
Ts = 2**np.arange(6, Tmax+1, 2)
print("target delta", target, " T =", list(Ts))
for name, f, lo, hi in fams:
    try: (c, r), s = tuned(f, lo, hi)
    except Exception as e: print(name, "failed", e); continue
    G = Refl(c, r)
    out = []; 
    for T in Ts:
        d, C, R, m = G.ps(min(0.25/T, 0.2*r.min()))
        if len(C) > 14000: break
        K = BT(C, m, T, 0.5*G.gap)
        out.append(norm(K))
    out = np.array(out); ex = -np.diff(np.log2(out))/2
    print("%-36s s=%.4f delta=%.4f gap=%.3f N=%d" % (name, s, d, G.gap, len(C)))
    print("     norms    ", " ".join("%.4f" % x for x in out))
    print("     exponents", " ".join("%.3f" % x for x in ex), flush=True)
