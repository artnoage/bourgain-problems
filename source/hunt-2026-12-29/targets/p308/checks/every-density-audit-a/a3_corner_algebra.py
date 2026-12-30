# Section 3: (i) exact check of the algebra of Steps 1 and 2 of Lemma 3.3 for random exteriors with one, two, three or four cuts
#            (ii) an exterior with closed corner; quantitative check of Lemma 3.1, 3.2 and of the openness after the cut.
import numpy as np, sys
from geom import Shape, nb, CORN
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
L, K = 24, 20
E, C1 = 0.7, 5.0

def adj(sites):
    ix = {x: i for i, x in enumerate(sites)}
    A = np.zeros((len(sites), len(sites)))
    for x in sites:
        for y in nb(x):
            if y in ix: A[ix[x], ix[y]] = 1
    return A, ix

def randTheta(n, scale):
    R = rng.normal(size=(n, n)); R = (R+R.T)/2*scale
    B = rng.normal(size=(n, max(1, n//3)))*np.sqrt(scale/n)
    return R+1j*B@B.T

def eliminate(V, Th, Vp, vR):
    """Theta' for V' subset V from Theta for V and potentials vR on R = V minus V'"""
    R = [x for x in V.V if x not in Vp.Vs]
    Zi = {z: i for i, z in enumerate(V.Z)}
    m = len(R); nZ = len(Vp.Z)
    MR = np.zeros((m, m), complex)
    for i, x in enumerate(R):
        for j, y in enumerate(R):
            MR[i, j] = (1 if y in nb(x) else 0)-Th[Zi[x], Zi[y]]
        MR[i, i] += vR[x]-E
    Cp = np.zeros((nZ, m), complex); T0 = np.zeros((nZ, nZ), complex)
    for i, z in enumerate(Vp.Z):
        for j, y in enumerate(R):
            Cp[i, j] = (1 if y in nb(z) else 0)-(Th[Zi[z], Zi[y]] if z in Zi else 0)
        if z in Zi:
            for j, z2 in enumerate(Vp.Z):
                if z2 in Zi: T0[i, j] = Th[Zi[z], Zi[z2]]
    return T0+Cp@np.linalg.solve(MR, Cp.T), R

# (i): explicit exterior graph: a collar of 3 layers around Q plus random couplings; all objects by the definitions (2.2)
def algebra(ncut):
    Q = Shape(L, {c: K for c in CORN})
    B = L+3
    ext0 = [(a, b) for a in range(-B, B+1) for b in range(-B, B+1) if (a, b) not in Q.Vs]
    cuts = [CORN[i] for i in rng.permutation(4)[:ncut]]
    shapes = [Q]
    for c in cuts: shapes.append(shapes[-1].cut(c))
    j = rng.integers(0, ncut)
    V, Vp, c = shapes[j], shapes[-1], cuts[j]
    pot = {x: E+rng.uniform(-8, 8) for x in ext0}
    for x in Q.V: pot[x] = E+rng.uniform(-C1, C1)
    im = {x: (rng.exponential(1) if rng.random() < .1 else 0) for x in ext0}
    def objs(S):
        ext = [x for x in ext0]+[x for x in Q.V if x not in S.Vs]
        A, ix = adj(ext)
        far = [x for x in ext0 if max(abs(x[0]), abs(x[1])) == B]
        r2 = np.random.default_rng(5)
        for _ in range(60):
            x, y = far[r2.integers(len(far))], far[r2.integers(len(far))]
            if x != y: A[ix[x], ix[y]] = A[ix[y], ix[x]] = 1
        T = A.astype(complex)
        for x in ext: T[ix[x], ix[x]] = pot[x]-E-1j*im.get(x, 0)
        M = np.zeros((len(S.Z), len(ext)))
        for i, z in enumerate(S.Z):
            for y in nb(z):
                if y in ix: M[i, ix[y]] = 1
        TiM = np.linalg.solve(T, M.T.astype(complex))
        return ext, ix, T, M, TiM, M@TiM
    e1 = objs(V); e2 = objs(Vp)
    Th, Thp = e1[5], e2[5]
    Th2, R = eliminate(V, Th, Vp, pot)
    dev0 = abs(Th2-Thp).max()/abs(Thp).max()
    # Step 1/2 with arbitrary boundary data y' on Z'
    yp = rng.normal(size=len(Vp.Z))+1j*rng.normal(size=len(Vp.Z))
    psi = {z: yp[i] for i, z in enumerate(Vp.Z)}
    sol = -e2[4]@yp
    for x, i in e2[1].items(): psi[x] = sol[i]
    yhat = np.array([psi[z] for z in V.Z])
    Ty = Th@yhat
    Tpy = dict(zip(Vp.Z, Thp@yp))
    Rs = set(R); dev = 0
    for i, z in enumerate(V.Z):
        if z in Rs: rhs = (pot[z]-E)*psi[z]+sum(psi[b] for b in nb(z) if b in V.Vs)
        else: rhs = Tpy[z]+sum(psi[b] for b in nb(z) if b in Rs)
        dev = max(dev, abs(Ty[i]-rhs))
    # neighbours in V of a point of R are in R or Z'
    assert all((b in Rs) or (b in Vp.Zs) for z in R for b in nb(z) if b in V.Vs)
    fr = [cc for cc in CORN if set(V.front[cc]) <= Rs]
    assert Rs == set(x for cc in fr for x in V.front[cc]) and c in fr
    return dev0, dev/abs(Ty).max(), len(fr)
for nc in (1, 2, 3, 4):
    print('cuts', nc, 'rel. deviations (Theta by elimination, Step 2 formula):', *['(%.1e, %.1e, fronts in R: %d)' % algebra(nc) for _ in range(3)])
