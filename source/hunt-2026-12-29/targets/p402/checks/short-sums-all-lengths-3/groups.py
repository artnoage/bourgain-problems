from schottky import *
def packing(gen, rad=0.985, seed=3):
    """2*gen discs around the first points of the triangular lattice 2(Z+Z e^{i pi/3}), paired at random"""
    w = np.exp(1j*np.pi/3); rng = np.random.default_rng(seed)
    P = np.array([2*(i+j*w) for i in range(-6, 7) for j in range(-6, 7)])
    P = P[np.argsort(np.abs(P-0.13-0.21j))][:2*gen]
    p = rng.permutation(2*gen)
    return Schottky([(P[p[2*i]], rad*rng.uniform(0.97, 1), P[p[2*i+1]], rad*rng.uniform(0.97, 1), rng.uniform(0, 2*np.pi)) for i in range(gen)])
def size(S, o, o1, X):
    Z, E, M = S.orbit(o1, o[1]/(2*X)); return Z, E, M, coshd(o, (Z, E))
if __name__ == "__main__":
    o, o1 = (0.2+1.0j, 1.3), (-0.4+0.3j, 1.6)
    for gen in (4, 6, 8, 10):
        S = packing(gen)
        Xs = [30, 100, 300, 1000]
        Z, E, M, D = size(S, o, o1, Xs[-1])
        N = [int((D <= X).sum()) for X in Xs]
        sl = [np.log(N[i+1]/N[i])/np.log(Xs[i+1]/Xs[i]) for i in range(len(N)-1)]
        print("generators", gen, "gap %.3f" % S.gap, "N(X)", N, "slopes", np.round(sl, 3))
