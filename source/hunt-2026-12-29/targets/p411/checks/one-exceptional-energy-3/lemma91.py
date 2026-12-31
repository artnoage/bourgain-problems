"""Lemma 9.1: Re m(e+i0) = l~'(e) for a.e. e in the spectrum (acceleration one).
m_y(z) = int <d0,(z-h(x+iy))^{-1} d0> dx by backward/forward continued fractions along one long orbit
(ergodic average). l~'(e) = Re m_{y1}(e) for real e, because l~(e) = L(e,y1) - 2 pi y1."""
import numpy as np
from density_lib import box, GOLD


def m_orbit(vf, z, y, w=GOLD, N=200000, x=0.2, burn=4000):
    z = np.asarray(z, dtype=complex)
    n = np.arange(-burn, N+burn)
    ph = x + n*w
    ph -= np.floor(ph)
    v = vf(ph + 1j*y)
    T = len(n)
    mr = np.zeros((T, z.size), dtype=complex)     # 1/(z-v(n)-m(n+1))
    cur = np.zeros(z.size, dtype=complex)
    for k in range(T-1, -1, -1):
        cur = 1/(z - v[k] - cur)
        mr[k] = cur
    cur = np.zeros(z.size, dtype=complex)
    tot = np.zeros(z.size, dtype=complex)
    for k in range(T-1):
        # cur = left m-function of the sites < k
        if burn <= k < T-burn:
            tot += 1/(z - v[k] - cur - mr[k+1])
        cur = 1/(z - v[k] - cur)
    return tot/(T-2*burn)


pots = {
    "GPS a=2.5 b=0.3": (lambda z: 5*np.cos(2*np.pi*z)/(1-0.3*np.cos(2*np.pi*z)),
                        lambda x: -10*np.pi*np.sin(2*np.pi*x)/(1-0.3*np.cos(2*np.pi*x))**2),
    "5cos+0.6 sin4pi x": (lambda z: 5*np.cos(2*np.pi*z)+0.6*np.sin(4*np.pi*z),
                          lambda x: -10*np.pi*np.sin(2*np.pi*x)+2.4*np.pi*np.cos(4*np.pi*x)),
}
rng = np.random.default_rng(11)
for name, (vf, dvf) in pots.items():
    E, a, c, edge = box(lambda t: np.real(vf(t)), dvf, GOLD, 4000, 0.31)
    ok = np.where(edge < 1e-10)[0]
    e = E[rng.choice(ok, 24, replace=False)]
    e.sort()
    ref = m_orbit(vf, e+0j, 0.02, N=60000).real
    ref2 = m_orbit(vf, e+0j, 0.04, N=60000).real
    print(name, " max |Re m_{0.02}-Re m_{0.04}| = %.1e" % abs(ref-ref2).max())
    if name.startswith("GPS"):
        A, b = 2.5, 0.3
        C = b*e+2*A
        ex = b/np.sqrt(C*C-4*b*b)
        print("   explicit l~' agrees with Re m_{0.02}: %.1e" % abs(ex-ref).max())
    res = []
    for eps in (1e-1, 1e-2, 1e-3, 1e-4):
        m = m_orbit(vf, e+1j*eps, 0.0, N=200000)
        res.append(m)
        d = m.real-ref
        print("   eps=%.0e: |Re m(e+i eps) - l~'(e)|: median %.4f, 80%%-quantile %.4f, max %.4f ;  median density -Im m/pi = %.4f" % (
            eps, np.median(abs(d)), np.quantile(abs(d), .8), abs(d).max(), np.median(-m.imag/np.pi)))
