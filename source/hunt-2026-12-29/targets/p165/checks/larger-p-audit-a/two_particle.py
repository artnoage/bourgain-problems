"""Audit A: second derivation of the interaction Morawetz identity (two-particle form), numerical test.

w(x,y) = v(x) v(y),   i w_t + Lap w = (|v(x)|^{p-1}+|v(y)|^{p-1}) w + G,   G = F(x)v(y)+v(x)F(y),
D = d_y - d_x,  D_+ = d_y + d_x,  theta = sgn(y-x) zeta(x) zeta(y),   2 M = Im iint theta conj(w) D w.

Claim (derived in AUDIT.md):
 2 M' =  4 int zeta^2 rho_x^2 + 4 int (zeta^2)' rho rho_x                                   (diagonal part of -1/4 D theta (D^2+D_+^2)|w|^2)
        + iint (D theta)_reg |Dw|^2 + iint (D_+ theta) Re(conj(Dw) D_+w)
        - 1/2 iint (D theta)_reg Lap |w|^2
        + 2 kappa int zeta^2 |v|^{p+3} + 2 (p-1)/(p+1) iint sgn(y-x) zeta(x) zeta'(y) rho(x)|v(y)|^{p+1}
        + 2 iint theta Re(conj(Dw) G) + 8 int zeta^2 rho Re(conj(v)F) + iint (D theta)_reg Re(conj(w) G)
 with (D theta)_reg = sgn(y-x)(zeta(x)zeta'(y) - zeta'(x)zeta(y)),  D_+ theta = sgn(y-x)(zeta'(x)zeta(y)+zeta(x)zeta'(y)).
"""
import numpy as np
import morawetz_identity as mi

def run(p, d, amp, seed):
    rng = np.random.default_rng(seed)
    x, k, Lx = mi.setup()
    h = Lx / len(x)
    spec = (rng.normal(size=len(x)) + 1j * rng.normal(size=len(x))) * (np.abs(k) < 4 * d) / np.sqrt(1 + k**2)
    V = np.fft.ifft(spec); V *= amp / np.sqrt(np.mean(np.abs(V)**2))
    V = V + 0.7 * amp * np.exp(0.9j * 2 * np.pi * 3 * x / Lx)
    P = lambda f: np.fft.ifft(mi.rho(k / d) * np.fft.fft(f))
    v = P(V); nl = P(np.abs(V) ** (p - 1) * V); F = nl - np.abs(v) ** (p - 1) * v
    D = lambda f, m=1: mi.D(f, k, m)
    vx, vxx = D(v), D(v, 2)
    vt = 1j * vxx - 1j * nl; vtx = D(vt)
    z = mi.smoothstep((x + 3.5) / 1.5) * (1 - mi.smoothstep((x - 2.0) / 1.2)); z1 = D(z).real
    r = np.abs(v)**2; rx = 2 * (np.conj(v) * vx).real; rxx = 2 * (np.abs(vx)**2 + (np.conj(v) * vxx).real)
    j = (np.conj(v) * vx).imag; rt = 2 * (np.conj(v) * vt).real; jt = (np.conj(vt) * vx + np.conj(v) * vtx).imag
    S = lambda f, g: mi.dbl(f, g, k, Lx, x)          # iint sgn(y-x) f(x) g(y)
    I = lambda f: (np.sum(f) * h).real
    direct = 2 * (S(z * rt, z * j) + S(z * r, z * jt)).real
    A = np.conj(v) * vx
    e = np.abs(vx)**2
    def Dreg(terms):   # iint sgn (z(x)z1(y)-z1(x)z(y)) sum f(x)g(y)
        return sum((S(z * f, z1 * g) - S(z1 * f, z * g)) for f, g in terms).real
    def Dplus(terms):
        return sum((S(z * f, z1 * g) + S(z1 * f, z * g)) for f, g in terms).real
    diag = 4 * I(z**2 * rx**2) + 4 * I(2 * z * z1 * r * rx)
    absDw2 = [(r, e), (e, r), (-np.conj(A), A), (-A, np.conj(A))]            # |v(x)v_y - v_x v(y)|^2
    t1 = Dreg(absDw2)
    t2 = Dplus([(r, e), (-e, r)])                                            # Re(conj(Dw) D_+ w)
    t3 = -0.5 * Dreg([(rxx, r), (r, rxx)])
    kap = 2 * (p - 1) / (p + 1); vp1 = np.abs(v)**(p + 1)
    t4 = 2 * kap * I(z**2 * np.abs(v)**(p + 3)) + 2 * (p - 1) / (p + 1) * S(z * r, z1 * vp1).real
    vF = np.conj(v) * F; vxF = np.conj(vx) * F
    # conj(Dw) G = (conj v(x) conj v_y(y) - conj v_x(x) conj v(y)) (F(x)v(y)+v(x)F(y))
    DwG = [(vF, np.conj(vx) * v), (r, vxF), (-vxF, r), (-np.conj(vx) * v, vF)]
    t5 = 2 * sum(S(z * f, z * g) for f, g in DwG).real + 8 * I(z**2 * r * vF.real) + Dreg([(vF, r), (r, vF)])
    tot = diag + t1 + t2 + t3 + t4 + t5
    return direct, tot, diag, t1, t2, t3, t4, t5

if __name__ == '__main__':
    for p in (5.0, 5.4, 6.0):
        for d, amp, seed in ((6.0, 0.6, 11), (12.0, 0.9, 12), (9.0, 1.3, 13)):
            r = run(p, d, amp, seed)
            print(f'p={p} d={d}: 2M\' direct={r[0]:.10e} two-particle={r[1]:.10e} rel={(r[0]-r[1])/abs(r[0]):.1e} | diag={r[2]:.3e} t1={r[3]:.2e} t2={r[4]:.2e} t3={r[5]:.2e} t4={r[6]:.3e} t5={r[7]:.2e}')
