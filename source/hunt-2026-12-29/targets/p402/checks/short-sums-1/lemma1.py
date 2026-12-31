"""Lemma 1: | mu(I_c)^{-1} int_{I_c} e^{if} dmu |, f(y)=sum_{j<=J} b_j ((y-y*)/h)^j, max|b_j|=R.
Random polynomials, and the worst type p=R (s-s0)^J with s0 in Lambda (there the decay cannot be better than R^{-delta/J}). Evidence only."""
import numpy as np
from schottky import G1, G2
rng = np.random.default_rng(5)

def points(G, cell, tau):
    """nodes y and mu-weights on the subcells of I_c of relative size <= tau"""
    word, g, a, lo, hi = cell
    h = hi-lo; ys = []; ws = []
    stack = [(g, a)]
    while stack:
        g, a = stack.pop()
        x = np.array([G.c[a]-G.r[a], G.c[a]+G.r[a]]); y = (g[0, 0]*x+g[0, 1])/(g[1, 0]*x+g[1, 1])
        if abs(y[1]-y[0]) <= tau*h:
            y, w = G.mu_cell((None, g, a)); ys.append(y); ws.append(w)
        else:
            g2 = g@G.mat(a)
            for b in range(G.A):
                if b != G.bar[a]: stack.append((g2, b))
    return np.concatenate(ys), np.concatenate(ws)

for name, G in (('G1', G1), ('G2', G2)):
    cells = [c for c in G.Z(0.02)]
    cells = [cells[i] for i in rng.choice(len(cells), 3, replace=False)]
    print(name, 'delta=%.4f' % G.delta)
    data = {}
    for J in (1, 2, 3, 5, 8):
        row = []; row2 = []
        for R in (1e1, 1e3, 1e5, 1e7, 1e9):
            best = 0; worst = 0
            for cell in cells:
                y, w = points(G, cell, 1.0/(R*J*J)*4); h = cell[4]-cell[3]; w = w/w.sum()
                for it in range(20):
                    ys = y[rng.integers(len(y))]; s = (y-ys)/h
                    b = rng.uniform(-1, 1, J)*10.0**(-rng.uniform(0, 3, J)*rng.integers(0, 2)); b *= R/np.abs(b).max()
                    ph = np.zeros_like(s)
                    for j in range(J, 0, -1): ph = (ph+b[j-1])*s
                    best = max(best, abs((w*np.exp(1j*ph)).sum()))
                s0 = (y[rng.integers(len(y))]-y[0])/h; s = (y-y[0])/h
                # p = R (s-s0)^J / binom: coefficients normalised to max R
                c = np.poly([s0]*J)[::-1]; c0 = np.abs(c[1:]).max()
                worst = max(worst, abs((w*np.exp(1j*R/c0*(s-s0)**J)).sum()))
            row.append(best); row2.append(worst)
        lr = np.log10(np.array([1e1, 1e3, 1e5, 1e7, 1e9]))
        sl = np.polyfit(lr[2:], np.log10(row[2:]), 1)[0]; sl2 = np.polyfit(lr[2:], np.log10(row2[2:]), 1)[0]
        print(' J=%d  random sup:' % J, ' '.join('%.3f' % v for v in row), ' slope %.3f' % sl, ' | (s-s0)^J:', ' '.join('%.3f' % v for v in row2), ' slope %.3f' % sl2, ' (-delta/J=%.3f, claimed exponent at most delta/(4J)=%.3f)' % (-G.delta/J, G.delta/(4*J)))
