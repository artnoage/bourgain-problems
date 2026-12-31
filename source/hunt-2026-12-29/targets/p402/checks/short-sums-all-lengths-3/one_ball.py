"""Theorem 3, purely vertical phase P(v,t)=R t and the mixed phase R(v_1+t)/2: |sum chi((Z_g-y)/h) phi(eta_g/s) e^{iP}| / sum chi phi in one ball.
Evidence, no proof."""
from groups import *
def bump(x): return np.where(np.abs(x) < 1, np.exp(1-1/np.maximum(1-np.minimum(x*x, 1), 1e-300)), 0)
def chi(r): return np.where(r <= 1, 1, np.clip(2-r, 0, 1)**2*(3-2*np.clip(2-r, 0, 1)))       # 1 on |v|<=1, 0 for |v|>=2
def phi(u): return bump(np.log(u)/np.log(2))
S = packing(8); o1 = (-0.4+0.3j, 1.6)
Z, E, M = S.orbit(o1, 1e-3)
for q in range(2):
    y = Z[np.argsort(E)[37*q+5]]
    # a limit point near y: attracting fixed point of a long word
    k = np.argmin(np.abs(Z-y)+E); g = M[k]; P = (0.1+0.2j, 1e-9)
    for _ in range(40): P = act(g, P)
    y = P[0]; h = 0.08
    for ratio in (30, 100, 300, 1000, 3000):
        s = h/ratio
        Zb, Eb, _ = S.orbit(o1, s/2, ball=(y, 2*h))
        w = chi(np.abs(Zb-y)/h)*phi(Eb/s); k = w > 0
        w, v, t = w[k], ((Zb[k]-y)/h), (Eb[k]/s)**2
        out = []
        for a, b in ((1, 3), (3, 10), (10, 30), (30, 100), (100, 300)):
            if b > ratio: continue
            R = np.arange(a, b, 0.02*a+0.02)
            V = max(np.abs(np.exp(1j*np.outer(R, t))@w).max()/w.sum(), 0)
            V2 = max(np.abs(np.exp(0.5j*np.outer(R, t+(v*np.exp(-1j*f)).real))@w).max()/w.sum() for f in np.linspace(0, np.pi, 7)[:-1])
            out.append("R in [%d,%d]: %.3f %.3f" % (a, b, V, V2))
        print("ball %d h/s=%d terms %d  " % (q, ratio, len(w))+"; ".join(out), " 1/sqrt(N) %.3f" % (np.sqrt((w**2).sum())/w.sum()), flush=True)
