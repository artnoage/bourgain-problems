"""The transform (6.1) for the comb F = R minus (kP, kP+gP), as a function of zeta = z/P (see n8_comb.py)."""
import numpy as np

def h_comb(zeta, g):
    ratio = np.exp(1j * np.pi * g) * np.expm1(2j * np.pi * (zeta - g)) / np.expm1(2j * np.pi * zeta)
    lg = np.log(np.abs(ratio)) + 1j * np.mod(np.angle(ratio), 2 * np.pi)
    w = np.exp(0.5 * (1j * np.pi - lg))
    return np.pi * (w - 1) / (w + 1)
