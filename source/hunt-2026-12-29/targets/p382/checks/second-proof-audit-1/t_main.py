# Independent test of the constants in 0.5 (0.5)-(0.8), Lemma 7.3 and the main term of (0.1), q = 1, example of Section 15.
# LHS: e^{(1-delta)t} sum_{gamma in Gamma} int_G Phi1(gamma g a_t) Phi2(g) dHaar, computed word by word with exact matrix products.
# RHS: mBR(Phi1) mBR*(Phi2)/kappa_*, mu approximated by the functional of t_ps.py.
import numpy as np
D = np.load("ps.npz"); delta = float(D["delta"]); mu = D["mu"]; X = D["X"]; lab = D["lab"]; kap = 0.83690588
g = {0: (2, 3, 1, 2), 1: (6, 35, 1, 6)}
inv = lambda A: (A[3], -A[1], -A[2], A[0]); g[2] = inv(g[0]); g[3] = inv(g[1]); bar = lambda i: (i+2) % 4
mul = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
bump = lambda x, m, r: np.where(abs(x-m) < r, (1-((x-m)/r)**2)**3, 0.0)*(abs(x-m) < r)
# test functions, given in entries of g; not symmetric under g -> -g
def Phi1(a, b, c, d):            # function of y = b/d, c, d ; supported near y in all of [-8,8], d in (.5,1.7), c in (-1.3,1.1)
    with np.errstate(all='ignore'): y = b/d
    return np.where(abs(d-1.1) < .6, bump(y, .5, 8.5)*(1+.3*np.sin(np.where(np.isfinite(y), y, 0)))*bump(d, 1.1, .6)*bump(c, -.1, 1.2), 0.0)
def Phi2(a, b, c, d):            # function of x = a/c, c, d ; c in (-1.6,-.4), d in (-1,1.4)
    with np.errstate(all='ignore'): x = a/c
    return np.where(abs(c+1.0) < .6, bump(x, -.7, 8.7)*(1+.2*np.cos(np.where(np.isfinite(x), x, 0)))*bump(c, -1.0, .6)*bump(d, .2, 1.2), 0.0)
gl, wl = np.polynomial.legendre.leggauss(48)
def quad(lo, hi): return (lo+hi)/2+(hi-lo)/2*gl, (hi-lo)/2*wl
# mBR(Phi1) = (2/pi) int |d|^{2delta-2} dmu(y) dc dd ; mBR*(Phi2) = (2/pi) int |c|^{2delta-2} dmu(x) dc dd
c, wc = quad(-1.3, 1.1); d, wd = quad(.5, 1.7); C, Dd = np.meshgrid(c, d, indexing='ij'); W = wc[:, None]*wd[None]
mBR = 2/np.pi*sum(m*np.sum(W*Phi1(y*C+1/Dd, y*Dd, C, Dd)*abs(Dd)**(2*delta-2)) for y, m in zip(X, mu))
c, wc = quad(-1.6, -.4); d, wd = quad(-1.0, 1.4); C, Dd = np.meshgrid(c, d, indexing='ij'); W = wc[:, None]*wd[None]
mBRs = 2/np.pi*sum(m*np.sum(W*Phi2(x*C, x*Dd-1/C, C, Dd)*abs(C)**(2*delta-2)) for x, m in zip(X, mu))
rhs = mBR*mBRs/kap
print("mBR", mBR, "mBR*", mBRs, "RHS", rhs)
def words(Tlo, Thi):
    out = []; st = [((i,), g[i]) for i in range(4)]
    while st:
        u, M = st.pop()
        if abs(M[2]) > Thi: continue
        if abs(M[2]) >= Tlo: out.append(M)
        st += [(u+(i,), mul(M, g[i])) for i in range(4) if i != bar(u[-1])]
    return out
n3 = 28; gg, ww = np.polynomial.legendre.leggauss(n3)
q2 = lambda lo, hi: ((lo+hi)/2+(hi-lo)/2*gg, (hi-lo)/2*ww)
uu, wu = q2(-1.3, 1.3); cc, wcc = q2(-1.6, -.4); dd, wdd = q2(-1.0, 1.4)
U, C3, D3 = np.meshgrid(uu, cc, dd, indexing='ij'); W3 = wu[:, None, None]*wcc[None, :, None]*wdd[None, None, :]
for t in (4, 6, 8, 10, 12, 14, 16):
    E = np.exp(t/2); tot = 0; cnt = 0
    for M in words(.05*E, 40*E):          # |c_w| e^{-t/2} = |d(k) c(g)| (1+O(e^-t)) lies in [.2,2.8]
        for sg in (1, -1):
            A = tuple(sg*z for z in M); aw, bw, cw, dw = [float(z) for z in A]
            # x = w^{-1}inf + u/(c_w c e^{t/2}); then c(k) = (c_w x + d_w) c e^{t/2} = u
            x = -dw/cw+U/(cw*C3*E); jac = 1/(abs(cw)*abs(C3)*E)
            a, b = x*C3, x*D3-1/C3
            ck = U                                     # exact by construction
            dk = ((cw*x+dw)*D3-cw/C3)/E                # second row of w g a_t
            dk = (U/(C3*E)*D3-cw/C3)/E
            # first row of k = w g a_t from det = 1 and k^- = w(b/d): b(k)/d(k) = w inf - 1/(c_w (c_w b/d + d_w))
            with np.errstate(all='ignore'):
                km = aw/cw-D3/(cw*(dk*E))
            f1 = Phi1(km*ck+1/np.where(dk == 0, 1, dk), km*dk, ck, dk)
            tot += 2/np.pi**2*np.sum(W3*jac*f1*Phi2(a, b, C3, D3)); cnt += 1
    print(f"t={t} words(+-)={cnt} LHS={np.exp((1-delta)*t)*tot:.6f} ratio LHS/RHS={np.exp((1-delta)*t)*tot/rhs:.4f}", flush=True)
# counting check of the residue: #{w: |c_w|<=T} ~ mu(Lambda)^2/(delta kappa_*) T^{2 delta}
for T in (1e4, 1e5, 1e6, 1e7):
    print("count", T, len(words(0, T))/(T**(2*delta)/(delta*kap)))
