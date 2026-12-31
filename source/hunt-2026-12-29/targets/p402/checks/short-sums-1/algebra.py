"""(A) Lemma 3 on random finite models: scales i=0..n0 with cells of M_i points a, phases x_i[a,w] (= T log|z_a-w|), coefficients |alpha|<=1,
    a probability vector lam0 on W*; q=min_w prod_i |A_i(w)|, c=q^{2k}/2 (in the note q=T^{-2 n1 eps}).
    Checks: int prod Phi_i >= q^{2k};  lam0^{2k}(G) >= c;  int int Psi_i dlam dlam >= c^2 for random lam on G and every i.
(B) 4.3: explicit form of the step "power sums -> polynomial", obtained from Cauchy's formula instead of Newton's identities:
    if |u_l|,|u_l^0| <= M, r=M+1>=2 and D=max_{1<=j<=2k} |sum_l 2Re u_l^j - sum_l 2Re (u_l^0)^j| <= 1, then
    prod_{l'} |u_l-u_{l'}^0|^2 <= |Q_0(u_l)| <= 4 k D (r+M)^{2k}  for all u_l in the closed upper half-plane.
    Also: the exponents are sharp for a double real root (k=1), and the bound fails if only j<=2k-1 is used."""
import numpy as np, itertools
rng = np.random.default_rng(7)

# ---------- (A)
def testA(k, n1, N, Ms, coh):
    lam0 = rng.random(N); lam0 /= lam0.sum()
    x = []; wt = []; al = []
    for i in range(n1):
        M = Ms
        # phases that are partially coherent, so that the A_i are not tiny
        psi = rng.uniform(0, 2*np.pi, N)[None, :]+rng.uniform(0, 2*np.pi, M)[:, None]+coh*rng.normal(size=(M, N))
        a = np.exp(-1j*(psi-coh*0).mean(1)*0)*np.exp(-1j*np.angle(np.exp(1j*psi)@np.exp(-1j*psi[0])))*rng.random(M)**0.2
        a[rng.random(M) < 0.1] = 0                             # cells with alpha=0
        w = rng.random(M); w /= w.sum()
        x.append(psi); wt.append(w); al.append(a)
    A = [np.einsum('a,a,aw->w', wt[i], al[i], np.exp(1j*x[i])) for i in range(n1)]
    q = np.abs(np.prod(A, axis=0)).min(); c = q**(2*k)/2
    D = np.array(list(itertools.product(range(N), repeat=2*k)))
    sig = np.array([1]*k+[-1]*k)
    lam = np.prod(lam0[D], axis=1)
    g = [np.exp(1j*(x[i][:, D]*sig).sum(-1)) for i in range(n1)]      # M x #D
    Phi = np.array([np.abs(wt[i]@g[i]) for i in range(n1)])
    I = (lam*np.prod(Phi, axis=0)).sum()
    G = (Phi >= c).all(0); ok = [I >= q**(2*k)*(1-1e-12), lam[G].sum() >= c*(1-1e-12)]
    idx = np.where(G)[0]
    for rep in range(3):
        S = rng.choice(idx, min(len(idx), 40), replace=False); la = rng.random(len(S))**3; la /= la.sum()
        for i in range(n1):
            h = g[i][:, S]; Psi = np.abs((h.conj().T*wt[i])@h)
            ok.append(la@Psi@la >= c*c*(1-1e-12))
    return all(ok), q, I/q**(2*k), lam[G].sum()/c
bad = 0; info = []
for rep in range(300):
    k = int(rng.integers(1, 3)); n1 = int(rng.integers(1, 5)); N = int(rng.integers(2, 6 if k == 2 else 30))
    r = testA(k, n1, N, int(rng.integers(2, 25)), rng.uniform(0, 1.5)); bad += not r[0]; info.append(r[1:])
info = np.array(info)
print('(A) Lemma 3: random models 300, violations', bad, '; q in [%.2g,%.2g]; min I/q^{2k}=%.3f; min lam(G)/c=%.3f' % (info[:, 0].min(), info[:, 0].max(), info[:, 1].min(), info[:, 2].min()))

# ---------- (B)
def psum(u, J): return np.array([2*(u**j).real.sum() for j in range(1, J+1)])
bad = 0; tight = 0; cnt = 0
for rep in range(200000):
    k = int(rng.integers(1, 6)); M = rng.choice([1.0, 2.0, 4.0])
    def pt(n):
        z = M*np.sqrt(rng.random(n))*np.exp(1j*np.pi*rng.random(n)); re = rng.random(n) < 0.4; z[re] = M*(2*rng.random(re.sum())-1); return z
    u0 = pt(k); s = 10**rng.uniform(-6, 0)
    u = u0+s*(rng.normal(size=k)+1j*rng.normal(size=k))
    u = u.real+1j*np.abs(u.imag)*(rng.random(k) < 0.7)
    f = np.maximum(1, np.abs(u)/M); u = u/f
    D = np.abs(psum(u, 2*k)-psum(u0, 2*k)).max()
    if D > 1: continue
    cnt += 1
    r = M+1
    lhs = np.array([np.prod(np.abs(x-u0)**2) for x in u]).max(); Q0 = np.array([abs(np.prod((x-u0)*(x-u0.conj()))) for x in u]).max()
    rhs = 4*k*D*(r+M)**(2*k)
    if lhs > Q0*(1+1e-9)+1e-300 or Q0 > rhs*(1+1e-9)+1e-13: bad += 1
    tight = max(tight, Q0/rhs if rhs > 1e-10 else 0)
print('(B) 4.3: tested', cnt, ' violations', bad, ' largest |Q0(u_l)|/bound = %.3g' % tight)
for d in (1e-2, 1e-4, 1e-6):       # double real root u0 -> u0 + i sqrt(d)
    u0 = np.array([0.7+0j]); u = u0+1j*np.sqrt(d); print('   k=1, u0 real, u=u0+i sqrt(%g):  D=%.3g  |u-u0|^2=%.3g' % (d, np.abs(psum(u, 2)-psum(u0, 2)).max(), abs(u-u0)[0]**2))
# only j<=2k-1: k=1, p_1 alone does not see Im u
u0 = np.array([0.5+0.2j]); u = np.array([0.5+0.9j]); print('   k=1, only j=1: D=%.3g but |u-u0|=%.3g  (so 2k jets are needed for points in the half-plane)' % (np.abs(psum(u, 1)-psum(u0, 1)).max(), abs(u-u0)[0]))
