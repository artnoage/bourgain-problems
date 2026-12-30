"""Instability of (B1): T = -2i eps artanh(rho z), rho = tanh(1/(4 eps)); u outer, |u|^2 = (1 +- sqrt(1-4|T|^2))/2 (+ on the upper, - on the lower
half circle), w = T/u, f = u+conj(w), g = u-conj(w).  Then g^(n) = f^(n) (n>=0), -f^(n) (n<0) and | |f|^2-1 | = | |g|^2-1 | = 2|Re T| <= pi eps."""
import numpy as np
def wind(h): return np.sum(np.angle(np.roll(h, -1)/h))/(2*np.pi)
for eps, L in [(0.2, 14), (0.1, 16), (0.06, 20), (0.05, 21)]:
    n = 2**L; x = (np.arange(n)+0.5)/n; z = np.exp(2j*np.pi*x); rho = np.tanh(1/(4*eps))
    T = -2j*eps*np.arctanh(rho*z); D = np.sqrt(np.maximum(1-4*np.abs(T)**2, 0)); up = x < 0.5
    x1 = np.where(up, (1+D)/2, 2*np.abs(T)**2/(1+D))          # stable form of (1-D)/2
    c = np.fft.fft(0.5*np.log(x1)); k = np.fft.fftfreq(n, 1/n); m = np.where(k > 0, 2, np.where(k == 0, 1, 0)); u = np.exp(np.fft.ifft(c*m))
    w = T/u; f = u+w.conj(); g = u-w.conj(); fh = np.fft.fft(f)/n; gh = np.fft.fft(g)/n; lam = np.where(k >= 0, 1, -1)
    print("eps=%.2f  1-rho=%.1e  max||f|-1|=%.4f  max||g|-1|=%.4f  (pi eps/2=%.4f)  pattern error %.1e  windings f,g = %.6f, %.6f  |T|max=%.6f"
          % (eps, 1-rho, abs(abs(f)-1).max(), abs(abs(g)-1).max(), np.pi*eps/2, abs(gh-lam*fh).max(), wind(f), wind(g), abs(T).max()))
