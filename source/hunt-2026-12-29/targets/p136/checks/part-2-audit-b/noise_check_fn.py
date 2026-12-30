import numpy as np
def S_GL(M, f, n=40):
    x, w = np.polynomial.legendre.leggauss(n); q = np.pi/2+(x+1)*np.pi/4; w = w*np.pi/4; s2 = np.sin(q)**2
    c = M.mu*(1+M.vs*f)*s2; v = np.sqrt(c/10)
    for _ in range(100):
        m = (1-v*v)*(1-9*v*v)**3; dm = -2*v*(1-9*v*v)**3-54*v*(1-v*v)*(1-9*v*v)**2
        d = (10*v*v-c*m)/(20*v-c*dm); v = v-d
        if np.max(np.abs(d)) < 1e-17: break
    return float(np.dot(w, v))
