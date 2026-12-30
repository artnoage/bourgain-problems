"""Checks for A6 with a Schottky group: |g(z)-g(l)|^2 = |g'(z)||g'(l)||z-l|^2, the lower bound dist(gz,Lambda) >= c|g'(z)| over long words, and
the algebra w u'-u w' = sigma^2 (r2 r1'-r1 r2') for (u,w) = A sigma (r1,r2), det A = 1."""
import numpy as np, sympy as sp, itertools
def hyp(a, b, k):                                    # SU(1,1) hyperbolic element with repelling a, attracting b (|a|=|b|=1), multiplier k
    M = np.array([[b, a], [1, 1]], complex); G = M @ np.diag([np.sqrt(k), 1/np.sqrt(k)]) @ np.linalg.inv(M); return G/np.sqrt(np.linalg.det(G)+0j)
e = lambda t: np.exp(2j*np.pi*t)
g1, g2 = hyp(e(0.5), e(0.0), 40.0), hyp(e(0.75), e(0.25), 40.0); gens = {1: g1, -1: np.linalg.inv(g1), 2: g2, -2: np.linalg.inv(g2)}
act = lambda G, z: (G[0, 0]*z+G[0, 1])/(G[1, 0]*z+G[1, 1]); der = lambda G, z: 1/abs(G[1, 0]*z+G[1, 1])**2
words = [()]; allw = []
for L in range(1, 8):
    words = [w+(s,) for w in words for s in gens if not w or s != -w[-1]]; allw += words
def mat(w):
    G = np.eye(2, dtype=complex)
    for s in w: G = G @ gens[s]
    return G
Ms = [mat(w) for w in allw]; lim = np.array([act(mat(w), e(0.13)) for w in words]); print("words", len(allw), " | |lim|-1 | <=", abs(abs(lim)-1).max())
# compact part of closed disc minus Lambda: points of a grid at distance >= .15 from the limit set, in the fundamental domain (minimal |g'|<=1)
r, t = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 120, endpoint=False)); K = (r*e(t)).ravel(); K = K[np.array([max(der(gens[s], z) for s in gens) <= 1.0001 for z in K])]
d = np.array([abs(lim-z).min() for z in K]); print("points in fundamental domain", len(K), " min dist to Lambda %.3f" % d.min())
worst = 9e9; idt = 0
for G in Ms[:600]:
    for z in K[::7]:
        gz = act(G, z); q = abs(lim-gz).min()/der(G, z); worst = min(worst, q); l = lim[5]
        idt = max(idt, abs(abs(gz-act(G, l))**2/(der(G, z)*der(G, l)*abs(z-l)**2)-1))
print("identity error %.1e ; min dist(gz,Lambda)/|g'(z)| = %.3f" % (idt, worst))
x = sp.symbols('x'); r1, r2, s = [sp.Function(n)(x) for n in ('r1', 'r2', 's')]; a, b, c = sp.symbols('a b c'); dd = (1+b*c)/a
u = s*(a*r1+b*r2); w = s*(c*r1+dd*r2); print("algebra:", sp.simplify(w*sp.diff(u, x)-u*sp.diff(w, x)-s**2*(r2*sp.diff(r1, x)-r1*sp.diff(r2, x))))
