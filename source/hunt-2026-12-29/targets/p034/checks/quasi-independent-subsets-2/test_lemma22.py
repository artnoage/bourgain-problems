"""Lemma 2.2 for some progressive sequences: Monte Carlo mean of the maximum norm / number of terms, compared with 2/pi = 0.6366.
The norm is computed on a finite subgroup / grid of the dual group, i.e. a lower bound of the true norm (exact for the finite groups)."""
import numpy as np
from itertools import product

rng = np.random.default_rng(1)


def mean_norm(chars, trials=4000):
    k = chars.shape[1]
    w = np.exp(2j * np.pi * rng.random((trials, k)))
    return np.abs(w @ chars.T).max(1).mean() / k


def cyc(n, seq):
    x = np.arange(n)[:, None]
    return np.exp(2j * np.pi * x * np.array(seq)[None, :] / n)


def grp(orders, seq):
    G = np.array(list(product(*[range(q) for q in orders])))
    return np.exp(2j * np.pi * (G / np.array(orders)) @ np.array(seq).T)


print("Z/2^7, (64,32,16,8,4,2,1): %.4f" % mean_norm(cyc(128, [64, 32, 16, 8, 4, 2, 1])))
print("Z/3^5, (81,27,9,3,1):      %.4f" % mean_norm(cyc(243, [81, 27, 9, 3, 1])))
print("Z (grid 1024), (64,...,1): %.4f" % mean_norm(cyc(1024, [64, 32, 16, 8, 4, 2, 1])))
print("F_2^8, unit vectors:       %.4f" % mean_norm(grp([2] * 8, np.eye(8, dtype=int))))
print("F_3^6, unit vectors:       %.4f" % mean_norm(grp([3] * 6, np.eye(6, dtype=int))))
print("Z/4+Z/8+Z/2 mixed:         %.4f" % mean_norm(grp([4, 8, 2], [[2, 0, 0], [0, 4, 1], [1, 2, 0], [0, 1, 1], [0, 0, 1]])))
