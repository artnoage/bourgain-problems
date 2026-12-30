"""Check of 1.1(c), 1.2(e), (1.2), (1.3) with grids (FFT).  X = T x T (t,y), plus theta' and y'."""
import numpy as np
rng = np.random.default_rng(0)

def freqs(n): return np.fft.fftfreq(n, 1.0/n).astype(int)

# ---------- (e): wave on T x T x T_theta' ----------
def test_wave(N, K, typ_alpha, v, L=None, k=2):
    G = L or 2*N*1  # grid in t and y: must be a multiple of N
    G = 2*N if G < 2*N else G
    nt = freqs(G)
    # A = random trigonometric polynomial with frequencies |n|<G/2 (no Nyquist)
    Ah = np.zeros((G, G), complex)
    for i, a in enumerate(nt):
        for j, b in enumerate(nt):
            if abs(a) < G//2 and abs(b) < G//2:
                Ah[i, j] = rng.normal()+1j*rng.normal()
    A = np.fft.ifft2(Ah)*G*G
    # d = (N/K)*(1, v)/N = (1,v)/K : shift by G/K grid points
    sh = G//K
    al = typ_alpha
    ker = np.array([sum(al[c]*np.exp(-2j*np.pi*c*j/K) for c in range(K))/K for j in range(K)])
    def S(F):
        return sum(ker[j]*np.roll(np.roll(F, -j*sh, 0), -j*v*sh, 1) for j in range(K))
    SA = S(A); Asharp = np.conj(SA)
    M = 4*k+2
    th = np.arange(M)/M
    Z = A[:, :, None]*np.exp(2j*np.pi*k*th)+Asharp[:, :, None]*np.exp(-2j*np.pi*k*th)
    Zh = np.fft.fftn(Z)/Z.size
    cZh = np.fft.fftn(np.conj(Z))/Z.size
    nth = freqs(M)
    # pattern from the proof
    n0, nu, kk = np.meshgrid(nt, nt, nth, indexing='ij')
    cn = (n0+nu*v) % K
    pat = -np.ones(Zh.shape, int)
    alv = np.array(al)
    pat[kk == k] = alv[cn[kk == k]]
    pat[kk == -k] = alv[(-cn[kk == -k]) % K]
    err = np.abs(cZh-pat*Zh).max()
    # symmetry of the pattern (skip Nyquist)
    ok = (np.abs(n0) < G//2) & (np.abs(nu) < G//2) & (np.abs(kk) < M//2)
    idx = np.argwhere(ok)
    sym = all(pat[tuple(i)] == pat[(-i[0]) % G, (-i[1]) % G, (-i[2]) % M] for i in idx)
    slow = (n0 % N == 0) & (nu % N == 0) & ok
    slowok = np.all(pat[slow] == -1)
    # (1.2)
    Psi = 2*np.pi*rng.random((G, G)); u = np.exp(1j*Psi)
    res = np.conj(u)*A+u*SA
    lhs = 2*np.real(np.conj(u)[:, :, None]*Z)
    rhs = 2*np.real(res[:, :, None]*np.exp(2j*np.pi*k*th))
    e12 = np.abs(lhs-rhs).max()
    e12b = (np.abs(np.abs(Asharp)-np.abs(A))-np.abs(res)).max()
    return err, sym, slowok, e12, e12b

print('(e): sign relation error, S symmetric, S=-1 on slow, (1.2) error, max(||A#|-|A||-|res|)')
for (N, K) in ((5, 5), (35, 5), (35, 7)):
    for name in ('cot1', 'tan1', 'q', 'random'):
        if name == 'cot1': al = [1 if c == 1 else -1 for c in range(K)]
        elif name == 'tan1': al = [-1 if c == 0 else 1 for c in range(K)]
        elif name == 'q': al = [1 if c in (1, 3) else -1 for c in range(K)]
        else: al = [-1]+[int(x) for x in rng.choice([-1, 1], K-1)]
        print(N, K, name, test_wave(N, K, al, v=int(rng.integers(0, K))))

# ---------- (1.3) ----------
def carriers(I):
    ks = []
    for i in range(1, I+1):
        L = set()
        for a in range(len(ks)):
            L |= {ks[a], 2*ks[a]}
            for b in range(a): L |= {ks[a]-ks[b], ks[a]+ks[b]}
        k = (ks[-1] if ks else 0)+1
        while True:
            new = [k, 2*k]+[k-x for x in ks]+[k+x for x in ks]
            if not any(z in L for z in new): break
            k += 1
        ks.append(k)
    return ks
for I in (1, 2, 5, 12, 20):
    ks = carriers(I)
    allv = ks+[2*k for k in ks]+[ks[i]-ks[j] for i in range(I) for j in range(i)]+[ks[i]+ks[j] for i in range(I) for j in range(i)]
    assert len(set(allv)) == len(allv) and min(allv) > 0 and ks[-1] <= 3*I**4
print('carriers: distinct, bound 3 I^4 OK; e.g.', carriers(6))
I = 5; ks = carriers(I)
A = rng.normal(size=I)+1j*rng.normal(size=I); B = rng.normal(size=I)+1j*rng.normal(size=I)
th = rng.random(50)
Z = sum(A[i]*np.exp(2j*np.pi*ks[i]*th)+B[i]*np.exp(-2j*np.pi*ks[i]*th) for i in range(I))
R = {}
for i in range(I):
    R[2*ks[i]] = A[i]*np.conj(B[i])
    for j in range(i):
        R[ks[i]-ks[j]] = A[i]*np.conj(A[j])+np.conj(B[i])*B[j]
        R[ks[i]+ks[j]] = A[i]*np.conj(B[j])+np.conj(B[i])*A[j]
rhs = (abs(A)**2+abs(B)**2).sum()+sum(2*np.real(R[r]*np.exp(2j*np.pi*r*th)) for r in R)
print('(1.3) error', np.abs(abs(Z)**2-rhs).max())

# ---------- 1.1 (c): F in V'(T x T;N), phi(y') odd under half shift ----------
N = 5; G = 20; nt = freqs(G)
# F real/imag construction: pick a symmetric pattern S (=-1 on slow) and coefficients with conj(F^(-n)) = S(n)F^(n)
Fh = np.zeros((G, G), complex); Sg = np.zeros((G, G), int)
for i, a in enumerate(nt):
    for j, b in enumerate(nt):
        if abs(a) == G//2 or abs(b) == G//2 or Sg[i, j] != 0: continue
        i2, j2 = (-i) % G, (-j) % G
        s = -1 if (a % N == 0 and b % N == 0) else int(rng.choice([-1, 1]))
        Sg[i, j] = Sg[i2, j2] = s
        z = rng.normal()+1j*rng.normal()
        if (i, j) == (i2, j2):
            Fh[i, j] = 1j*z.real if s == -1 else z.real
        else:
            Fh[i, j] = z; Fh[i2, j2] = s*np.conj(z)
F = np.fft.ifft2(Fh)*G*G
print('F in V: ', np.abs(np.fft.fft2(np.conj(F))/G**2-Sg*Fh).max())
G2 = 40
y1 = np.arange(G2)/G2
phi = np.tanh(1.3*np.cos(2*np.pi*y1)+0.7*np.sin(2*np.pi*3*y1+0.4)-0.5*np.sin(2*np.pi*5*y1))  # odd under half shift
assert np.abs(np.roll(phi, G2//2)+phi).max() < 1e-12
a = 0.83
Ft = F[:, :, None]*np.exp(1j*a*phi)
Fm = sum(np.roll(np.roll(F, -i*G//N, 0), -s*G//N, 1) for i in range(N) for s in range(N))/N**2
Q = 1j*Fm[:, :, None]*sum(np.sin(a*np.roll(phi, -s*G2//N)) for s in range(N))/N
W = Ft-Q
Wh = np.fft.fftn(W)/W.size; cWh = np.fft.fftn(np.conj(W))/W.size
Fth = np.fft.fftn(Ft)/W.size
n0, nu, nup = np.meshgrid(nt, nt, freqs(G2), indexing='ij')
pat = Sg[:, :, None]*(1-2*(np.abs(nup) % 2))
slow = (n0 % N == 0) & (nu % N == 0) & (nup % N == 0)
bad = slow & (np.abs(nup) % 2 == 1)
ok = (np.abs(n0) < G//2) & (np.abs(nu) < G//2) & (np.abs(nup) < G2//2)
print('(c): before correction: max |coef| of F~ on D_-:', np.abs(Fth[bad & ok]).max(), ' after:', np.abs(Wh[bad & ok]).max())
pat2 = pat.copy(); pat2[bad] = -1
print('(c): sign relation error of F~-Q with S=-1 on D_-:', np.abs(cWh-pat2*Wh)[ok].max(), ' S=-1 on slow:', np.all(pat2[slow & ok] == -1))
