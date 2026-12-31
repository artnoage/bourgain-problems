"""Test of the section 'A second construction of rho for torsion-free groups' on G = T^r (r = 1, 2).
Integrals over G are computed with the trapezoidal rule on a grid (exact up to exponentially small aliasing for
these entire functions). lambda maximises the concave function h on the simplex sum lambda = 12 q (multiplicative
ascent, damped). Checked: rho >= 0, sum rho = e^h, (B.2), d_t h = 1-rho(t), 1-rho(t) <= h/(12 q) at the maximum,
h <= q log(48 e)+log 2 (and <= q log(24 e)), a <= 5.57 q; and Ginibre's inequality
 int prod_i (chi_i(y) +- chi_i(z)) dnu dnu >= 0 in the form that is used."""
import itertools, math, numpy as np
from s1_examples import qi_max

def run(name, T, r, n):
    T = [t if isinstance(t, tuple) else (t,) for t in T]
    q = qi_max([tuple(x % 10007 for x in t) for t in T], (10007,)*r)
    g = np.meshgrid(*[2*np.pi*np.arange(n)/n]*r, indexing='ij')
    C = np.array([np.cos(sum(a*b for a, b in zip(t, g))) for t in T])       # Re t on the grid
    c = 12*q; lam = np.full(len(T), c/len(T))
    def ev(lam):
        w = np.exp(-np.tensordot(lam, 1-C, 1)); I = w.mean(); return -math.log(I), w/w.sum()
    for it in range(20000):
        h, p = ev(lam); grad = (p*(1-C)).reshape(len(T), -1).sum(1)          # = 1-rho(t)
        gap = grad.max()*c - lam@grad
        if gap < 1e-9: break
        lam = lam*grad**(.5 if it < 50 else .1); lam *= c/lam.sum()   # damped, larger steps can oscillate
    h, p = ev(lam); grad = (p*(1-C)).reshape(len(T), -1).sum(1)
    rho = np.fft.fftn(p).real; im = abs(np.fft.fftn(p).imag).max()
    ok = [im < 1e-12, rho.min() > -1e-13, abs(rho.sum()/math.exp(h)-1) < 1e-9, lam@grad <= h+1e-9,
          grad.max() <= h/c + 1e-6, h <= q*math.log(48*math.e)+math.log(2), h <= q*math.log(24*math.e), h <= 5.57*q,
          1-grad.max() >= .5]
    # (B.2) on the box where nothing wraps around
    R = n//8; pts = list(itertools.product(range(-R, R+1), repeat=r)) if r == 1 else list(itertools.product(range(-6, 7), repeat=r))
    worst = 9
    for c1 in pts:
        for c2 in pts:
            a = rho[c1]**2*rho[c2]**2
            if a < 1e-9: continue
            b = rho[tuple(x+y for x, y in zip(c1, c2))]*rho[tuple(x-y for x, y in zip(c1, c2))]
            worst = min(worst, b/a)
    ok.append(worst >= 1-1e-6); ok.append(gap < 1e-4)
    print(f"{name}: q={q}, h=a={h:.4f}, a/q={h/q:.3f} (bound {math.log(48*math.e)+math.log(2)/q:.3f}), max(1-rho(t))={grad.max():.4f} <= h/(12q)={h/(12*q):.4f}, "
          f"smallest quotient in (B.2)={worst:.9f}, optimality gap={gap:.1e}, ok={all(ok)}")
    return all(ok)
if __name__ == "__main__":
    r = [run("[1,5]", range(1, 6), 1, 512), run("{1,2,4,8}", [1, 2, 4, 8], 1, 512), run("{1}", [1], 1, 256),
         run("[1,12]", range(1, 13), 1, 1024), run("{3,5,7,11}", [3, 5, 7, 11], 1, 1024),
         run("T_2", [(1, 0), (0, 1), (1, 1), (1, -1)], 2, 128), run("{(1,0),(0,1)}", [(1, 0), (0, 1)], 2, 128),
         run("roots A_2", [(1, 0), (0, 1), (1, -1)], 2, 128), run("{(1,0),(0,1),(2,3),(1,1)}", [(1, 0), (0, 1), (2, 3), (1, 1)], 2, 128)]
    print("all tests ok:", all(r), len(r))
