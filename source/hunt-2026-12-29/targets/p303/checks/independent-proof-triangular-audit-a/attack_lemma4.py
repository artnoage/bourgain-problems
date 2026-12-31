# (1) completeness of (3.3): brute force critical points of the eigenphase sheets on T^2, compared with (3.3)
# (2) Lemma 4 on Haar coins: gaps between critical zeros of one z, nondegeneracy; near-violations must be close to N4/N5
import numpy as np, sys
from coins import *
from scipy.optimize import fsolve
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)

def brute(C, n=24):
    """critical zeros by Newton for (theta,k1,k2) from many starts: g=det(1-zDC)*phase real"""
    dat = inv_data(C); r = dat['r']; al = np.angle(dat['c']); ad = np.angle(dat['delta']); be = dat['beta']
    sols = []
    # unknown x=(Theta,k1,k2); theta = (2Theta-ad)/3
    def G(x):
        Th, k1, k2 = x
        th = (2*Th-ad)/3
        ph = Th-th-al-np.array([-k1-k2, k1, k2])
        c = r*np.cos(ph)
        return np.array([np.sin(Th)-(r*np.sin(ph)).sum(), c[1]-c[0], c[2]-c[0]])
    for a in np.arange(0, 3*np.pi, 3*np.pi/9):
        for b in np.arange(0, TP, TP/8):
            for c in np.arange(0, TP, TP/8):
                x, info, ier, msg = fsolve(G, [a+rng.uniform(-.1, .1), b+rng.uniform(-.1, .1), c+rng.uniform(-.1, .1)], full_output=True, xtol=1e-13)
                if ier == 1 and np.max(np.abs(info['fvec'])) < 1e-10:
                    th = (2*x[0]-ad)/3
                    v = np.exp(1j*np.array([th, x[1], x[2]]))
                    if not any(np.max(np.abs(v-w)) < 1e-6 for w in sols): sols.append(v)
    return sols

mism = 0
for t in range(25):
    C = haar(rng)
    cz = critical_zeros(C, 4000)
    A = [np.array([c['z'], np.exp(1j*c['k'][1]), np.exp(1j*c['k'][2])]) for c in cz]
    B = brute(C)
    # is every brute force solution in A and vice versa
    miss = sum(1 for b in B if not any(np.max(np.abs(a-b)) < 1e-5 for a in A))
    miss2 = sum(1 for a in A if not any(np.max(np.abs(a-b)) < 1e-5 for b in B))
    if miss or miss2: mism += 1; print("coin", t, "numbers", len(A), len(B), "brute not in (3.3):", miss, " (3.3) not in brute:", miss2)
print("completeness test: 25 Haar coins, mismatches:", mism)

NC = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
rows = []
from collections import Counter
num = Counter()
for t in range(NC):
    C = haar(rng); dat = inv_data(C)
    reg = region_data(dat['r'])
    cz = critical_zeros(C, 1200)
    th = np.sort([c['theta'] for c in cz]); num[(reg[0], len(cz)//3)] += 1
    gap = np.min(np.diff(np.append(th, th[0]+TP))) if len(th) > 1 else 9
    me = min(abs(c['eps2']) for c in cz) if cz else 9
    d4 = abs(np.cos(dat['beta'])-dat['vM']) if reg[0] == 'II' else 9
    d5 = 9
    if reg[4] is not None:
        d5 = min(abs(np.exp(1j*dat['beta'])-np.exp(1j*b)) for b in (reg[4], -reg[4], reg[5], -reg[5]))
    rows.append((gap, me, d4, d5, dat['S'], reg[0]))
print("(region, number of critical zeros / 3) -> count:", sorted(num.items()))
rows.sort(key=lambda x: x[0])
print("smallest gaps between critical theta: gap, |cos beta - v_M| (region II)")
for x in rows[:12]: print("  %.2e  %.2e   S=%.3f %s   |eps2|min=%.2e d5=%.2e" % (x[0], x[2], x[4], x[5], x[1], x[3]))
rows.sort(key=lambda x: x[1])
print("smallest |eps2| at critical zeros: |eps2|, distance of beta to +-beta1, +-beta3")
for x in rows[:12]: print("  %.2e  %.2e   S=%.3f %s" % (x[1], x[3], x[4], x[5]))
