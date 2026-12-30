"""Numerical realisation of Lemma 6.1 (first state) with the true P = 3^7 = 2187 and a small prime p = 1 mod 4.
Everything lives on the grid Z/N, N = p*P*k (a discrete circle on which all statements of the lemma make sense exactly).
"""
import sys, time
import numpy as np, scipy.fft as sf
from fluxlib import lemma32, lemma33
p = int(sys.argv[1]) if len(sys.argv) > 1 else 13
k = int(sys.argv[2]) if len(sys.argv) > 2 else 64
Lfac = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
P = int(sys.argv[4]) if len(sys.argv) > 4 else 3**7; s = P//16; N = p*P*k; assert 3/(300*p) < 1/(2*P), 'p too small for the cover of 6.1(3)'
rng = np.random.default_rng(0)
t = np.arange(N)/N; ta = np.where(t > 0.5, t-1, t)           # in (-1/2,1/2]
n = np.arange(N); na = np.where(n > N//2, n-N, n)
fft = lambda f: sf.fft(f, workers=8)/N
ifft = lambda F: sf.ifft(F, workers=8)*N
print(f'p={p} P={P} s={s} N={N}')

# ---- kink of 5.1 with iota = 1/(400 p)
iota = 1/(400*p); c0, c1, c2, c3 = -iota/4, 0.0, iota/4, iota/2
def ramp(x):                                  # C^infty step 0->1 on [0,1], flat at both ends
    x = np.clip(x, 0, 1)
    with np.errstate(divide='ignore', over='ignore'):
        a = np.where(x > 0, np.exp(-1/np.maximum(x, 1e-300)), 0); b = np.where(x < 1, np.exp(-1/np.maximum(1-x, 1e-300)), 0)
    return a/(a+b)
def bfun(y, h):                               # b on [c0,c2]
    u = (y-c0)/(c1-c0); v = (y-c1)/(c2-c1)
    left = -np.pi/2*(1-ramp((u-0.1)/0.8))
    up = np.pi/2*ramp((v-0.03)/0.35)          # rises to pi/2
    bump = h*(ramp((v-0.36)/0.29)*(1-ramp((v-0.68)/0.29)))
    return np.where(y < c1, left, up+bump)
on02 = (ta >= c0) & (ta <= c2); on12 = (ta >= c1) & (ta <= c2)
lo, hi = 0.0, np.pi/4
for _ in range(200):                          # choose the height h of the bump so that sum sin 2b = 0
    mid = (lo+hi)/2
    if np.sum(np.sin(2*bfun(ta[on12], mid))) > 0: lo = mid
    else: hi = mid
hb = (lo+hi)/2
b = bfun(ta, hb)
QK = np.where(on02, np.cos(b), 0.0)
HK = np.where(on12, 0.5*np.sin(b), 0.0)
m = (ta > c2) & (ta <= c3); HK[m] = 0.5
m = (ta > c3) & (ta <= 0.75*iota); HK[m] = 0.5*(1-ramp((ta[m]-c3)/(0.25*iota)))
print(f'max b = {np.max(b[on12]):.4f} (pi/2={np.pi/2:.4f}, 3pi/4={3*np.pi/4:.4f}),  sum Q_K H_K = {np.sum(QK*HK):.2e}, points per iota = {iota*N:.0f}')
print(f'int q dh over C (discrete) = {np.sum(0.5*(QK+np.roll(QK,-1))*(np.roll(HK,-1)-HK)):.6f}, pi/8 = {np.pi/8:.6f}')

# ---- step (1): multipliers with the Legendre symbol
leg = np.array([1]+[1 if pow(a, (p-1)//2, p) == 1 else -1 for a in range(1, p)])
Sp = leg[n % p]
assert np.array_equal(Sp, Sp[(-n) % N])
Q0 = ifft(fft(QK)*(1+Sp)).real/(1+1/p)
H0 = ifft(fft(HK)*(1-Sp)).real/(1-1/p)
inn = np.abs(ta) <= 1/(100*p)
print('Q0-Q_K, H0-H_K for |t|<=1/(100p):', np.abs(Q0-QK)[inn].max(), np.abs(H0-HK)[inn].max())
print('sup outside:', np.abs(Q0-QK).max(), np.abs(H0-HK).max(), ' bound 2/sqrt p =', 2/np.sqrt(p))
kap = np.array([np.mean(leg*np.exp(2j*np.pi*np.arange(p)*j/p)) for j in range(p)])
exact = np.array([1/p]+[(1+leg[j]*np.sqrt(p))/p for j in range(1, p)])
print('kappa formula error', np.abs(kap-exact).max())

# ---- step (2): default sign g_7 beyond L
dP = np.minimum(n % P, P-n % P)
g7 = np.where(8*dP <= P, -1, 1)
L = Lfac*400*p*4
S1 = np.where(np.abs(na) <= L, Sp, g7)
w0 = 1/(100*p)
th0 = ramp(np.clip((np.abs(ta)-w0)/(0.5*w0), 0, 1)); th0[inn] = 0
def solve(V, psi, tol=1e-13, itmax=20000):
    """CG for P_V(theta w)=psi on L2_V"""
    Vh = V[:N//2+1].astype(float)
    PV = lambda f: sf.irfft(sf.rfft(f, workers=8)*Vh, n=N, workers=8)
    w = np.zeros(N); r = psi.copy(); d = r.copy(); rr = np.dot(r, r); r0 = np.sqrt(rr)
    al, be = [], []
    for it in range(itmax):
        Ad = PV(th0*d); dAd = np.dot(d, Ad); a = rr/dAd; al.append(a)
        w += a*d; r -= a*Ad; rn = np.dot(r, r)
        if np.sqrt(rn) < tol*r0: break
        be.append(rn/rr); d = r+rn/rr*d; rr = rn
    # Lanczos matrix from CG coefficients -> extreme Ritz value
    k_ = len(al); T0 = np.array([1/al[i]+(be[i-1]/al[i-1] if i else 0) for i in range(k_)]); T1 = np.array([np.sqrt(be[i])/al[i] for i in range(min(k_-1, len(be)))])
    import scipy.linalg as sl
    ev = sl.eigh_tridiagonal(T0, T1[:k_-1], select='i', select_range=(0, 0))[0][0] if k_ > 1 else T0[0]
    return PV(w), it+1, np.sqrt(rn)/r0, ev
VQ = S1 == -1; VH = S1 == 1
psiQ = ifft(np.where(VQ, fft(Q0), 0)).real; psiH = ifft(np.where(VH, fft(H0), 0)).real
print(f'L={L:.0f}: forbidden part sup: {np.abs(psiQ).max():.2e} {np.abs(psiH).max():.2e}')
tt = time.time()
wQ, itQ, resQ, cQ = solve(VQ, psiQ); wH, itH, resH, cH = solve(VH, psiH)
print(f'CG: its {itQ},{itH}  res {resQ:.1e},{resH:.1e}  smallest Ritz value (estimate of c) {cQ:.3e},{cH:.3e}  ({time.time()-tt:.0f}s)')
Qt = Q0-th0*wQ; Ht = H0-th0*wH
fQ, fH = fft(Qt), fft(Ht)
print('forbidden spectrum after correction: Q %.1e  H %.1e (max coeff %.1e)' % (np.abs(fQ[VQ]).max(), np.abs(fH[VH]).max(), np.abs(fQ).max()))
xt = Qt-QK; yt = Ht-HK
print('x~,y~ on |t|<=1/(100p): %.1e %.1e;  sup sqrt(p)|x~| = %.3f, sqrt(p)|y~| = %.3f  (claim: <= 3)' % (np.abs(xt[inn]).max(), np.abs(yt[inn]).max(), np.sqrt(p)*np.abs(xt).max(), np.sqrt(p)*np.abs(yt).max()))

# ---- step (3): exact flux, Lemma 3.4 with P=3^7, Y, Y' points
phi = -xt*yt; phi[inn] = 0
print('mean of phi: %.1e   sup phi: %.3e (9/p = %.3e)' % (phi.mean(), np.abs(phi).max(), 9/p))
tt = time.time()
D = {}
for J in ((), (0,)):
    D[J] = (lemma32(P, s, J), lemma33(P, s, J))
    B0, B1, L0, L1, rc = D[J][0]; a1, a2 = D[J][1]
    print(f'J={J}: rel. smallest singular value {rc:.2e}; norms sup->sup of phi->A0,A1: {np.abs(L0).sum(1).max():.1f}, {np.abs(L1).sum(1).max():.1f};  sup a1 {np.abs(a1).max():.2f}, sup a2 {np.abs(a2).max():.2f}, avg a1a2 {np.mean(a1*a2):.12f}  ({time.time()-tt:.0f}s)')
Nf = N//P                                     # P-fibre of i: i + j*Nf
def fib(f): return f.reshape(P, Nf)           # rows j (t = i/N + j/P), columns i
u = np.arange(Nf)/N                           # orbit coordinate in [0,1/P)
dorb = np.minimum(u, 1/P-u)                   # distance to P^{-1}Z
r1, r2, r3 = 1/(300*p), 2/(300*p), 3/(300*p)
# cover 1: U1 = {dorb<r2}, U2 = {dorb>r1};  cover 2: U1' = {dorb<r3}, U2' = {dorb>r2}
om1 = 1-ramp((dorb-(r1+0.3*(r2-r1)))/(0.3*(r2-r1))); om2 = 1-om1
omt1 = 1-ramp((dorb-(r1+0.65*(r2-r1)))/(0.3*(r2-r1))); omt2 = ramp((dorb-(r1+0.05*(r2-r1)))/(0.2*(r2-r1)))
assert np.all(omt1[om1 > 0] == 1) and np.all(omt2[om2 > 0] == 1)
op1 = 1-ramp((dorb-(r2+0.3*(r3-r2)))/(0.3*(r3-r2))); op2 = 1-op1
# numbering of sheets: over U1 (near P^{-1}Z) sheet j is centred at j/P -> index = nearest integer to t*P; over U2: index = floor(t*P)
ii = np.arange(Nf); near = np.where(u <= 1/(2*P), 0, 1)      # t = u + j/P ; nearest multiple is j+near
def on_fibre(vec, shift):                      # function on Z/P transported to the grid; column i has index j+shift_i
    J_, I_ = np.meshgrid(np.arange(P), ii, indexing='ij')
    return vec[(J_+shift[None, :]) % P]
z0 = np.zeros(Nf, int)
al1 = op1[None]*on_fibre(D[(0,)][1][0], near)+op2[None]*on_fibre(D[()][1][0], z0)
al2 = op1[None]*on_fibre(D[(0,)][1][1], near)+op2[None]*on_fibre(D[()][1][1], z0)
F = fib(phi); lam = np.sqrt(np.abs(phi).max()); phib = F.mean(0)
pairs = [(phib[None]*al1/lam, lam*al2, 'pi2')]
psi = F-phib[None]*al1*al2
print('psi: max |fibre sum| %.1e' % np.abs(psi.sum(0)).max())
for J, om, omt, sh in (((0,), om1, omt1, near), ((), om2, omt2, z0)):
    B0, B1, L0, L1, rc = D[J][0]
    # bring psi to sheet numbering: value at sheet m is psi[(m-sh) mod P, i]
    M_, I_ = np.meshgrid(np.arange(P), ii, indexing='ij')
    psis = psi[(M_-sh[None]) % P, I_]
    for i, (Bv, Lm) in enumerate(((B0, L0), (B1, L1))):
        As = Lm@psis
        A = As[(M_+sh[None]) % P, I_]          # back to grid numbering
        pairs.append((om[None]*A/lam, lam*omt[None]*on_fibre(Bv, sh), 'pi%d' % i))
tot = sum(A*B for A, B, _ in pairs)
print('n_c =', len(pairs), '  sup|sum A_nu B_nu - phi| = %.2e (sup phi %.2e)' % (np.abs(tot-F).max(), np.abs(phi).max()))
r2s = np.mod(2*np.arange(-s, s+1), P)
pi = {'pi0': np.where(dP <= s, -1, 1), 'pi1': np.where(np.isin(n % P, r2s), -1, 1), 'pi2': np.where((dP > 0) & (dP <= 2*s), -1, 1)}
inn1 = np.abs(ta) <= r1
for nu, (A, B, nm) in enumerate(pairs):
    a = A.reshape(N); bb = B.reshape(N); fa, fb = fft(a), fft(bb)
    ok = pi[nm] == 1; badA = ~ok; badB = ok.copy()
    if nm == 'pi2': badA = badA.copy(); badA[0] = True; badB[0] = False
    print(f' nu={nu+1} {nm}: forbidden spectrum A {np.abs(fa[badA]).max():.1e} (max {np.abs(fa).max():.1e}), B {np.abs(fb[badB]).max():.1e} (max {np.abs(fb).max():.1e});'
          f' sup|A|/lam={np.abs(a).max()/lam:.1f} sup|B|/lam={np.abs(bb).max()/lam:.1f};  on |t|<=1/(300p): {np.abs(a[inn1]).max():.1e} {np.abs(bb[inn1]).max():.1e}')
