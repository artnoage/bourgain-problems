"""Parts (H) and (G) of attack2.py alone: w in the open upper half-plane; nu of smaller dimension. Evidence only."""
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
