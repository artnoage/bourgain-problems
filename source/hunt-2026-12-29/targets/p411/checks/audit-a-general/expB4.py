import numpy as np, sys, io, contextlib
sys.path.insert(0, '.')
src = open('expB2.py').read().split("m = 24")[0].replace('default_rng(5)', 'default_rng(11)').replace('len(cases) >= 6', 'len(cases) >= 16')
exec(src)
def analyse(th0, e0, m, pts):
    # blocks as in 13.4: choose the good side blocks
    def loss(e, a, b, z): A, lg = M(z, e, a, b); return (b-a+1)*(expA.lyap(e, 0.12, n=300, nx=300)-tp*0.12 if False else L0)-(lg+np.log(np.linalg.norm(A, 2)))
    L0 = expA.lyap(e0, 0.0, n=400, nx=600)
    print("theta0=%.6f e0=%.6f L=%.4f  loss of windows of size 2m+1 centred at n (|n|<=6m):" % (th0, e0, L0))
    ls = [(n, loss(e0, n-m, n+m, th0)) for n in range(-6*m, 6*m+1)]
    bad = [(n, round(l, 1)) for n, l in ls if l > m**0.5]
    print("   bad centres:", (bad[0], bad[-1], len(bad)) if bad else None)
    R = min([(2*m, 4*m), (5*m, 7*m)], key=lambda I: loss(e0, *I, th0)); Lp = min([(-4*m, -2*m), (-7*m, -5*m)], key=lambda I: loss(e0, *I, th0))
    print("   R, L' =", R, Lp, "losses", round(loss(e0, *R, th0), 2), round(loss(e0, *Lp, th0), 2))
    MR, _ = M(th0, e0, *R); ML, _ = M(th0, e0, *Lp)
    wv = np.linalg.svd(MR)[0][:, 0].real; uv = np.linalg.svd(ML)[2][0].real
    def F(z, e):
        A, lg = M(z, e, Lp[0], R[1]); return wv@A@uv, lg
    def count(e, r, n=400):
        t = np.exp(1j*tp*np.arange(n)/n); f = np.array([F(th0+r*x, e)[0] for x in t]); return np.sum(np.angle(np.roll(f, -1)/f))/tp
    def zerosin(e, r, n=400):
        # zeros via moments (Delves-Lyness)
        t = np.exp(1j*tp*np.arange(n)/n); f = []; l = []
        for x in t: a, b = F(th0+r*x, e); f.append(a); l.append(b)
        f = np.array(f)*np.exp(np.array(l)-l[0]); lg = np.log(abs(f))+1j*np.unwrap(np.angle(f)); k = int(round((np.angle(f[0]/f[-1])+lg[-1].imag-lg[0].imag)/tp))
        lgp = lg-1j*tp*np.arange(n)/n*k          # periodic part
        c = np.fft.fft(lgp)/n                      # log(f/z^k) = sum c_j t^j
        s1 = -c[-1]*1; s2 = -2*c[-2]
        if k == 0: return []
        if k == 1: return [th0+r*s1]
        if k == 2: return list(th0+r*np.roots([1, -s1, (s1*s1-s2)/2]))
        return k
    for r in (0.0005, 0.001, 0.002, 0.003): print("   zeros of F(.,e0) in D(theta0,%.4f): %d" % (r, round(count(e0, r))))
    for e in pts:
        for r in ((0.001,) if abs(th0-0.4993)<2e-4 else (0.0015,)):
            zs = zerosin(e, r); 
            if not isinstance(zs, list): print("   e-e0 =", e-e0, "number", zs); continue
            out = []
            for z in zs:
                h = {s: z-theta(s, e, e0) for s in (1, -1)}; s = min(h, key=lambda s: abs(h[s].imag)); out.append("type %+d: Re h=%.6f Im h=%.1e" % (s, h[s].real, h[s].imag))
            print("   e-e0 = %s : %d zeros;" % (np.round(e-e0, 6), len(zs)), " | ".join(sorted(out)))
for (th0, e0) in cases:
    if abs(th0-0.4993) < 2e-4 or abs(th0-0.1298) < 2e-4:
        for m in (24, 36):
            print("m =", m); analyse(th0, e0, m, [e0+x for x in (2e-4j, 5e-4j, 1e-3j, 2e-3j, 5e-4+1e-3j, -5e-4+1e-3j, -1e-3+1e-3j)])
