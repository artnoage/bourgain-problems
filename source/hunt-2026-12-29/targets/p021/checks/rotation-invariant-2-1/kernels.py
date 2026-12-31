# Section 4: exact checks of (4.1), of the splitting of w_s, of w~_s, of the counting in Lemma 5; numerical test of Lemma 5.
from fractions import Fraction as F
import numpy as np

def w(s, x):
    if s == 0:
        return F(1) if x in (0, 1) else F(0)
    a, b, c = 2**(s-1), 2**s, 2**(s+1)
    x = F(x)
    if x <= a or x >= c: return F(0)
    return (x-a)/(b-a) if x <= b else (c-x)/(c-b)

def tri(x, h): return max(F(0), 1-abs(F(x))/h)

bad = 0
for n in range(0, 1025):
    bad += sum(w(s, n) for s in range(0, 13)) != 1
    bad += sum(1 for s in range(0, 13) if w(s, n) != 0) > 2
for s in range(1, 10):
    h = 2**(s-1)
    for n in range(-5, 2**(s+1)+5):
        bad += w(s, n) != tri(n-2**s, h)+F(1, 2)*tri(n-3*h, h)
for s in range(0, 10):
    for n in range(0, 2**(s+2)+3):
        wt = (w(s-1, n) if s >= 1 else 0)+w(s, n)+w(s+1, n)
        bad += wt*w(s, n) != w(s, n)
        for r in range(0, 12):
            bad += abs(r-s) >= 2 and w(r, n)*w(s, n) != 0
print('exact checks of (4.1), splitting, w~: violations =', bad)

bad = 0
for s in range(1, 8):
    I = set(p for p in range(0, 2**(s+1)) if 2**s < 4*p and p < 2**(s+1))
    for p in range(0, 2**(s+2)):
        for q in range(0, 2**(s+2)):
            if p not in I and q not in I and w(s, p+q) != 0: bad += 1
cnt = max(sum(1 for s in range(1, 20) if 2**s < 4*p and p < 2**(s+1)) for p in range(0, 5000))
print('Lemma 5: pairs outside I_s with w_s(p+q) != 0:', bad, '; largest number of s with p in I_s:', cnt)

G = 2**15
def l1(c, G=G):
    a = np.zeros(G, complex); a[:len(c)] = c
    return np.abs(np.fft.fft(a)).mean()
W = [np.array([float(w(s, n)) for n in range(0, 2**(s+1)+1)]) for s in range(0, 11)]
print('||W_s||_1 for s=0..10:', np.round([l1(x) for x in W], 4), '(bound 1.5; sqrt2 for s=0)')

rng = np.random.default_rng(1)
def ratio(g):
    n1 = l1(g); t = 0
    for s in range(1, 11):
        m = min(len(g), len(W[s])); t += l1(g[:m]*W[s][:m])**2
    return t/n1**2
best = {}
def rec(name, g):
    r = ratio(g); best[name] = max(best.get(name, 0), r)
D = 1024
n = np.arange(D)
for t in range(60):
    u = (rng.normal(size=D//2)+1j*rng.normal(size=D//2))*(1.0+np.arange(D//2))**(-rng.random()*1.5)
    rec('square of random H^2', np.convolve(u, u)[:D-1])
    v = (rng.normal(size=D//2)+1j*rng.normal(size=D//2))*(1.0+np.arange(D//2))**(-rng.random()*1.5)
    rec('product of random H^2', np.convolve(u, v)[:D-1])
for r in np.concatenate([np.linspace(.5, .98, 25), 1-np.logspace(-2, -2.2, 5)]):
    rec('(1-rz)^-2', (n+1)*r**n)
    for a in (1.1, 1.3, 1.6, 2.5, 3.0):
        c = np.ones(D)
        for k in range(1, D): c[k] = c[k-1]*(a+k-1)/k
        rec('(1-rz)^-a', c*r**n)
for K in (8, 32, 128, 500):
    f = np.concatenate([np.arange(1, K+1), np.arange(K-1, 0, -1)]).astype(float)
    rec('shifted Fejer', f)
    e = np.zeros(2**9+1); e[2**np.arange(0, 10)] = 1; rec('lacunary sum', e)
for k in best: print('Lemma 5, max of sum_s ||g*W_s||_1^2/||g||_1^2, %-24s %.3f  (bound 27)' % (k, best[k]))
