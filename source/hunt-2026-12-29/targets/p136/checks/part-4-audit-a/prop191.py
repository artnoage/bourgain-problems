"""Direct integration for Proposition 19.1 (interaction picture, RK4 in the variables a_n = e^{i omega_n t} u_n).
System: i u_n' = omega_n u_n + lam * sum_{n1+n2=n+m} u_n1 u_n2 conj(u_m)  +  F-part,
Galerkin truncation to |n_i| <= R.  Convolutions by FFT (zero padded).
Compared: |u_0(t)|^2-|u_0(0)|^2  against 4*lam*eps^4*t.
Optional sextic term F_6 = c6 * sum u u u ubar ubar ubar (local quintic), coefficient of the equation: 3 c6 |u|^4 u."""
import numpy as np, sys

def run(G, p, q, lam, eps, c6=0.0, R=8, c2=0.05, nsteps=4000, sign_check=False):
    G = np.array(G, float); p = np.array(p); q = np.array(q)
    assert abs(p @ G @ q) < 1e-13, p @ G @ q
    M = 8 * R            # enough zero padding for the quintic term too
    M = max(M, 6 * R + 2)
    M = int(2 ** np.ceil(np.log2(M)))
    k = np.fft.fftfreq(M, 1.0 / M).round().astype(int)
    KX, KY = np.meshgrid(k, k, indexing='ij')
    mask = (np.abs(KX) <= R) & (np.abs(KY) <= R)
    om = G[0, 0] * KX ** 2 + 2 * G[0, 1] * KX * KY + G[1, 1] * KY ** 2
    a = np.zeros((M, M), complex)
    a[0, 0] = eps; a[tuple(p)] = eps; a[tuple(p + q)] = eps; a[tuple(q)] = 1j * eps
    def nl(t, a):
        u = a * np.exp(-1j * om * t) * mask
        phys = np.fft.ifft2(u) * M * M
        w = lam * np.abs(phys) ** 2 * phys + 3 * c6 * np.abs(phys) ** 4 * phys
        f = np.fft.fft2(w) / (M * M)
        return -1j * f * np.exp(1j * om * t) * mask
    T = c2 / eps ** 2
    h = T / nsteps
    t = 0.0
    out = []
    a00 = abs(a[0, 0]) ** 2
    for st in range(nsteps):
        k1 = nl(t, a); k2 = nl(t + h / 2, a + h / 2 * k1); k3 = nl(t + h / 2, a + h / 2 * k2); k4 = nl(t + h, a + h * k3)
        a = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += h
        if (st + 1) % (nsteps // 5) == 0:
            d = abs(a[0, 0]) ** 2 - a00
            out.append((t * eps ** 2, d / eps ** 2, 4 * lam * eps ** 2 * t, d / (4 * lam * eps ** 4 * t)))
    mass = np.sum(np.abs(a) ** 2)
    return out, mass

if __name__ == "__main__":
    tests = [
        ("square, p=(1,0), q=(0,1)", [[1, 0], [0, 1]], (1, 0), (0, 1)),
        ("rectangular ratio sqrt2-1, p=(1,0), q=(0,1)", [[1, 0], [0, 2 ** .5 - 1]], (1, 0), (0, 1)),
        ("oblique G=[[2,1],[1,3]]: p=(1,0), q=(1,-2)", [[2, 1], [1, 3]], (1, 0), (1, -2)),
        ("oblique G=[[1,sqrt2/2... ]] with p=(1,1), q=(1,-1) (g11=g22)", [[1, 0.3], [0.3, 1]], (1, 1), (1, -1)),
    ]
    for name, G, p, q in tests:
        for lam in (1.0, -0.7):
            for eps in (0.1, 0.05):
                for c6 in (0.0, 0.8):
                    out, mass = run(G, p, q, lam, eps, c6)
                    s = "; ".join("eps^2 t=%.3f: D/eps^2=%.5f pred=%.5f ratio=%.4f" % o for o in out[::2])
                    print(name, "lam", lam, "eps", eps, "c6", c6, "|", s, "| mass/eps^2 = %.10f" % (mass / eps ** 2))
