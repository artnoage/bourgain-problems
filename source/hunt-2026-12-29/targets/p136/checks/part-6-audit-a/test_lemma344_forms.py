import numpy as np
def forms(m):
    n = 2 * m + 3
    D = lambda j: np.eye(n)[j]
    Y = lambda j: np.eye(n)[m + 1 + j]
    E = np.array([D(j) - 2 * D(j + 1) for j in range(m)] + [Y(m + 1)])
    A = np.array([Y(j + 1) - Y(j) for j in range(m + 1)])
    B = np.array([Y(j + 1) + Y(j) - D(j) for j in range(m + 1)])
    return n, E, A, B

def vdir(i, m):
    th = [i / 2**m]
    for j in range(m + 1): th.append(min(th[-1], 2.0**-j - th[-1]))
    return np.concatenate([2.0**-np.arange(m + 1), th])

def xi_from(e, y, m):
    n = 2 * m + 3
    X = np.zeros(n)
    for j in range(1, m + 1): X[j] = (X[j - 1] - e[j - 1]) / 2
    X[m + 1:2 * m + 2] = y; X[2 * m + 2] = e[m]
    return X

