"""
Experiment I (evidence only).  Lemma 13.1 / 13.6: adversarial search for THREE disjoint bad intervals.
For real e in the spectrum, at gap edges and in gaps, minimise over theta:  third largest loss among disjoint windows [n-m,n+m], |n|<=M'.
theta is chosen adversarially: near every local maximum of the loss of W_0 (phases of bad windows), refined, then also at theta - n omega.
"""
import numpy as np
om = (np.sqrt(5)-1)/2; tp = 2*np.pi
v = lambda x: 4*(np.cos(tp*x)+.15*np.cos(2*tp*x+.9))
def blocks(theta, e, m):                       # loss_{[-m,m]}(theta,e) for an array of phases
    n = len(theta); M = np.zeros((n, 2, 2)); M[:, 0, 0] = M[:, 1, 1] = 1; lg = np.zeros(n)
    for k in range(-m, m+1):
        t = e-v(theta+k*om); a = t[:, None]*M[:, 0]-M[:, 1]; M[:, 1] = M[:, 0]; M[:, 0] = a
        if k % 8 == 0: r = np.abs(M).max((1, 2)); M /= r[:, None, None]; lg += np.log(r)
    return lg+np.log(np.linalg.norm(M, 2, (1, 2)))
def L(e, n=6000, nx=64):
    th = (np.arange(nx)+.37)/nx; a = blocks(th, e, n//2).mean(); b = blocks(th, e, n//8).mean(); return (a-b)/((2*(n//2)+1)-(2*(n//8)+1))
q, p = 987, 610; n = np.arange(q)
per = lambda s: np.linalg.eigvalsh(np.diag(v(.2/q+n*p/q))+np.diag(np.ones(q-1), 1)+np.diag(np.ones(q-1), -1)+s*(np.eye(q, k=q-1)+np.eye(q, k=1-q)))
ev = per(1); gaps = np.diff(ev); order = np.argsort(-gaps)[:10]
def tops(theta, e, m, Mp, Le, k=4):
    ns = np.arange(-Mp, Mp+1); ls = (2*m+1)*Le-blocks(theta+ns*om, e, m); out = []
    for _ in range(k):
        i = ls.argmax(); out.append((ls[i], ns[i])); ls = np.where(abs(ns-ns[i]) <= 2*m, -9, ls)
    return out
def attack(e, m, Mp, tag):
    Le = L(e); G = 40000; th = np.arange(G)/G; ls = (2*m+1)*Le-blocks(th, e, m); worst = None
    idx = [i for i in range(G) if ls[i] >= ls[i-1] and ls[i] > ls[(i+1) % G] and ls[i] > 4]
    for i in idx:
        lo, hi = th[i]-1/G, th[i]+1/G
        for _ in range(11):
            g = np.linspace(lo, hi, 41); l2 = (2*m+1)*Le-blocks(g, e, m); j = l2.argmax(); w = (hi-lo)/20; lo, hi = g[j]-w, g[j]+w
        T = tops(g[j], e, m, Mp, Le)
        if worst is None or T[2][0] > worst[2][0]: worst = T
    if worst is None: print("%-26s e=%+.6f L=%.4f  no phase with loss > 4 (largest loss %.1f)" % (tag, e, Le, ls.max())); return 0
    print("%-26s e=%+.6f L=%.4f  peaks=%d  worst theta: losses (site) of the four worst disjoint windows: %s" % (tag, e, Le, len(idx), "  ".join("%.1f(%d)" % (a, b) for a, b in worst)))
    return worst[2][0]
for m, Mp in ((16, 200), (30, 600)):
    print("m=%d, |n|<=%d, 2 log(2M') = %.1f, m^{1/2}=%.1f" % (m, Mp, 2*np.log(2*Mp), m**.5)); mx = 0
    for i in order[:6]:
        a, b = ev[i], ev[i+1]; k = i+1; lab = min((abs((k*1.0/q-j*p/q+.5) % 1-.5), abs(j), j) for j in range(-60, 61))[2]
        for t, nm in ((.5, "centre"), (.02, "near edge"), (0.0, "edge")): mx = max(mx, attack(a+t*(b-a), m, Mp, "gap k=%d %s" % (lab, nm)))
    for j in (37, 201, 333, 480, 555, 700, 811, 940): mx = max(mx, attack(ev[j], m, Mp, "spectrum #%d" % j))
    print("   largest THIRD loss found: %.2f" % mx)
