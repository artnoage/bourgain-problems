#!/usr/bin/env python3
"""tail(N) and gamma(delta) for finite stages of the maps alpha_- (v1, Theorem B; no (K)) and alpha_+ (1K, Corollary 4; (K)).

beta = v_1(y)/p_1 + v_2(y)/(r_2 p_2),  v_i(y) = floor(p_i {q_i y})^2 mod p_i, E = [0,1), q_1 = 1.
 '-': q_2 = p_1 a      (q_2 beta_1 is an integer)            '+': q_2 = p_1 a + 1   (q_2 beta_1 = v_1/p_1 mod 1)
r_2 is a multiple of p_1 q_2.  Mesh 1/L, L = r_2 p_2 (all values and all cell end points are on the mesh), group Z/(3L).
tail(N): alternating maximisation (a LOWER bound; starts: combs of v1 Section 3.3, shifted combs, random functions).
gamma: maximum over |s| <= delta (grid) and over the comb sets S of Example 3 (several tooth widths, shifts), and over the sets produced
by Steps 3 and 4 of the proof from the best pair (f,g): again a LOWER bound.  Everything is an illustration, not a proof.
"""
import numpy as np, ctypes, sys, time
from math import pi, sqrt
lib = ctypes.CDLL("./cells.so"); c_l = ctypes.c_long; P_ = lambda a: a.ctypes.data_as(ctypes.c_void_p)

class Map:
    def __init__(s, p1, a, p2, sign, mult):
        q2 = p1*a+(1 if sign == '+' else 0); r2 = p1*q2*mult; L = r2*p2; s.q2, s.r2, s.L, s.p1, s.p2 = q2, r2, L, p1, p2
        cuts = sorted(set([L*i//p1 for i in range(p1+1)]+[L*i//(q2*p2) for i in range(q2*p2+1)])); assert L % p1 == 0 and L % (q2*p2) == 0
        A = np.array(cuts[:-1]); B = np.array(cuts[1:]); v1 = (A*p1//L)**2 % p1; v2 = ((A*q2*p2//L) % p2)**2 % p2
        s.a, s.b = A.astype(np.int64), B.astype(np.int64); s.be = (v1*(L//p1)+v2).astype(np.int64); s.v1, s.v2 = v1, v2
        s.nc = len(A); s.M = 3*L; s.xi = np.fft.fftfreq(s.M, d=1/L); s.t = np.arange(s.M)/L
    def nrm(s, F): return sqrt((abs(F)**2).sum()/s.L)
    def T(s, f, g):
        o = np.empty(s.M, complex); lib.T(c_l(s.M), c_l(s.nc), P_(s.a), P_(s.b), P_(s.be), P_(f), P_(g), P_(o)); return o/s.L
    def adj(s, u, h, w):
        o = np.empty(s.M, complex); lib.adj(c_l(s.M), c_l(s.nc), P_(s.a), P_(s.b), P_(s.be), P_(u), P_(h), P_(o), ctypes.c_int(w)); return o/s.L
    def high(s, F, N): G = np.fft.fft(F); G[abs(s.xi) < N] = 0; return np.fft.ifft(G)
    def m(s, S, sh, z0, z1):
        o = np.empty(z1-z0); lib.mS(c_l(s.M), c_l(s.L), c_l(s.nc), P_(s.a), P_(s.b), P_(s.be), P_(S), c_l(z0), c_l(z1), c_l(sh), P_(o)); return o/s.L
    def tail(s, N, f, g, it=40):
        f = f/s.nrm(f); g = g/s.nrm(g); old = 0
        for k in range(it):
            h = s.high(s.T(f, g), N); v = s.nrm(h)
            if v < 1e-12 or (k > 8 and v-old < 1e-5): break
            old = v; f = s.adj(g, h/v, 1); f /= s.nrm(f)
            h = s.high(s.T(f, g), N); h /= s.nrm(h); g = s.adj(f, h, 2); g /= s.nrm(g)
        return s.nrm(s.high(s.T(f, g), N)), f, g
    def gam(s, S, shifts):
        meas = S.sum()/s.L
        if meas == 0: return 0, 0
        z0, z1 = -s.L-s.L//4, s.L+s.L//4; m0 = s.m(S, 0, z0, z1); best = (0, 0)
        for sh in shifts:
            d = s.m(S, int(sh), z0, z1)-m0; v = sqrt((d*d).sum()/s.L/meas)
            if v > best[0]: best = (v, sh/s.L)
        return best

def run(p1, a, p2, mult, seed=0):
    rng = np.random.default_rng(seed)
    for sign in '-+':
        t0 = time.time(); s = Map(p1, a, p2, sign, mult); N = s.q2/2; q2, r2 = s.q2, s.r2
        comb = lambda K, th: ((q2*s.t-th) % 1 < 1/K).astype(complex)
        starts = []
        for K in (p2, 2*p2):
            for j in sorted(set(s.v1))[:3]:
                th = 0 if sign == '-' else j/p1
                starts.append((np.exp(2j*pi*r2*s.t)*comb(K, th), np.exp(-2j*pi*r2*s.t)*comb(K, 0)))
                if sign == '-': break
        for _ in range(3): starts.append((rng.normal(size=s.M)+1j*rng.normal(size=s.M), rng.normal(size=s.M)+1j*rng.normal(size=s.M)))
        for _ in range(2):
            f = np.zeros(s.M, complex); g = np.zeros(s.M, complex); f[rng.integers(s.L, 2*s.L, 3)] = 1; g[rng.integers(s.L//2, s.L, 3)] = 1; starts.append((f, g))
        res = [s.tail(N, f, g) for f, g in starts]; best = max(res, key=lambda r: r[0])
        delta = 2/q2; shifts = sorted(set(int(round(x)) for x in np.linspace(-1, 1, 25)*delta*s.L)-{0})
        G = (0, 0); name = ""
        for K in (p2/2, p2, 2*p2, 4*p2):
            for ph in (0,):
                S = (((q2*s.t) % 1 < 1/K-1e-12) & ((r2*s.t) % 1 < .5-1e-12)).astype(np.uint8); v = s.gam(S, shifts)
                if v[0] > G[0]: G = v; name = "comb K=%g" % K
        # sets produced by the proof (Steps 3, 4) from the best pair
        v0, f, g = best; lvl = np.floor(np.log2(abs(f)+1e-300)); H = np.conj(s.high(s.T(f, g), N)); cand = []
        for j in np.unique(lvl[abs(f) > 1e-3*abs(f).max()]):
            for th in np.arange(6)/6:
                S1 = (lvl == j) & (((np.angle(f)/(2*pi)-th) % 1) <= .5); 
                if S1.sum(): cand.append((abs((s.T(S1.astype(complex), g)*H).sum()/s.L)/sqrt(S1.sum()/s.L), j, th))
        cand.sort(reverse=True); G2 = (0, 0)
        for _, j, th in cand[:3]:
            S1 = ((lvl == j) & (((np.angle(f)/(2*pi)-th) % 1) <= .5)).astype(np.uint8)
            Ts = s.high(s.T(S1.astype(complex), g), N); J = s.adj(S1.astype(complex), np.conj(Ts), 2)    # |J(z')| = |int_E QT*(z'-y) 1_S*(z'+beta)|
            zp = int(np.argmax(abs(J))); v = s.gam(np.roll(S1, -zp), shifts)
            if v[0] > G2[0]: G2 = v
        print("%s p1=%d q2=%d p2=%d r2=%d L=%d cells=%d N=%g: tail >= %.3f  gamma(2/q2) >= %.4f (%s, s=%.4g)  from the proof's sets: >= %.4f   gamma/tail^2=%.3f gamma/tail^3=%.3f [%ds]" %
              (sign, p1, q2, p2, r2, s.L, s.nc, N, best[0], G[0], name, G[1], G2[0], max(G[0], G2[0])/best[0]**2, max(G[0], G2[0])/best[0]**3, time.time()-t0), flush=True)

if __name__ == "__main__":
    for p1, a, p2, mult in ((5, 6, 5, 6), (13, 3, 5, 3), (29, 1, 5, 2), (61, 1, 5, 1)): run(p1, a, p2, mult)
