#!/usr/bin/env python3
# Floating point observations, no proof.
# G4: Lemma 3(c) in dimension one with bumps that depend on the component and on the index.
#     The quotient  sup_x  sum_a |phi_a(D) f(x)|^2 / int b(1+b|y|)^{-N0} |f(x-y)|^2 dy
#     must stay bounded when the number of frequencies grows.
# G5: Lemma 13 (weights) for a model of the operators: the quotient of the two sides must stay
#     bounded when the number of parents grows, for sigma = max over xi of the overlapping masses.
import numpy as np
rng = np.random.default_rng(344)

def bump(x):
    y = np.zeros_like(x)
    m = np.abs(x) < 1
    y[m] = np.exp(1 - 1 / (1 - x[m] ** 2))
    return y

def g4():
    print('G4  Lemma 3(c), n=1, N0=4, components: 6, periodic grid')
    M = 4096                               # points on the circle, frequencies are integers
    x = np.arange(M) / M
    k = np.fft.fftfreq(M, 1 / M)
    dist = np.minimum(x, 1 - x)
    worst = 0
    for b in (4, 16, 64):
        for spread in (1, 4, 16, 40):      # number of cells of width b that carry spectrum
            q = 0
            for rep in range(6):
                comps = 6
                num = np.zeros(M); den_f = np.zeros(M)
                for w in range(comps):
                    F = (rng.normal(size=M) + 1j * rng.normal(size=M)) * (np.abs(k) <= b * spread / 2)
                    if rep % 2:            # coherent case: all phases equal (a peak)
                        F = 1.0 * (np.abs(k) <= b * spread / 2)
                    f = np.fft.ifft(F) * M
                    den_f += np.abs(f) ** 2
                    for a in range(-spread, spread + 1):
                        shift, scale = rng.uniform(-.3, .3), rng.uniform(.6, 1.0)
                        num += np.abs(np.fft.ifft(F * bump((k / b - a - shift) / scale)) * M) ** 2
                ker = b * (1 + b * dist) ** -4.0 / M
                den = np.real(np.fft.ifft(np.fft.fft(ker) * np.fft.fft(den_f)))
                q = max(q, np.max(num / den))
            worst = max(worst, q)
            print('   b=%3d cells=%3d  largest quotient %.3f' % (b, spread, q))
    print('   largest quotient over all cases %.3f' % worst)

def g5():
    print('G5  Lemma 13, model on a circle: K_A = projection to a frequency block, d_A = f_A * conj(g_A)')
    M = 2048
    k = np.fft.fftfreq(M, 1 / M)
    worst = {}
    for p in (2.2, 3.0, 3.8):
        q = p / 2
        for NA in (4, 16, 64):
            best = 0
            for rep in range(12):
                # blocks of frequencies; block j is used by several parents whose masses add up to sigma
                width = M // (4 * NA)
                m = rng.exponential(size=NA); m /= m.sum()
                over = 1 + rep % 4
                block = np.arange(NA) // over
                sigma = max(m[block == j].sum() for j in set(block))
                sumK = np.zeros(M, complex); S = np.zeros(M); rhs = 0
                us, ds = [], []
                for A in range(NA):
                    lo = 8 + block[A] * width
                    filt = ((k >= lo) & (k < lo + width)).astype(float)
                    filt = np.real(np.fft.ifft(np.fft.fft(filt) * np.fft.fft(np.ones(5) / 5, M)))
                    c = rng.normal(size=2 * width) + 1j * rng.normal(size=2 * width) if rep % 3 else np.ones(2 * width)
                    F = np.zeros(M, complex); F[lo:lo + 2 * width] = c
                    f = np.fft.ifft(F) * M
                    G = np.zeros(M, complex); G[0:width] = rng.normal(size=width)
                    g = np.fft.ifft(G) * M
                    amp = np.sqrt(m[A])
                    f *= amp / np.max(np.abs(f)); g *= amp * rng.uniform(.05, 1) / np.max(np.abs(g))
                    u = np.abs(f) ** 2 + np.abs(g) ** 2
                    d = f * np.conj(g)
                    ker = np.fft.ifft(filt)
                    sumK += np.fft.ifft(filt * np.fft.fft(d))
                    S += np.real(np.fft.ifft(np.fft.fft(np.abs(ker)) * np.fft.fft(u)))
                    us.append(u); ds.append(d)
                S = np.maximum(S, 1e-300)
                lhs = np.mean(S ** (q - 2) * np.abs(sumK) ** 2)
                for A in range(NA):
                    rhs += m[A] ** (1 - q) * np.mean(us[A] ** (q - 2) * np.abs(ds[A]) ** 2)
                rhs *= sigma ** (q - 1)
                best = max(best, lhs / rhs)
            worst[(p, NA)] = best
            print('   p=%.1f parents=%3d  largest quotient %.4f' % (p, NA, best))
    # constant that the proof gives in this model: 2 * pi/sin * ... is not needed; only boundedness is observed

if __name__ == '__main__':
    g4()
    g5()
