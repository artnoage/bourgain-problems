"""More attempts against Theorem S (evidence only):
 (P) structured: w_l = progressions, i.e. products of a coherent block of n0 points (spacing d>=T^-kappa) and a Cantor set; z_a in its window is chosen by a
     large search so that the first jets of the block are aligned; compare the gain for one block of n0 points with a random block.
 (H) points w in the open upper half-plane (Im w ~ T^-kappa ... 1).
 (G) small gamma: nu lives on a subset of the cells of dimension gamma<delta."""
import numpy as np, sys
from schottky import G1, G2
from attack import attack, best_in_window, setup
rng = np.random.default_rng(17)

def block_gain(T, ka, n0, geometry, K, cells=6):
    """average over cells a of max_{z in window} |mean_l beta_l e^{iT log|z-w_l|}|, beta optimised by alternation; one block of n0 points"""
    d = T**-ka
    if geometry == 'arith': w = 2.0+d*np.arange(n0)
    elif geometry == 'geom': w = 2.0+d*(1.6**np.arange(n0)-1)
    else: w = 2.0+np.sort(rng.random(n0))*min(0.5, d*n0**1.5)
    w = w+0j; zc = -2.0+np.sort(rng.random(cells)); be = np.ones(n0, complex); mu = np.full(cells, 1/cells); nu = np.full(n0, 1/n0); last = 0
    for it in range(8):
        z = np.array([best_in_window(c, d, T, w, nu*be, K) for c in zc])
        M = np.exp(1j*T*np.log(np.abs(z[:, None]-w[None, :]))); v = M@(nu*be); al = np.exp(-1j*np.angle(v)); u = (mu*al)@M
        be = np.exp(-1j*np.angle(u)); val = (nu*np.abs(u)).sum()
        if val < last*(1+1e-3): break
        last = val
    return max(last, val)

print('(P) one block of n0 points, 6 cells, z_a and beta adapted; value 1 = perfect coherence; compare sqrt(log(T^{1-kappa})/n0)')
for ka in (0.5, 0.3):
    for T in (1e4, 1e6, 1e8):
        for n0 in (4, 8, 16, 32, 64):
            K = int(min(200000, 4*T**(1-ka)))
            r = [block_gain(T, ka, n0, g, K) for g in ('arith', 'geom' if 1.6**n0*T**-ka < 1 else 'rand', 'rand')]
            print('  kappa=%.1f T=%.0e n0=%2d  arith %.3f  geom/rand %.3f  rand %.3f   ref %.3f' % (ka, T, n0, r[0], r[1], r[2], np.sqrt(np.log(T**(1-ka))/n0)), flush=True)

print('(H) w in the open upper half-plane, group G1, kappa=1/2')
for T in (1e3, 1e4, 1e5):
    zc, hz, mu, wc, hw, nu = setup(G1, T**-0.5, (0, 1), (2, 3))
    for name, im in (('Im w=T^-kappa*U', T**-0.5*rng.random(len(wc))), ('Im w=U', rng.random(len(wc)))):
        w = wc.real+1j*im
        print('  T=%.0e %-18s alpha,beta: %.4f   +z: %.4f' % (T, name, attack(zc, hz, mu, w, hw, nu, T, 0, 8, 40, 200), attack(zc, hz, mu, w, hw, nu, T, 1, 3, 10, int(min(60000, 6*T**0.5)))), flush=True)

print('(G) small gamma: nu on the cells w of a sub-Cantor set (words in 2 letters), group G1, kappa=1/2')
for T in (1e4, 1e5, 1e6, 1e7):
    Z = [c for c in G1.Z(T**-0.5, first=(2, 3)) if all(x in (2, 3) for x in c[0])]
    w = np.array([(c[3]+c[4])/2 for c in Z])+0j; hw = np.array([c[4]-c[3] for c in Z]); nu = np.full(len(w), 1/len(w))
    zc, hz, mu, _, _, _ = setup(G1, T**-0.5, (0, 1), (2, 3))
    print('  T=%.0e points %d (dimension ~%.2f) cells %d  alpha,beta: %.4f  +z: %.4f   ref sqrt(log T/N)=%.3f' % (T, len(w), np.log(len(w))/np.log(T**0.5), len(zc), attack(zc, hz, mu, w, hw, nu, T, 0, 8, 40, 200), attack(zc, hz, mu, w, hw, nu, T, 1, 3, 10, int(min(60000, 6*T**0.5))), np.sqrt(np.log(T)/len(w))), flush=True)
