"""All pairings (omega_-,S), S in Sigma_-, and (omega_+,S), S in Sigma_+ of a coin; own program."""
import numpy as np
from auditlib import *

GX, GW = np.polynomial.legendre.leggauss(16)

def arcint(q, a, b, which, sing=()):
    """int_a^b |per(v)| (which='v') or |per(r)| ('r') d theta; graded panels towards nearby singular points"""
    # panels: recursive bisection until panel length <= distance to the nearest foreign singularity
    out = 0.0; stack = [(a, b)]; k = 0
    while stack:
        x, y = stack.pop(); L = y-x; k += 1
        need = False
        for s in sing:
            # distance from the panel to the complex singularity s (in the theta-plane)
            d = max(x-s.real, 0, s.real-y); d = abs(complex(d, s.imag))
            if d < 0.7*L and L > 1e-6: need = True
        if need or L > 0.5:
            m = (x+y)/2; stack += [(x, m), (m, y)]; continue
        th = (x+y)/2+L/2*GX
        R, V, g = circ(q, th)
        out += L/2*np.sum(GW*(V if which == 'v' else R))
    return out

class Periods:
    def __init__(self, C, nseg=30):
        K = Coin(C); self.K = K; q = K.q; n = K.r
        xy = K.f_at_mid(nseg)
        self.xy = [(round(2*a[0])/2, round(2*a[1])/2) for a in xy]
        self.err = max(max(abs(a[0]-b[0]), abs(a[1]-b[1])) for a, b in zip(xy, self.xy))
        N = {}; G = {}
        for i in range(n):
            if K.type[i] == 'N': N[1 if self.xy[i][0] > 0 else 2] = i
            if K.type[i] == 'G': G[1 if self.xy[i][1] > 0 else 2] = i
        self.N = N; self.G = G
        # index of the letters is K.real; arc i is between letter i and i+1
        self.J = {('N', k): xy[N[k]][2] for k in N}; self.J.update({('G', k): xy[G[k]][2] for k in G})
        self.Jp = [Jval(q, p, nseg) for p in K.ins]
        # singular points in the theta-plane: real letters and the nonreal levels (theta = -i log w)
        logs = [-1j*np.log(p) for p in K.ins]; logs = logs+[np.conj(x) for x in logs]
        letters = list(K.real)
        allsing = [complex(x) for x in letters]+logs
        allsing = [s+2*np.pi*k for s in allsing for k in (-1, 0, 1, 2)]
        def arc(i, which):
            a, b = K.arcs[i % n]
            sg = [s for s in allsing if abs(s-a) > 1e-9 and abs(s-b) > 1e-9]
            return arcint(q, a, b, which, sg)
        self.minus = {}; self.plus = {}
        self.quad = {}           # i_q of the quadrants, label (k,j)
        for sgn, Ph, l, which, tab, part in (('-', N, 's', 'v', self.minus, 'real'), ('+', G, 'e', 'r', self.plus, 'imag')):
            for k in (1, 2):
                i = Ph[k]; nm = 'N' if sgn == '-' else 'G'
                Jk = getattr(self.J[nm, k], part)
                tab['h', k] = 2*abs(Jk)
                tab['b', k] = arc(i, which)
                # clockwise neighbour a_k: arc i-1 between letters i-1, i ; counterclockwise c_k: arc i+1
                if K.letter[(i-1) % n] == l: tab['a', k] = arc(i-1, which)
                if K.letter[(i+2) % n] == l: tab['c', k] = arc(i+1, which)
                for m, jp in enumerate(self.Jp): tab['R', m, k] = 2*abs(Jk-getattr(jp, part))
        self.P = len(K.ins); self.r = n

def gram_check(tab, P):
    """returns dict: V from b_2, V from b_1 (if no index or exactly one index is empty), coordinates"""
    n = tab['h', 1]+tab['h', 2]
    nn = [tab['R', i, 1]+tab['R', i, 2] for i in range(P)]
    e_n = max([abs(x-n)/n for x in nn]+[0])
    t = [tab['R', i, 1]/n for i in range(P)]
    if ('a', 1) in tab: t.append(tab['a', 1]/n)
    if ('c', 1) in tab: t.append(tab['c', 1]/n)
    if ('a', 2) in tab: t.append(1-tab['a', 2]/n)
    if ('c', 2) in tab: t.append(1-tab['c', 2]/n)
    t0 = tab['h', 1]/n; b1 = tab['b', 1]/n; b2 = tab['b', 2]/n
    empt = 4-len(t)
    # (3.7): b1 = b2 + 2 - 2 t0 - (1/2) sum t
    rest = 2*(b2+2-2*t0-b1)-sum(t)         # sum of the t_i over the empty indices
    res = dict(n=n, e_n=e_n, t0=t0, t=list(t), b1=b1, b2=b2, empty=empt, rest=rest)
    if empt == 0:
        X2 = 2*b2+2-(2*t0**2+0.5*sum(x*x for x in t))
        res.update(V=n*n*X2, X2=X2, e37=rest)
    elif empt == 1:
        t.append(rest); res['t'] = list(t)
        X2 = 2*b2+2-(2*t0**2+0.5*sum(x*x for x in t))
        res.update(V=n*n*X2, X2=X2, e37=None)
    else:
        res.update(V=None, X2=None, e37=None)
    return res

def area_V(q, ins, real, n=160):
    """V = 4 int_{|w|<1} A d^2w (A = area of the lattice of g2,g3); simple polar rule, only few digits"""
    rx, rw = np.polynomial.legendre.leggauss(n)
    rho = (rx+1)/2; rw = rw/2; M = 4*n; th = 2*np.pi*(np.arange(M)+0.5)/M
    s = 0
    for r, c in zip(rho, rw):
        w = r*np.exp(1j*th); g2, g3 = g23(q, w)
        A = np.empty(M)
        for i in range(M):
            a, b = lattice(g2[i], g3[i]); A[i] = (np.conj(a)*b).imag
        s += c*r*np.sum(A)*2*np.pi/M
    return 4*s
