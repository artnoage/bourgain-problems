"""Integration test of the way Section 5.8-5.9 uses Lemmas 2.3, 2.4, 2.6, 3.4 (own toy, P=27, one fast variable a).
Q(t,a)=X(t)u(a), H(t,a)=Y(t)v(a), u odd / v even under a->a+1/2, uv=0; sign S^C: k odd -> +1, k even -> -1 for |(n,k)|<=L, default g(n) beyond L.
1) default-sign correction on T^2 (Lemma 2.3, m=0, X=T);  2) descent a=N1 t, sign S^D;  3) errors P_{S^D=-1}Q, P_{S^D=+1}H;
4) correction with theta_D(t,N1 t), smallest eigenvalue as N1 grows;  5) exact flux.
"""
import numpy as np, scipy.fft as sf, scipy.linalg as sl, sys, time
P = 27
def bump(x):                       # C^infty, support [-1,1]
    x = np.asarray(x, float); y = np.zeros_like(x); m = np.abs(x) < 1; y[m] = np.exp(1-1/(1-x[m]**2)); return y
def ramp(x):
    x = np.clip(x, 0, 1)
    with np.errstate(divide='ignore', over='ignore'):
        a = np.where(x > 0, np.exp(-1/np.maximum(x, 1e-300)), 0); b = np.where(x < 1, np.exp(-1/np.maximum(1-x, 1e-300)), 0)
    return a/(a+b)
dT = lambda a: np.abs((a+0.5) % 1-0.5)
def g(n): r = np.mod(n, P); return np.where(8*np.minimum(r, P-r) <= P, -1, 1)
# closed frozen set F^C in (t,a): F0 x T  union  {|t-0.6|<=w2, |a-0.25|<=0.1}; level<=1 <-> r1-neighbourhood
w1, w2, r1 = 0.25/P, 0.2/P, 0.2/P
def dist_FC(t, a):
    d1 = np.maximum(dT(t)-w1, 0); d2 = np.maximum(np.maximum(dT(t-0.6)-w2, 0), np.maximum(dT(a-0.25)-0.1, 0))
    return np.minimum(d1, d2)
theta = lambda t, a: ramp((dist_FC(t, a)-r1)/(1.5/P))          # zero set = {dist<=r1}
def cg(apply, b, tol=1e-13, itmax=20000):
    w = np.zeros_like(b); r = b.copy(); d = r.copy(); rr = np.vdot(r, r).real; r0 = np.sqrt(rr); al, be = [], []
    if r0 == 0: return w, 0, np.nan
    for it in range(itmax):
        Ad = apply(d); a = rr/np.vdot(d, Ad).real; al.append(a); w += a*d; r -= a*Ad; rn = np.vdot(r, r).real
        if np.sqrt(rn) < tol*r0: break
        be.append(rn/rr); d = r+rn/rr*d; rr = rn
    k = len(al); T0 = np.array([1/al[i]+(be[i-1]/al[i-1] if i else 0) for i in range(k)]); T1 = np.array([np.sqrt(be[i])/al[i] for i in range(k-1)])
    ev = sl.eigh_tridiagonal(T0, T1, select='i', select_range=(0, 0))[0][0] if k > 1 else T0[0]
    return w, it+1, ev
# ---- state on T^2
Gt, Ga, L = 27*64, 256, 12
t = np.arange(Gt)/Gt; a = np.arange(Ga)/Ga; T, A = np.meshgrid(t, a, indexing='ij')
nn = np.fft.fftfreq(Gt, 1/Gt).round().astype(int); kk = np.fft.fftfreq(Ga, 1/Ga).round().astype(int); NN, KK = np.meshgrid(nn, kk, indexing='ij')
X = bump((t-0.5)/0.42)*np.cos(2*np.pi*(5*t+0.1)); Y = bump((t-0.52)/0.40)*np.sin(2*np.pi*3*t)
u = bump(dT(a)/0.11)-bump(dT(a-0.5)/0.11)
v1 = lambda c: bump((((a-c+0.5) % 1)-0.5+0.045)/0.06)-bump((((a-c+0.5) % 1)-0.5-0.045)/0.06)
v = v1(0.25)+v1(0.75)
assert np.abs(u*v).max() == 0 and abs(v.mean()) < 1e-16
W = (dist_FC(T, A) > 1.0/P).astype(float)
cut = ramp((dist_FC(T, A)-r1)/(0.6/P))                        # x,y vanish on the r1-neighbourhood of F^C ...
# ... but the cut-off depends on a: it must respect the parity structure, so symmetrise it under a->a+1/2
cut = cut*np.roll(cut, Ga//2, axis=1)
Q = X[:, None]*u[None]*cut; H = Y[:, None]*v[None]*cut
F2 = lambda f: sf.fft2(f, workers=4)/f.size; I2 = lambda F: sf.ifft2(F, workers=4)*F.size
low = np.maximum(np.abs(NN), np.abs(KK)) <= L
SC = np.where(low, np.where(KK % 2 != 0, 1, -1), g(NN))
th2 = theta(T, A)
nu = max(int((dist_FC((tt+np.arange(P)/P), aa) <= r1+1e-12).sum()) for tt in np.linspace(0, 1/P, 200, endpoint=False) for aa in (0.0, 0.25, 0.5))
print('nu_P of the zero set of theta:', nu, ' |R-| =', sum(1 for r in range(P) if 3*P < 8*r < 5*P), ' |R0| =', sum(1 for r in range(P) if 8*min(r, P-r) <= P), ' 2s =', 2*(P//16))
def correct2(f, V):
    PV = lambda z: I2(F2(z)*V).real
    w, it, ev = cg(lambda z: PV(th2*z), PV(f)); return f-th2*PV(w), it, ev
QC, i1, e1 = correct2(Q, SC == -1); HC, i2, e2 = correct2(H, SC == 1)
print(f'default sign on T^2: forbidden Q {np.abs(F2(Q)[SC==-1]).max():.1e} -> {np.abs(F2(QC)[SC==-1]).max():.1e}, H {np.abs(F2(H)[SC==1]).max():.1e} -> {np.abs(F2(HC)[SC==1]).max():.1e}; its {i1},{i2}; eig {e1:.2e},{e2:.2e}; sup change {np.abs(QC-Q).max():.1e},{np.abs(HC-H).max():.1e}')
print(f'sup|Q^C| {np.abs(QC).max():.2f}, sup|H^C| {np.abs(HC).max():.2f}, sup|Q^C H^C| {np.abs(QC*HC).max():.1e}, mean {np.mean(QC*HC):.1e}; on r1-nbhd of F^C: {np.abs(QC[dist_FC(T,A)<=r1]).max():.1e}')
fQ, fH = F2(QC), F2(HC); fQ[np.abs(fQ) < 1e-19] = 0; fH[np.abs(fH) < 1e-19] = 0
for f_ in (5, 6, 7):
    N1 = 3**f_; ok = N1 >= 16*(L+1); tt0 = time.time()
    G = N1*(Ga+2*int(np.ceil(Gt/N1/2))+2)
    n1 = np.arange(G); na = np.where(n1 > G//2, n1-G, n1); tg = np.arange(G)/G
    ind = (NN+N1*KK) % G
    qd = np.zeros(G, complex); hd = np.zeros(G, complex); np.add.at(qd, ind.ravel(), fQ.ravel()); np.add.at(hd, ind.ravel(), fH.ravel())
    SD = g(na).copy(); lowidx = low.ravel(); vals = SC.ravel()[lowidx]; pos = ind.ravel()[lowidx]
    assert len(set(pos.tolist())) == pos.size              # (5.13): representation is unique
    SD[pos] = vals
    assert np.array_equal(SD, SD[(-n1) % G])
    # inclusion used in 5.8(3)
    dN = np.minimum(n1 % N1, N1-n1 % N1); r = n1 % P
    assert np.all((dN <= L) | ~((8*r > 3*P) & (8*r < 5*P)) | (SD == 1)) and np.all((dN <= L) | ~(8*np.minimum(r, P-r) <= P) | (SD == -1))
    F = lambda f: sf.fft(f, workers=4)/G; I = lambda f: sf.ifft(f, workers=4)*G
    Qd = I(qd).real; Hd = I(hd).real; thd = theta(tg, (N1*tg) % 1)
    out = []
    for fd, V in ((Qd, SD == -1), (Hd, SD == 1)):
        PV = lambda z: I(F(z)*V).real
        psi = PV(fd); w, it, ev = cg(lambda z: PV(thd*z), psi); w = PV(w); fn = fd-thd*w
        out.append((fn, np.abs(psi).max(), it, ev, np.abs(F(fn)[V]).max(), np.abs(thd*w).max()))
    QD, HD = out[0][0], out[1][0]; phi0 = QD*HD
    near = dist_FC(tg, (N1*tg) % 1) <= r1
    print(f'N1=3^{f_}={N1} (N1>=16(L+1): {ok}) G={G}: forbidden before: sup {out[0][1]:.1e},{out[1][1]:.1e}; eig {out[0][3]:.2e},{out[1][3]:.2e}; its {out[0][2]},{out[1][2]}; forbidden after {out[0][4]:.1e},{out[1][4]:.1e}; '
          f'sup corr {out[0][5]:.1e},{out[1][5]:.1e}; flux: sup|phi0| {np.abs(phi0).max():.1e}, int phi0 {phi0.mean():.1e}; on nbhd of F: {np.abs(QD[near]).max():.1e},{np.abs(HD[near]).max():.1e}  [{time.time()-tt0:.0f}s]', flush=True)
    np.savez(f't9c_N{N1}.npz', phi0=phi0, N1=N1, G=G)
