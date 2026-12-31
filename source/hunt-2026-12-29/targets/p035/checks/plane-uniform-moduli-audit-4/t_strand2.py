"""[P] 2.2: (2.4), (2.5), Lemma 2.2, Lemma 2.3 for curves which are not graphs (loops and back-tracking below the size b5*h).
Hypotheses used: A is 1-Lipschitz in the parameter (asserted), and the conclusion of (2.3) for the point s = 0, D <= h <= T (asserted):
|A(s'')-A(s')-(s''-s')m| <= dl|s''-s'| if |s'-s''| >= b5 h, |s'|,|s''| <= KA h/8; |m| = eps'."""
import math, sys, random
import numpy as np
def curve(rng, ep, D, T, KA, b5, dl, ang, npatch):
    m = ep*np.array([math.cos(ang), math.sin(ang)]); am = lambda s: dl*b5*max(D, 8*abs(s)/KA)/4.2
    pts = set(np.linspace(-1.2*T, 1.2*T, 300).tolist()); lo = math.log10(D*b5/50)
    seeds = [0.0]+[rng.choice([-1, 1])*10**rng.uniform(lo, 0) for _ in range(npatch)]
    for c in seeds:
        s = c
        for _ in range(12): pts.add(s); s += 2.1*am(s)/(1-ep)*(1+.3*rng.random())
    pts = sorted(pts); out = [pts[0]]
    for s in pts[1:]:
        if s-out[-1] >= 2.05*am(s)/(1-ep): out.append(s)
    s = np.array(out); s = s-s[np.argmin(np.abs(s))]
    a = np.array([am(x)/1.001 for x in s]); al = np.array([rng.uniform(0, 2*math.pi) for _ in s]); rad = np.array([1.0 if rng.random() < .7 else rng.random() for _ in s])
    # patches of pure back-tracking: alternate the direction
    al = np.where(np.arange(len(s)) % 2 == 0, ang+math.pi, ang)+np.where(np.random.default_rng(rng.getrandbits(30)).random(len(s)) < .5, 0, al)
    return s, np.outer(s, m)+(a*rad)[:, None]*np.stack([np.cos(al), np.sin(al)], 1), m
rng = random.Random(int(sys.argv[1])); v = {k: 0 for k in ('lip', '2.3', '2.4', '2.5', 'L2.2', 'L2.3')}; W = {'D_I/(b5 h)': 0, '|hat x-x|/R': 0}; bt = 0; n23 = 0
for trial in range(int(sys.argv[2])):
    ep = rng.choice([.3, .6]); KA = 128/ep; th0 = .05; b5 = rng.choice([.02, .2]); T = 1.0; D = 2.0**(-rng.randint(1, 9)); dl = rng.choice([1, 20])*th0*ep/100
    ang = rng.uniform(-math.pi/8, math.pi/8)+rng.choice([0, math.pi]); s, A, m = curve(rng, ep, D, T, KA, b5, dl, ang, 60)
    ds = np.abs(s[:, None]-s[None]); dA = A[:, None]-A[None]; v['lip'] += int((np.hypot(dA[..., 0], dA[..., 1]) > ds*(1+1e-9)+1e-15).sum())
    dev = np.hypot(*np.moveaxis(dA-(s[:, None]-s[None])[..., None]*m, -1, 0)); h = D
    while h <= T:
        ok = (np.maximum(np.abs(s)[:, None], np.abs(s)[None]) <= KA*h/8) & (ds >= b5*h); v['2.3'] += int((dev[ok] > dl*ds[ok]*(1+1e-9)).sum()); h *= 2
    lI = D*2.0**rng.randint(1, int(round(math.log2(T/D)))); a = -rng.uniform(0, 1)*lI; b = a+lI; idx = np.flatnonzero((s >= a) & (s <= b)); S = s[idx]; P = A[idx]
    dt = np.abs(P[:, 0][:, None]-P[:, 0][None]); dy = np.abs(P[:, 1][:, None]-P[:, 1][None]); d = np.abs(S[:, None]-S[None])
    dI = np.where(dy > dt/2, d, 0).max(1); v['2.4'] += int((dy > dt/2+dI[:, None]+1e-14).sum())
    bt += bool((np.diff(P[:, 0]*np.sign(math.cos(ang))) < 0).any())
    h = D
    while h <= lI:
        c = np.abs(S) <= KA*h/16; W['D_I/(b5 h)'] = max(W['D_I/(b5 h)'], float((dI[c]/(b5*h)).max())); v['L2.2'] += int((dI[c] > b5*h).sum()); h *= 2
    Y = lambda t: float((P[:, 1]+dI+.5*np.abs(t-P[:, 0])).min())
    df = np.array([Y(t) for t in P[:, 0]])-P[:, 1]; v['2.5'] += int((df < -1e-14).sum()+(df > dI+1e-14).sum())
    R = min(-a, b)*ep/8; j0 = int(np.argmin(np.abs(S)))
    while R >= D:
        n23 += 1
        for t in np.linspace(-R, R, 41):
            q = math.hypot(t, Y(P[j0, 0]+t)-P[j0, 1])/R; W['|hat x-x|/R'] = max(W['|hat x-x|/R'], q); v['L2.3'] += q > 2
        R /= 2
print('RESULT strands: trials', sys.argv[2], 'violations', v, {k: round(x, 4) for k, x in W.items()}, 'instances of L2.3:', n23, 'curves with back-tracking in t:', bt)
