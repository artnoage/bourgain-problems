"""
Fast version of F and G: sine part by FFT, localised part (r_sigma, q_sigma, y <= 9) by matrices.
Same trapezoidal grid for both parts, so the sum is spectrally accurate.
"""
import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline
from dw import Waves, Q, w


class FastDFT:
    def __init__(self, M=2 ** 16, dy=0.05, Kmax=8.0, L=9.0, dkc=0.02):
        self.M, self.dy = M, dy
        self.dk = 2 * np.pi / (M * dy)
        self.nk = int(Kmax / self.dk)
        self.k = self.dk * np.arange(0, self.nk + 1)      # k >= 0 incl. 0
        self.ny = M // 2
        self.y = dy * np.arange(self.ny)                   # y >= 0, up to M dy/2
        kc = np.concatenate([[1e-7], np.arange(dkc, Kmax + 5 * dkc, dkc)])
        n = int(round(L / 0.001))
        W = Waves(kc, L=L, n=n)
        step = int(round(dy / 0.001))
        self.nl = n // step + 1
        self.delta, self.r, self.q = {}, {}, {}
        kfull = np.concatenate([-kc[::-1], kc])
        for s in "+-":
            d = np.concatenate([-W.delta[s][::-1], W.delta[s]])
            self.delta[s] = make_interp_spline(kfull, d, k=5)(self.k)
            yl = W.y[::step]
            pl = W.p[s][:, ::step]
            ql = W.q[s][:, ::step]
            rl = pl - np.sin(np.outer(kc, yl) + W.delta[s][:, None])
            for name, arr in (("r", rl), ("q", ql)):
                full = np.concatenate([-arr[::-1], arr], axis=0)
                val = make_interp_spline(kfull, full, k=5, axis=0)(self.k)
                getattr(self, name)[s] = val            # (nk+1) x nl
        self.wy = np.full(self.ny, dy)
        self.wy[0] = dy / 2

    def F(self, fp, fm):
        """fp(y)=f(y), fm(y)=f(-y) on self.y. returns F_+, F_- at k>=0"""
        out = {}
        for s, sg in (("+", 1), ("-", -1)):
            fs = 0.5 * (fp + sg * fm)
            g = np.zeros(self.M, complex)
            g[: self.ny] = self.wy * fs
            hat = np.fft.fft(g)                       # sum g e^{-iky}
            hm = hat[: self.nk + 1]
            hp = np.fft.ifft(g)[: self.nk + 1] * self.M   # sum g e^{+iky}
            d = self.delta[s]
            sinpart = (np.exp(1j * d) * hp - np.exp(-1j * d) * hm) / 2j
            loc = self.r[s] @ (self.wy[: self.nl] * fs[: self.nl]) - self.q[s] @ (self.wy[: self.nl] * np.conj(fs[: self.nl]))
            out[s] = 2 * (sinpart + loc)
        return out

    def G(self, h):
        """h[s] on k>=0, odd. returns (f(y), f(-y)), y>=0"""
        parts = {}
        for s in "+-":
            d = self.delta[s]
            # (1/pi) int_0^inf p h + q conj(h)
            g = np.zeros(self.M, complex)
            g[: self.nk + 1] = np.exp(1j * d) * h[s]
            e1 = np.fft.ifft(g) * self.M           # sum e^{iky}
            g[: self.nk + 1] = np.exp(-1j * d) * h[s]
            e2 = np.fft.fft(g)
            sinpart = (e1 - e2)[: self.ny] / 2j
            loc = np.zeros(self.ny, complex)
            loc[: self.nl] = h[s] @ self.r[s] + np.conj(h[s]) @ self.q[s]
            parts[s] = self.dk / np.pi * (sinpart + loc)
        return parts["+"] + parts["-"], parts["+"] - parts["-"]


def BT_norm(k, h, T, N, filt=None):
    """B_T norm (2.11) of an odd function given on k>=0 (decaying before the end of the grid)"""
    n = len(k) - 1
    full = np.concatenate([h, [0.0], -h[1:][::-1]])   # periodic odd extension, length 2n+2? use 2n+1 + 1
    m = len(full)
    dk = k[1]
    xi = 2 * np.pi * np.fft.fftfreq(m, dk)
    hh = np.fft.fft(full)
    if filt is not None:
        hh = hh * np.exp(-(np.abs(xi) / filt) ** 16)
    kk = np.concatenate([k, [k[-1] + dk], -k[1:][::-1]])
    om = np.sqrt(kk ** 2 + 1 / T) / (1 + kk ** 2)
    tot = 0
    parts = []
    for b in range(N + 1):
        db = np.fft.ifft((1j * xi) ** b * hh)
        v = np.sqrt(np.sum(np.abs(om ** (-(N - b)) * db) ** 2) * dk)
        parts.append(v)
        tot += v
    return tot, parts
