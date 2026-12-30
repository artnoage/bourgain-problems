"""Operator norms of the kernels |x-y|^{iT} between separated arcs of two circles (E2),(E3)."""
import numpy as np
def opnorm(z1, r1, I, z2, r2, J, T, extra=1.0):
    # arc length quadrature with enough points
    LI = I[1]-I[0]; LJ = J[1]-J[0]
    nI = int(extra*(T*LI*1.6/ (2*np.pi)*6+60)); nJ = int(extra*(T*LJ*1.6/(2*np.pi)*6+60))
    xg, wg = np.polynomial.legendre.leggauss(min(nI, 2600)); yg, vg = np.polynomial.legendre.leggauss(min(nJ, 2600))
    s = I[0]+(xg+1)/2*LI; ws = wg*LI/2; r = J[0]+(yg+1)/2*LJ; wr = vg*LJ/2
    x = z1+r1*np.exp(1j*s/r1); y = z2+r2*np.exp(1j*r/r2)
    K = np.exp(1j*T*np.log(np.abs(x[:, None]-y[None, :])))
    K = np.sqrt(ws)[:, None]*K*np.sqrt(wr)[None, :]
    # power iteration
    v = np.random.default_rng(0).normal(size=K.shape[1])+0j; v /= np.linalg.norm(v)
    for _ in range(200):
        u = K@v; w = K.conj().T@u; nn = np.linalg.norm(w); v = w/nn
    return np.sqrt(nn)
Ts = [200, 400, 800, 1600, 3200]
def table(name, *a):
    v = [opnorm(*a, T) for T in Ts]
    rates = [np.log2(v[i]/v[i+1]) for i in range(len(v)-1)]
    print(f"{name:58s}", " ".join(f"{q:.4f}" for q in v), "| local exponents", " ".join(f"{q:.3f}" for q in rates))
# E3 (1): one circle, opposite arcs: theta != 0 -> T^{-1/2}
table("same circle, opposite arcs (case 1, expected 1/2)", 0, 1.0, (-.4, .4), 0, 1.0, (np.pi-.4, np.pi+.4))
# orthogonal circles, crossing points p,q: x near p, y near q (case 4, expected 1/4 with log)
r1 = r2 = 1.0; z1 = 0; z2 = np.sqrt(2)  # crossing points (1/sqrt2)(1 +- i)
p, q = (1+1j)/np.sqrt(2), (1-1j)/np.sqrt(2)
s0 = np.angle(p-z1); r0 = np.angle(q-z2)
table("orthogonal circles at the crossing points (case 4)", z1, 1.0, (s0-.35, s0+.35), z2, 1.0, (r0-.35, r0+.35))
# orthogonal circles: y at crossing point q, x on S1 far from the crossing point (case 3 only)
table("orthogonal, x away from crossing (case 3, expected 1/4)", z1, 1.0, (s0+.6, s0+1.3), z2, 1.0, (r0-.35, r0+.35))
# orthogonal: neither
table("orthogonal, both away, theta small somewhere", z1, 1.0, (s0+.6, s0+1.3), z2, 1.0, (r0-1.5, r0-.6))
