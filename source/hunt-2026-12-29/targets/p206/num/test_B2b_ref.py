import numpy as np
def refine(p, wnd, M2):
    M = len(p); x = np.arange(M) / M
    c = np.fft.fft(p - 2 * np.pi * wnd * x) / M
    c2 = np.zeros(M2, complex); h = M // 2
    c2[:h] = c[:h]; c2[-h + 1:] = c[-h + 1:]
    return (np.fft.ifft(c2) * M2).real + 2 * np.pi * wnd * np.arange(M2) / M2

