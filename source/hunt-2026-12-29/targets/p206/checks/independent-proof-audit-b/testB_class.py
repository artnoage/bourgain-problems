# Referee test B: exactness of the class V' on finite tori (all translations and half shifts are exact there).
# B1: F~ - Q of 1.1(c), slow correction 1.1(b), waves with the partition of unity of 6.5 and Lemma 1.3 corrections: M = 1, N = 5.
# B2: merging of 8(f): X_b = T x T (t,y0), new theta', w in T^1, N = 5, N' = 7*97 = 679 > all |n.M|.
import numpy as np, itertools
rng = np.random.default_rng(11)
e = lambda x: np.exp(2j*np.pi*x)

def neg(F):                      # F^(-n) for an array of Fourier coefficients
    for ax in range(F.ndim): F = np.roll(np.flip(F, ax), 1, ax)
    return F
def check_V(F, slow, tol=1e-9):
    """max deviation from conj F^(-n) = +-F^(n), and from = -F^(n) on slow n (relative)"""
    Fh = np.fft.fftn(F)/F.size; G = np.conj(neg(Fh)); m = abs(Fh).max()
    dev = np.minimum(abs(G-Fh), abs(G+Fh)).max()/m
    return dev, abs(G+Fh)[slow].max()/m
def random_V(shape, slow, band=None):
    """random element of V' on a finite torus: S symmetric random, -1 on slow"""
    S = rng.choice([-1, 1], size=shape); S = np.where(slow, -1, S)
    idx = np.indices(shape); nidx = tuple((-idx[a]) % shape[a] for a in range(len(shape)))
    lin = np.ravel_multi_index(tuple(idx), shape); nlin = np.ravel_multi_index(nidx, shape)
    S = np.where(lin <= nlin, S, S[nidx])              # symmetric
    C = rng.normal(size=shape)+1j*rng.normal(size=shape)
    if band is not None: C = C*band
    # want conj C(-n) = S(n) C(n)
    C = np.where(lin < nlin, C, 0)
    C = C + np.where(lin > nlin, S*np.conj(neg(C)), 0)
    self_ = (lin == nlin); r = rng.normal(size=shape)*(1 if band is None else band)
    C = C + np.where(self_, np.where(S > 0, r, 1j*r), 0)
    return np.fft.ifftn(C)*C.size, S

print('--- B1: one step on (Z/n)^2, n = 100, N = K = 5, 20 cells per coordinate')
K = N = 5; n = 100; cells = 20; hs = n//cells           # hs grid points per cell
ax = np.arange(n); SL = (np.add.outer(ax % 5, 0) == 0)
slow2 = np.logical_and.outer(ax % N == 0, ax % N == 0)
slow1 = (ax % N == 0)
f1, _ = random_V((n,), slow1)                             # X = T
print('f in V\'(X;5):', check_V(f1, slow1))
G = rng.normal(size=n//2); phi = np.tanh(np.r_[G, -G])     # odd under the half shift
a = 0.7
F = f1[:, None]*np.exp(1j*a*phi)[None, :]
avg_f = sum(np.roll(f1, -i*n//N) for i in range(N))/N
avg_s = sum(np.sin(a*np.roll(phi, -s*n//N)) for s in range(N))/N
Q = 1j*avg_f[:, None]*avg_s[None, :]
print('F~ - Q in V\'(X^+;5):', check_V(F-Q, slow2), ' F~ alone on slow n:', check_V(F, slow2)[1])
b = rng.normal(size=(n//N, n//N)); b0 = np.tile(b, (N, N))
print('F~ - Q + i b_0:', check_V(F-Q+1j*b0, slow2))

# phases, partition, waves
tt, yy = np.meshgrid(ax/n, ax/n, indexing='ij')
Psi = 2*np.pi*tt + 1.3*np.sin(2*np.pi*(tt+2*yy)+.3)+.9*np.sin(2*np.pi*(3*yy-tt)+1.)+.5*np.cos(2*np.pi*2*yy)
u = np.exp(1j*Psi)
sh = lambda A, v, j: np.roll(A, (-j*n//K, -j*v*n//K), axis=(0, 1))
def pattern(kd):
    al = -np.ones(K, int)
    if kd[0] == 'tan': al = -al; al[0] = -1; return al
    al[1] = 1
    if kd[0] == 'q': al[1+kd[1]] = 1
    return al
def S_op(A, v, al): return sum(sum(al[c]*e(-c*j/K) for c in range(K))/K*sh(A, v, j) for j in range(K))
def a_lab(kd, v):
    om = np.array([sh(Psi, v, j) for j in range(K)])
    if kd[0] == 'tan': return 1+1j*np.tan(om[0]), np.tan(om).mean(0)
    x = 1/np.tan(om)
    if kd[0] == 'cot': return 1j*(x[0]+1j)*e(tt), x.mean(0)
    Cq = np.tensordot(e(-kd[1]*np.arange(K)/K), x, 1)/K; g = np.angle(Cq)
    return 1j*(x[0]+1j)*(1-kd[2]*np.exp(1j*g))/2**.5*e(tt), x.mean(0)-kd[2]*abs(Cq)
# faces: grid index p -> for k = 0,1,2 the face
s = np.stack([ax/hs]*1)[0]
near = np.round(s); de = 1-2*abs(s-near); cen = np.floor(s)+.5
def chi_k(k):
    d0, d1 = de[:, None]*np.ones(n), np.ones(n)[:, None]*de[None, :]
    first = d0 >= d1; big, small = np.maximum(d0, d1), np.minimum(d0, d1)
    if k == 0: chi = 1-big; I0 = I1 = np.zeros((n, n), bool)
    if k == 1: chi = big-small; I0, I1 = first, ~first
    if k == 2: chi = small; I0 = I1 = np.ones((n, n), bool)
    c0 = np.where(I0, near[:, None], cen[:, None]); c1 = np.where(I1, near[None, :], cen[None, :])
    return chi, (2*c0).astype(int) % (2*cells), (2*c1).astype(int) % (2*cells)
CH = [chi_k(k) for k in range(3)]
print('sum chi = 1:', abs(sum(c[0] for c in CH)-1).max())
nrm = np.sqrt(sum(c[0]**2 for c in CH))
worst = 0; worstD = 0; worst_res = 0
for kd in [('cot',), ('tan',), ('q', 1, 1), ('q', 1, -1), ('q', 2, 1), ('q', 2, -1)]:
    for v in range(K):
        al = pattern(kd); aa, kap = a_lab(kd, v)
        for k in range(3):
            # random nonnegative weights on face centres, constant along the lines p_F + jV
            c = rng.uniform(0, 1, (2*cells, 2*cells)); st = 2*cells//K
            c = sum(np.roll(c, (-j*st, -j*v*st), axis=(0, 1)) for j in range(K))
            chi, i0, i1 = CH[k]
            A = chi/nrm*c[i0, i1]*aa; Ash = np.conj(S_op(A, v, al))
            res = np.conj(u)*A+u*np.conj(Ash)
            bound = 2*abs(kap)*abs(A)
            worst_res = max(worst_res, (abs(res)-bound).max()/abs(A).max())
            # class: conj (A^#)^(-n) = S(n,k) A^(n), S = alpha(c_n)
            Ah = np.fft.fftn(A); Bh = np.conj(neg(np.fft.fftn(Ash)))
            cn = (np.add.outer(ax, v*ax)) % K
            dev = abs(Bh-al[cn]*Ah).max()/abs(Ah).max(); worst = max(worst, dev)
            assert (al[cn][slow2] == -1).all()
print('waves with partition: deviation from the sign pattern alpha(c_n):', worst, '  |res|-2|kappa||A| (rel, must be <= 0):', worst_res)

print('--- B2: merging')
m_x = 2                                      # x = (t, y0), then theta'
Dx = 5; Mv = np.array([1, 11, 121]); Np = 7*97; nw = 2*5*Np
rgn = np.arange(-Dx, Dx+1)
assert max(abs(np.dot(n_, Mv)) for n_ in itertools.product((-Dx, Dx), repeat=3)) < Np
vals = {}
for n_ in itertools.product(rgn, repeat=3): vals.setdefault(int(np.dot(n_, Mv)), []).append(n_)
assert all(len(x) == 1 for x in vals.values())
# f_b : coefficients on n in {-5..5}^2, class V'(T x T; 5)
slow_x = lambda a, b: (a % 5 == 0) and (b % 5 == 0)
fb = {}
for a_, b_ in itertools.product(rgn, repeat=2):
    if (a_, b_) in fb: continue
    S = -1 if slow_x(a_, b_) else rng.choice([-1, 1])
    if (a_, b_) == (0, 0): fb[(0, 0)] = 1j*rng.normal(); continue
    c = rng.normal()+1j*rng.normal(); fb[(a_, b_)] = c; fb[(-a_, -b_)] = S*np.conj(c)
G = rng.normal(size=nw//2); phi = np.r_[G, -G]; phi = np.tanh(phi); A_ = .37
E = np.exp(1j*A_*phi); Eh = np.fft.fft(E)/nw; w = np.arange(nw)
sin_avg = lambda P: sum(np.sin(A_*np.roll(phi, -s_*nw//P)) for s_ in range(P))/P
# f^+ as dict (n0,n1,ntheta) -> function of w
fp = {}
QN = sin_avg(5)
for (a_, b_), c in fb.items():
    g = c*E
    if slow_x(a_, b_): g = g-1j*c*QN
    fp[(a_, b_, 0)] = g
# b_0 real slow: frequencies in 5Z x 5Z x 5Z
sl = np.zeros(nw, bool); sl[::5] = True
B = {}
for a_, b_ in itertools.product((-5, 0, 5), repeat=2):
    if (a_, b_) in B: continue
    r = np.fft.ifft(np.where(sl, np.fft.fft(rng.normal(size=nw)+(0 if (a_, b_) == (0, 0) else 1j*rng.normal(size=nw))), 0))
    if (a_, b_) == (0, 0): B[(0, 0)] = r.real
    else: B[(a_, b_)] = r; B[(-a_, -b_)] = np.conj(r)
for (a_, b_), r in B.items(): fp[(a_, b_, 0)] = fp[(a_, b_, 0)] + 1j*r
# a wave with theta'-frequency k = 3: A(x,w) random with x-band 5, d = (1,2,4)/5, alpha random with alpha(0) = -1
for k in (3, 5):
    al = rng.choice([-1, 1], 5); al[0] = -1; d = (1, 2, int(rng.integers(5)))
    nuw = np.fft.fftfreq(nw, 1/nw).astype(int)
    for a_, b_ in itertools.product(rgn, repeat=2):
        Aw = rng.normal(size=nw)+1j*rng.normal(size=nw)
        fp[(a_, b_, k)] = Aw
        cn = (a_*d[0]+b_*d[1]+nuw*d[2]) % 5
        SA = np.fft.ifft(al[cn]*np.fft.fft(Aw))
        fp[(-a_, -b_, -k)] = np.conj(SA)
# check f^+ in V'(;5):
def dev_class(fd, per, merged=None):
    w1 = 0; w2 = 0; mx = max(abs(np.fft.fft(g)).max() for g in fd.values())/nw
    for n_, g in fd.items():
        gh = np.fft.fft(g)/nw; h_ = fd.get(tuple(-x for x in n_))
        hh = np.zeros(nw) if h_ is None else np.conj(neg(np.fft.fft(h_)/nw))
        w1 = max(w1, np.minimum(abs(hh-gh), abs(hh+gh)).max())
        if merged is None: slow_n = (n_[0] % per == 0 and n_[1] % per == 0)
        else: slow_n = (int(np.dot(n_, merged)) % per == 0)
        if slow_n: w2 = max(w2, abs(hh+gh)[::per].max())
    return w1/mx, w2/mx
print('f^+ in V\'(.;5) (sign relation, slow):', dev_class(fp, 5))
print('before subtracting Q\': merged, N\' = %d:' % Np, dev_class(fp, Np, Mv))
c0 = fb[(0, 0)]
Qp = 1j*c0*(sin_avg(Np)-sin_avg(5*Np))
fpp = dict(fp); fpp[(0, 0, 0)] = fp[(0, 0, 0)]-Qp
print('after  subtracting Q\': merged, N\' = %d:' % Np, dev_class(fpp, Np, Mv), ' max|Q\'|/|c0| = %.3g' % (abs(Qp).max()/abs(c0)))
print('c_0 imaginary:', c0)
