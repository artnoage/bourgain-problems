"""Theorem 1, d=2, group GA: attempts to make |S| large with alpha, beta, z (|z(y)-y|<=2T^{-kappa}) and w adapted to the phase T log|z-w|.
S = sum_a mu(E_a) alpha_a sum_b nu_b beta_b e^{iT log|z_a-w_b|}, cells E_a of diameter <= T^{-kappa}, M = T^{kappa gamma} points w_b of mass 1/M.
Start 'arc': K = circle |x|=R0 orthogonal to the four outer discs (it contains the limit set of the subgroup of the four inversions), w_b on the dual arc of Prop. 2, z_a put on K when dist <= T^{-kappa};
start 'random': w_b random points of the half space at distance >= 0.35 of Lambda;  start 'boundary': w_b in Lambda n D_0 (q=0), z_a in the outer discs.
Then alternating maximisation over alpha, beta (exact) and z, w (random search in discs/balls of radius T^{-kappa})."""
import numpy as np, sys, time
from group2 import Refl, GA
rng = np.random.default_rng(11); G = GA; R0 = (1.2**2*2-1)**0.5
G4 = Refl([1.2+1.2j, -1.2+1.2j, -1.2-1.2j, 1.2-1.2j], [1.0]*4)
print('delta(GA)=%.5f, exponent of the subgroup on the circle K: s_4=%.5f, so alpha(GA) <= delta-s_4 = %.5f' % (G.delta, G4.delta, G.delta-G4.delta), flush=True)

def phases(T, z, w):               # z complex (N), w = (complex position, height)
    d2 = abs(z[:, None]-w[0][None])**2+w[1][None]**2
    return np.exp(0.5j*T*np.log(np.maximum(d2, 1e-300)))
def value(m, E, b): return (m*abs(E@b)).sum()/len(b)
def altab(m, E, b, n=60):
    for _ in range(n):
        s = E@b; a = np.conj(s)/np.maximum(abs(s), 1e-300); t = (m*a)@E; b = np.conj(t)/np.maximum(abs(t), 1e-300)
    return a, b

def optimise(T, rho, m, c, z, w, rounds=6, cand=6):
    M = len(w[0]); E = phases(T, z, w); best = None
    for tr in range(4):
        b0 = np.exp(2j*np.pi*rng.random(M)) if tr else np.ones(M, complex); a, b = altab(m, E, b0); v = value(m, E, b)
        if best is None or v > best[0]: best = (v, a, b)
    v0, a, b = best; w0 = (w[0].copy(), w[1].copy())
    for r in range(rounds):
        cur = abs(E@b)
        for _ in range(cand):       # z_a: anywhere in the disc of radius 2 rho around the cell, or a small step
            if rng.random() < 0.5: zz = c+2*rho*np.sqrt(rng.random(len(c)))*np.exp(2j*np.pi*rng.random(len(c)))
            else: zz = z+rng.choice([1/T, 3/T, 10/T])*(rng.normal(size=len(c))+1j*rng.normal(size=len(c)))
            ok = abs(zz-c) <= 2*rho; zz = np.where(ok, zz, z); n = abs(phases(T, zz, w)@b); k = n > cur; z = np.where(k, zz, z); cur = np.maximum(cur, n)
        E = phases(T, z, w); a, b = altab(m, E, b, 15); cur = abs((m*a)@E)
        for _ in range(cand):       # w_b: in the ball of radius rho around the start
            st = rho*rng.random() if rng.random() < 0.5 else rng.choice([1/T, 3/T, 10/T])
            ww = w[0]+st*(rng.normal(size=M)+1j*rng.normal(size=M))/2; hh = abs(w[1]+st*rng.normal(size=M)/2)
            ok = abs(ww-w0[0])**2+(hh-w0[1])**2 <= rho**2; ww = np.where(ok, ww, w[0]); hh = np.where(ok, hh, w[1])
            n = abs((m*a)@phases(T, z, (ww, hh))); k = n > cur; w = (np.where(k, ww, w[0]), np.where(k, hh, w[1])); cur = np.maximum(cur, n)
        E = phases(T, z, w); a, b = altab(m, E, b, 15)
    return v0, value(m, E, b)

def run(kappa, gamma, Ts):
    out = {}
    for T in Ts:
        rho = T**-kappa; C = G.cells(rho); y, wq = G.quad(C); m = wq.sum(1); c = (y*wq).sum(1)/m; M = max(2, int(round(T**(kappa*gamma)))); N = len(c)
        # arc
        s = R0/abs(c); near = abs(abs(c)-R0) <= 2*rho; z = np.where(near, c*s, c); A0 = (1+R0**2)**0.5
        ph = np.pi/6+(np.arange(M)+0.5)/M*2*np.pi/3; w = ((A0+np.cos(ph))*np.exp(0.3j), np.sin(ph))
        E = phases(T, z, w); pn = m[near].sum(); a = np.where(near, np.conj(E[:, 0]), 0); trivial = abs(((m*a)@E)).mean()
        v = optimise(T, rho, m, c, z, w); out.setdefault('arc', []).append((T, N, M, pn, trivial)+v)
        # random points of the half space
        P = []
        while len(P) < M:
            x = 3*(2*rng.random(400)-1)+3j*(2*rng.random(400)-1); h = 2*rng.random(400)
            dd = np.sqrt((abs(x[:, None]-c[None, ::max(1, N//800)])**2).min(1)+h**2); P += [(p, q) for p, q, d in zip(x, h, dd) if d >= 0.35]
        w = (np.array([p[0] for p in P[:M]]), np.array([p[1] for p in P[:M]])); v = optimise(T, rho, m, c, c.copy(), w); out.setdefault('random', []).append((T, N, M, 0, 0)+v)
        # boundary points
        CC = G.cells(rho); yy, ww = G.quad(CC); mm = ww.sum(1); cc = (yy*ww).sum(1)/mm; inn = abs(cc) < 0.62; p = mm[inn]/mm[inn].sum()
        w = (cc[inn][rng.choice(inn.sum(), size=M, p=p)], np.zeros(M)); far = abs(c) > 0.7; v = optimise(T, rho, m[far], c[far], c[far].copy(), w); out.setdefault('boundary', []).append((T, far.sum(), M, 0, 0)+v)
        for k in out:
            r = out[k][-1]; print('  kappa=%.2f gamma=%.1f %-8s T=%-6d N=%-5d M=%-4d mass near K=%.3f  exact-phase value=%.3f | alpha,beta optimal: %.3f  also z,w: %.3f | N^-1/2=%.3f M^-1/2=%.3f T^(-kappa(delta-s4))=%.3f' % ((kappa, gamma, k)+r+(r[1]**-.5, r[2]**-.5, T**(-kappa*(G.delta-G4.delta)))), flush=True)
    for k, r in out.items():
        r = np.array(r, float); print('  slope in T, %-8s: alpha,beta optimal %.3f ; also z,w %.3f' % (k, np.polyfit(np.log(r[:, 0]), np.log(r[:, 5]), 1)[0], np.polyfit(np.log(r[:, 0]), np.log(r[:, 6]), 1)[0]), flush=True)

if __name__ == '__main__':
    t = time.time()
    for kappa, gamma, Ts in ((0.5, 1.0, (100, 1000, 10000, 100000)), (0.75, 1.0, (100, 1000, 10000)), (0.3, 1.0, (100, 1000, 10000, 100000, 1000000)), (0.5, 0.5, (100, 1000, 10000, 100000))):
        run(kappa, gamma, Ts); print('time %.0f' % (time.time()-t), flush=True)
