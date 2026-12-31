"""Lemma 4 for polynomials of one variable with a multiple zero of the gradient on a line that carries much mass, large R, group GB (d=2).
F = (<e,v>-t)^J (normalised), P = R F, cells refined where R|grad F| diam/h is large.  Expected from the mass of strips: decay at best R^{-alpha/J}."""
import numpy as np, sys, time
from group2 import GB, GA
from lemma34 import chi
rng = np.random.default_rng(17); G = GB

def best_line(G, x0, h):
    C = G.cells(2e-3*h, keep=lambda z, D: abs(z-x0) < 2*h+D); y, w = G.quad(C); v = ((y*w).sum(1)/w.sum(1)-x0)/h; m = w.sum(1); best = None
    for _ in range(4000):
        a, b = v[rng.integers(len(v), size=2)]
        if abs(a-b) < 0.2 or abs(a) > 1.2: continue
        e = 1j*(b-a)/abs(b-a); t = (a*np.conj(e)).real; s = m[(abs((v*np.conj(e)).real-t) < 0.02) & (abs(v) < 1.5)].sum()
        if best is None or s > best[0]: best = (s, e, t)
    return best[1], best[2]

def integral(G, x0, h, e, t, J, R):
    c = max(abs(t)**J, 1.0); s = lambda v: (v*np.conj(e)).real-t          # coefficients of (<e,v>-t)^J are of size ~1 (|t|<=2)
    def tau(z, D):
        a = np.minimum(abs(s((z-x0)/h))+D/h, 4); return h*np.minimum(0.1, 2.0/np.maximum(R*J*a**(J-1)/c, 1e-9))
    C = G.cells(tau, keep=lambda z, D: abs(z-x0) < 2*h+D); tot = 0
    for i in range(0, len(C[0]), 20000):
        y, w = G.quad(tuple(q[i:i+20000] for q in C)); v = (y-x0)/h; tot = tot+(w*chi(v)*np.exp(1j*R*s(v)**J/c)).sum()
    return abs(tot)/h**G.delta, len(C[0])

if __name__ == '__main__':
    t0 = time.time(); Rs = [10.0**j for j in range(1, 9)]
    for h in (1.0, 0.05):
        x0 = [G.limit_point(rng) for _ in range(3)]; L = [best_line(G, x, h) for x in x0]
        # strips around these lines: exponent
        C = [G.cells(3e-5*h, keep=lambda z, D: abs(z-x) < 2*h+D) for x in x0]; rh = 2.0**-np.arange(3, 14, 2); M = []
        for x, (e, t), c in zip(x0, L, C):
            y, w = G.quad(c); v = (y-x)/h; s = abs((v*np.conj(e)).real-t); M.append([(w*((s < r) & (abs(v) < 2))).sum()/h**G.delta for r in rh])
        M = np.max(M, 0); al = np.polyfit(np.log(rh), np.log(M), 1)[0]; print('h=%g: mass of strips of width rho*h around the chosen lines, rho=2^-3..2^-13:' % h, ' '.join('%.3f' % m for m in M), ' slope %.3f' % al)
        for J in (1, 2, 4, 8):
            r = []
            for R in Rs:
                if J == 1 and R > 1e7: break
                r.append(max(integral(G, x, h, e, t, J, R)[0] for x, (e, t) in zip(x0, L)))
            k = min(4, len(r)); print('  J=%d h=%-5g' % (J, h), ' '.join('%.4f' % a for a in r), '  slope over the last %d: %.3f ; -alpha/J=%.3f  time %.0f' % (k, np.polyfit(np.log(Rs[len(r)-k:len(r)]), np.log(r[-k:]), 1)[0], -al/J, time.time()-t0), flush=True)
