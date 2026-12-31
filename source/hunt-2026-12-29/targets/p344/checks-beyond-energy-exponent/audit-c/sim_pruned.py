"""Direct simulation of the pruned wave of 6.2/6.3 for ONE wave of index i=1 in dimension n=2 (the objects make sense for n=2).
C_1=C_2=1, v=(1,1), B = projection to v^perp, g(z)=Bz = t (1,-1)/sqrt2, w(z)=z_1+t^2, t=(z_1-z_2)/sqrt2.
Caps: t_j in [-1/4,1/4], separation s, on the curve w=0; f_j = a_j e(z_j.x) * Gaussian plank (1/s along tau_j, 1/s^2 along n_j).
Enrichment: components v in {-1,-1/2,0,1/2,1} (translation of the envelopes by v n_j/s^2), weights (1+v^2)^{-3}.
All kernels are normalised to integral 1.  alpha^varpi is replaced by a factor A.
Ratios (must stay bounded when s -> 0):
 R1 = max |G_q|^2/(m_q H_q)                                   (6.7), 1st part
 R2 = max sum_q m_q H_q / (w_{r_b} * |U|^2)                   (6.7), 4th part  (R2u: the same with |G|^2 instead of |U|^2)
 R3 = max sup|Gamma_q|^2/(A Lam m_q)                          Lemma 6.3(a)
 R4 = max w_{r_b}*|G^flat|^2/(A Lam)                          Lemma 6.4(b)
 R5 = sum_R int |M_R*|G^flat|^2|^2 / (beta K_c A Lam sum int |Gamma_q|^2)     Lemma 6.5
 keep = |G^flat|/|G| at the points of the level set           Lemma 6.3(b)
"""
import numpy as np, sys, time, gc
import scipy.fft as sf
W = 8
rng = np.random.default_rng(1)
def fft(f): return sf.fft2(f, workers=W)
def ifft(f): return sf.ifft2(f, workers=W)

def run(s, rb, ra, kind, N2=8, Ha=8, A=100.0, dx=0.5):
    t0 = time.time(); L = 4/s**2; n = int(round(L/dx)); assert abs(np.log2(n)-round(np.log2(n))) < 1e-9
    x = ((np.arange(n)-n//2)*dx).astype(np.float32); X1 = x[:, None]; X2 = x[None, :]
    t = np.arange(-0.25, 0.25+1e-9, s)
    if kind == 'cantor':
        k = np.arange(len(t)); t = t[(k % 4 == 0) | (k % 4 == 1)]
    if kind == 'cluster': t = t[np.abs(t) <= ra/2]
    N = len(t); a = np.ones(N)/np.sqrt(N)
    if kind == 'random': a = a*rng.choice([-1, 1], N)
    vs = np.array([-1, -.5, 0, .5, 1]); bw = (1+vs**2)**-3.; bw = bw/bw.sum(); bw = bw/bw[2]     # component v=0 has weight 1
    def cap(j, v):
        z = (-t[j]**2, -t[j]**2 - np.sqrt(2)*t[j]); nn = np.array([1+2*t[j]/np.sqrt(2), -2*t[j]/np.sqrt(2)]); ln = np.hypot(*nn); nu = nn/ln
        al = X1*np.float32(nu[0]) + X2*np.float32(nu[1]) + np.float32(v*ln/s**2); ta = -X1*np.float32(nu[1]) + X2*np.float32(nu[0])
        env = np.exp(-np.pi*(s**2*ta**2 + s**4*al**2)).astype(np.float32)
        return (np.exp(2j*np.pi*z[0]*X1).astype(np.complex64)*np.exp(2j*np.pi*z[1]*X2).astype(np.complex64))*(env*np.float32(a[j]))
    def khat(k):
        k = k.astype(np.float32); k = k/(k.sum()*dx*dx); return fft(sf.ifftshift(k))*np.float32(dx*dx)
    r2 = X1**2 + X2**2; wh = khat((1+rb**2*r2)**(-Ha/2.)); del r2
    def con(f, kh): return ifft(fft(f.astype(np.float32))*kh).real
    tri = lambda u: max(0., 1-abs(u))
    qs = np.arange(np.floor(-0.25/rb)-1, np.ceil(0.25/rb)+2)*rb; act = [q for q in qs if any(abs(t-q) < rb)]
    G = np.zeros((n, n), np.complex64); uU = np.zeros((n, n), np.float32)
    for iv, v in enumerate(vs):
        g = np.zeros((n, n), np.complex64)
        for j in range(N): g += cap(j, v)
        uU += np.float32(bw[iv])*(np.abs(g)**2)
        if v == 0: G[:] = g
    u = np.abs(G)**2; wu = con(u, wh); wU = con(uU, wh)
    if kind == 'random':
        cen = (np.abs(X1) < 0.3/s**2) & (np.abs(X2) < 0.3/s**2); thr = np.quantile(u[cen][::7], 0.999); mask = (u >= thr) & cen; Lam = float(np.median(wU[mask]))
    else: mask = np.zeros((n, n), bool); mask[n//2, n//2] = True; Lam = float(wU[mask][0])
    m = {q: sum(a[j]**2 for j in range(N) if abs(t[j]-q) <= 2*rb) for q in act}
    R1 = R3 = 0.; S = np.zeros((n, n), np.float32); Gf = np.zeros((n, n), np.complex64); eG = 0.
    for q in act:
        nn = np.array([1+2*q/np.sqrt(2), -2*q/np.sqrt(2)]); nu = nn/np.hypot(*nn)
        al = X1*np.float32(nu[0]) + X2*np.float32(nu[1]); ta = -X1*np.float32(nu[1]) + X2*np.float32(nu[0])
        rho2 = (rb*ta)**2 + (rb**2*al)**2; kq = khat((1+rho2)**(-N2/2.)); kc = khat(np.exp(-np.pi*rho2)); del rho2, al, ta
        g = np.zeros((n, n), np.complex64)
        for j in range(N):
            c = tri((t[j]-q)/rb)
            if c > 0: g += np.float32(c)*cap(j, 0)
        g2 = np.abs(g)**2; H = con(g2, kq)/np.float32(m[q]); S += np.float32(m[q])*H; ok = g2 > 1e-4*g2.max()
        R1 = max(R1, float((g2[ok]/(m[q]*np.maximum(H[ok], 1e-30))).max()))
        cq = con((H >= Lam/A) & (H <= Lam*A), kc); Gam = cq*g; ga2 = np.abs(Gam)**2
        R3 = max(R3, float(ga2.max()/(A*Lam*m[q]))); Gf += Gam; eG += float(ga2.sum(dtype=np.float64)*dx*dx); del g, g2, H, cq, Gam, ga2, kq, kc
    ok = wU > 1e-3*wU.max(); R2 = float((S[ok]/wU[ok]).max()); ok2 = wu > 1e-3*wu.max(); R2u = float((S[ok2]/np.maximum(wu[ok2], 1e-30)).max())
    uf = np.abs(Gf)**2; R4 = float(con(uf, wh).max()/(A*Lam)); ufh = fft(uf)
    beta = max(sum(a[j]**2 for j in range(N) if abs(t[j]-c) <= ra) for c in t); Kc = max(sum(1 for q in act if abs(q-c) <= 2*ra) for c in qs)
    fr = sf.fftfreq(n, dx).astype(np.float32); tot = 0.; R = 2*rb; parts = []
    while R <= ra*1.001:
        Mh = np.exp(-2*(fr[:, None]/R)**2)*np.where(np.abs(fr[None, :])/R < 0.4, 0, np.exp(-8*(np.abs(fr[None, :])/R-1.2)**2)).astype(np.float32)
        p = float((np.abs(ufh*Mh)**2).sum(dtype=np.float64)*(dx*dx)**2/(L*L)); parts.append(p); tot += p; R *= 2
    R5 = tot/(beta*Kc*A*Lam*max(eG, 1e-30)); kp = float(np.median(np.abs(Gf[mask])/np.abs(G[mask])))
    print(f"{kind:8s} s=1/{round(1/s)} rb=1/{round(1/rb)} ra=1/{round(1/ra)} N={N} Lam={Lam:.3g} beta={beta:.2f} K_c={Kc}: R1={R1:.2f} R2={R2:.2f} (R2u={R2u:.2f}) R3={R3:.2f} R4={R4:.2f} R5={R5:.3g} keep={kp:.2f}  [{time.time()-t0:.0f}s]", flush=True)
    gc.collect()

if __name__ == '__main__':
    fine = len(sys.argv) > 1 and sys.argv[1] == 'fine'
    combos = ((1/32, 1/32, 1/8), (1/32, 1/16, 1/4)) if fine else ((1/8, 1/8, 1/4), (1/16, 1/16, 1/8), (1/16, 1/16, 1/4), (1/16, 1/8, 1/4))
    for kind in ('focus', 'random', 'cantor', 'cluster'):
        for c in combos: run(*c, kind)
