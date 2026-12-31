"""For r=16 coins: find the integers (m_a1,m_b1,m_c1,mu_1,m_a2,m_b2,m_c2,mu_2) of Lemma 9.6 from the periods.
In the 7-dim space T_- + Q D_- the vector D_- has the products 2m with the classes, and omega_- is orthogonal to D_-:
   m^T G0^+ y = 0,  m^T G0^+ m = -2,  m in the image of G0.
We search integer vectors m with small entries; the identities are then tested with full numerical precision."""
import sys, itertools
import numpy as np
from walk import *
from periods import *
from gram_test import *

names = ['a1', 'b1', 'c1', 'h1', 'a2', 'b2', 'c2', 'h2']
G0 = np.zeros((8, 8))
for o in (0, 4):
    for i in range(3):
        G0[o + i, o + i] = -2
    G0[o, o + 1] = G0[o + 1, o] = G0[o + 1, o + 2] = G0[o + 2, o + 1] = 1
    G0[o + 3, o + 1] = G0[o + 1, o + 3] = 1
    G0[o + 3, o + 3] = -.5
G0[3, 7] = G0[7, 3] = .5
ev = np.linalg.eigvalsh(G0)
print('eigenvalues of G0', np.round(ev, 6), ' signature', (ev > 1e-9).sum(), (ev < -1e-9).sum(), 'kernel', (abs(ev) < 1e-9).sum())
u, s, vt = np.linalg.svd(G0)
ker = vt[-1] / vt[-1][3]
print('kernel vector', np.round(ker, 6))
G0p = np.linalg.pinv(G0)

if __name__ == '__main__':
    seed = int(sys.argv[1]); want = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    done = 0
    while done < want:
        C = normdet(haar(rng))
        w, re, cr = word(C)
        r = len(w)
        if r != 16:
            continue
        F = Fcoef(C)
        th, kinds = arcs(re)
        types = types_from_word(kinds)[0]
        data = [arc_data(F, th, i) for i in range(r)]
        im, re_ = imI(F, th, kinds, types)
        y = []
        for n in [i for i in range(r) if types[i] == 'N']:
            y += [data[(n - 1) % r][0], data[n][0], data[(n + 1) % r][0], 4 * np.pi * abs(im[n])]
        y = np.array(y)
        # search: m = (ma1,mb1,mc1,mu1,ma2,mb2,mc2) , mu2 from m ⊥ ker
        # condition linear in m: L.m = 0 with L = G0p y ; reduce with m . ker = 0
        L = G0p @ y
        rgn = range(-3, 4)
        # meet in the middle
        left = np.array(list(itertools.product(rgn, repeat=4)))
        # eliminate mu2 = -(sum_{i<7} m_i ker_i)/ker_7
        Lr = L[:7] - L[7] * ker[:7] / ker[7]
        lv = left @ Lr[:4]
        right = np.array(list(itertools.product(rgn, repeat=3)))
        rv = -(right @ Lr[4:7])
        order = np.argsort(rv)
        rvs = rv[order]
        hits = []
        tol = 2e-6 * np.linalg.norm(Lr)
        lo = np.searchsorted(rvs, lv - tol); hi = np.searchsorted(rvs, lv + tol)
        for i in np.where(hi > lo)[0]:
            for k in range(lo[i], hi[i]):
                m = np.concatenate([left[i], right[order[k]]]).astype(float)
                mu2 = -(m @ ker[:7]) / ker[7]
                m8 = np.append(m, mu2)
                hits.append((abs(lv[i] - rvs[k]) / np.linalg.norm(Lr), tuple(np.round(m8, 6)), m8 @ G0p @ m8))
        hits.sort(key=lambda h: h[0])
        good = [h for h in hits if abs(h[2] + 2) < 1e-6]
        print('word', w)
        for h in good[:3]:
            print('    resid %.2e  m=%s  m G0^+ m=%.6f' % (h[0], ' '.join('%s:%g' % (n, v) for n, v in zip(names, h[1])), h[2]))
        g2 = [h for h in hits if abs(h[2] + 2) > 1e-6][:2]
        for h in g2:
            print('    (other) resid %.2e m=%s  form=%.6f' % (h[0], h[1], h[2]))
        if good:
            m = np.array(good[0][1])
            G = G0 + np.outer(m, m) / 2
            e = np.linalg.eigvalsh(G)
            print('    signature of G on classes: +%d -%d 0:%d ; G integral on a,b,c: %s; V check %.8f' % (
                (e > 1e-7).sum(), (e < -1e-7).sum(), (abs(e) < 1e-7).sum(),
                np.allclose(2 * G, np.round(2 * G)), y @ np.linalg.pinv(G, rcond=1e-9) @ y))
        done += 1
