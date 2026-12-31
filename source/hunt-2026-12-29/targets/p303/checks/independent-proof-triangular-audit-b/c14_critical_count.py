# Interface Section 4 <-> 6: for random parameters of every type list ALL critical zeros (solutions of (3.3)) and check that the
# coin is regular (for each z at most one critical zero, nondegenerate), and that the number of critical zeros depends only on the type.
# Auditor B.  u in [-pi,pi]: lambda = r0 sin u, sigma_0 = r0 cos u, sigma_j = eps_j sqrt(r_j^2-lambda^2); sin Theta = V = sum sigma_j, cos Theta = K >= 0
# (the other choice of Theta is the same critical zero).  Equation: sum phi_j - Theta = beta mod 2 pi. End points |V| = 1 are located by bisection.
import numpy as np, sys
sys.argv=[sys.argv[0],'0','0','99']
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0])
from collections import defaultdict, Counter
rng = np.random.default_rng(3)
def crit(r, b, M=6001):
    r = np.array([float(x) for x in r]); b = float(b)
    u = np.linspace(-np.pi, np.pi, M); out = []
    for e1_ in (1,-1):
        for e2_ in (1,-1):
            def parts(u):
                lam = r[0]*np.sin(u); s0 = r[0]*np.cos(u)
                s1 = e1_*np.sqrt(r[1]**2-lam**2); s2 = e2_*np.sqrt(r[2]**2-lam**2)
                return lam, s0, s1, s2, s0+s1+s2
            def P(u):
                lam, s0, s1, s2, V = parts(u); K = np.sqrt(max(1-V*V, 0.0))
                return (K-1j*V)*(lam+1j*s0)*(lam+1j*s1)*(lam+1j*s2)*np.exp(-1j*b)
            V = parts(u)[4]; ins = np.abs(V) <= 1
            pts = []                                            # list of (u, segment id)
            seg = 0; prev = None
            for i in range(M):
                if ins[i]:
                    if i > 0 and not ins[i-1]:
                        a, c = u[i-1], u[i]                     # a outside, c inside
                        for _ in range(60):
                            m = 0.5*(a+c)
                            if abs(parts(m)[4]) <= 1: c = m
                            else: a = m
                        seg += 1; pts.append((c, seg))
                    pts.append((u[i], seg))
                    if i+1 < M and not ins[i+1]:
                        a, c = u[i+1], u[i]
                        for _ in range(60):
                            m = 0.5*(a+c)
                            if abs(parts(m)[4]) <= 1: c = m
                            else: a = m
                        pts.append((c, seg))
            for (ua, sa), (ub, sb) in zip(pts, pts[1:]):
                if sa != sb or ub <= ua: continue
                fa, fb = P(ua).imag, P(ub).imag
                if fa*fb < 0:
                    lo, hi = ua, ub
                    for _ in range(60):
                        m = 0.5*(lo+hi)
                        if P(m).imag*fa > 0: lo = m
                        else: hi = m
                    m = 0.5*(lo+hi)
                    if P(m).real > 0:
                        lam, s0, s1, s2, V1 = parts(m)
                        out.append((np.arcsin(np.clip(V1,-1,1)), lam, (s0,s1,s2), s0*s1+s1*s2+s2*s0))
    return out
res = defaultdict(Counter); mind = defaultdict(lambda: 9.); mine = defaultdict(lambda: 9.)
cnt = Counter(); target = int(60)
types = ('I','A','B','C-','C+','D','E')
while any(cnt[k] < target for k in types):
    r = sorted(rng.uniform(0,1,3))
    if r[1]+r[2] >= 1+r[0]: continue
    rm = [mpf(float(x)) for x in r]
    e1, e2, g = e1e2g(rm); m = e2/(2*g)-(1-e1)**2/(8*g); bmax = acos(max(m, mpf(-1)))
    b = bmax*mpf(rng.uniform())
    t = typ(rm, b)
    if cnt[t] >= target: continue
    cnt[t] += 1
    c = crit(rm, b); res[t][len(c)] += 1
    th = sorted(x[0] for x in c)
    for a, b2 in zip(th, th[1:]): mind[t] = min(mind[t], b2-a)
    mine[t] = min([mine[t]]+[abs(x[3]) for x in c])
for t in types:
    print("%-3s number of critical zeros per value of z^3: %s   min distance of two Theta %.2e   min |eps_2| %.2e" % (t, dict(res[t]), mind[t], mine[t]))
