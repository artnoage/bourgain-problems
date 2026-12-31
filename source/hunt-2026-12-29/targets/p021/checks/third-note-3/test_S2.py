"""(S2.1): minimal norm of a projection of W onto Z(kappa,k) by LP, compared with k*kappa/(1+k*kappa^2).
   (i)-(iii) of Step 2: e = a0+sum b_J e_J versus F, for kappa=1/4, k=8 (255 nodes), multiprecision.
   (S2.5): sum over nodes of phi(1-rho^2), sup over w (path enumeration)."""
import numpy as np, itertools, math, random
import scipy.optimize as so, scipy.sparse as sp
import mpmath as mp
from test_tree import Tree, params

def Zbasis(kappa, k):
    leaves = list(itertools.product((1, -1), repeat=k))
    nodes = [J for n in range(k) for J in itertools.product((1, -1), repeat=n)]
    nl, nn = len(leaves), len(nodes)
    B = np.zeros((nl+nn, nn+1))
    B[:nl, 0] = 1
    for j, J in enumerate(nodes):
        for i, w in enumerate(leaves):
            if w[:len(J)] == J: B[i, j+1] = kappa*w[len(J)]
        B[nl+j, j+1] = 1
    return B

def min_proj(B):
    # Q = B A, A B = I, minimise max_i sum_j |Q_ij|
    n, d = B.shape
    # variables: A (d x n), abs (n x n), t
    nA = d*n; nQ = n*n
    c = np.zeros(nA+nQ+1); c[-1] = 1
    rows = []; cols = []; vals = []; b = []
    r = 0
    Aeq = sp.lil_matrix((d*d, nA+nQ+1)); beq = np.zeros(d*d)
    for i in range(d):
        for j in range(d):
            for l in range(n):
                if B[l, j] != 0: Aeq[i*d+j, i*n+l] = B[l, j]
            beq[i*d+j] = 1.0 if i == j else 0
    Aub = sp.lil_matrix((2*nQ+n, nA+nQ+1)); bub = np.zeros(2*nQ+n)
    for i in range(n):
        nz = np.nonzero(B[i])[0]
        for l in range(n):
            q = i*n+l
            for a in nz:
                Aub[2*q, a*n+l] = B[i, a]; Aub[2*q+1, a*n+l] = -B[i, a]
            Aub[2*q, nA+q] = -1; Aub[2*q+1, nA+q] = -1
            Aub[2*nQ+i, nA+q] = 1
        Aub[2*nQ+i, nA+nQ] = -1
    res = so.linprog(c, A_ub=Aub.tocsr(), b_ub=bub, A_eq=Aeq.tocsr(), b_eq=beq,
                     bounds=[(None, None)]*nA+[(0, None)]*(nQ+1), method='highs')
    return res.fun

if __name__ == "__main__":
    print("== (S2.1): LP minimal projection norm versus lower bound k kappa/(1+k kappa^2)")
    for k in (1, 2, 3, 4):
        for kappa in (0.1, 0.25, 0.5, 0.7, 0.9):
            if k == 4 and kappa not in (0.25, 0.5, 0.7): continue
            v = min_proj(Zbasis(kappa, k))
            print(f"k={k} kappa={kappa}: min norm {v:.5f}  bound {k*kappa/(1+k*kappa**2):.5f}", flush=True)
    print("== Step 2 (i)-(iii): kappa=1/4,k=8")
    mp.mp.dps = 60
    kap = mp.mpf(1)/4
    T = Tree(kap); k = T.k
    nodes = [J for n in range(k) for J in itertools.product((1, -1), repeat=n)]
    lam = {J: T.lam(J) for J in nodes}
    random.seed(3)
    worst = dict(i=0, ii=0, iii=0)
    def F_of(a0, b, w):
        return a0+kap*mp.fsum(b[w[:i]]*w[i] for i in range(k))
    for trial in range(6):
        if trial == 0:
            b = {J: mp.mpf(1) for J in nodes}
        elif trial == 1:
            b = {J: mp.mpf((-1)**len(J)) for J in nodes}
        elif trial == 2:
            b = {J: mp.mpf(J[-1] if J else 1) for J in nodes}
        else:
            b = {J: mp.mpf(random.choice((1, -1))) for J in nodes}
        a0 = mp.mpf(random.choice((0, 1, -1)))
        leaves = list(itertools.product((1, -1), repeat=k))
        Fl = {w: F_of(a0, b, w) for w in leaves}
        supF = max(abs(v) for v in Fl.values())
        def e(x):
            return a0+mp.fsum(b[J]*lam[J].imag/(x-lam[J]) for J in nodes)
        di = 0; supe = 0
        for w in random.sample(leaves, 40):
            v = e(T.x(w)); di = max(di, abs(v-Fl[w])); supe = max(supe, abs(v))
        # other points: near nodes
        for J in random.sample(nodes, 60):
            sc = T.kappa*T.ell[len(J)]
            for s in (0, 1, -1, 3, -3, 0.3):
                supe = max(supe, abs(e(T.x(J)+s*sc)))
            for s in (0.4999, 0.5001, -0.4999, -0.5001, 0.2, -0.2, 1.5, -1.5):
                supe = max(supe, abs(e(T.x(J)+s*T.ell[len(J)])))
        print(f"trial {trial}: sup|F|={mp.nstr(supF,5)} max|e(x_w)-F(w)|={mp.nstr(di,5)} (<=3) sampled sup|e|={mp.nstr(supe,5)}")
    print("== (S2.5): sup over sampled w of sum_J phi(1-rho(w,lambda_J)^2)")
    for kap in [mp.mpf(1)/4, mp.mpf(1)/16, mp.mpf(1)/64]:
        k, R = params(kap); mp.mp.dps = int(k*math.log10(R))+30
        T = Tree(kap); best = 0; bestE = 0
        for it in range(40 if k < 100 else 10):
            n = random.randrange(0, k)
            J = tuple(random.choice((1, -1)) for _ in range(n))
            h = T.kappa*T.ell[n]*mp.mpf(random.choice([1, 2, 0.5, 10, float(1/kap), 0.1]))
            u = T.x(J)+T.ell[n]*mp.mpf(random.choice([0, 0, 0.01, 1]))
            w = mp.mpc(u, h)
            K = J if n < k else J[:-1]
            s = 0; sE = 0
            ell = lambda nn: T.ell[nn]
            # nodes near path of the point u
            Kx = T.Jstar(u)
            if len(Kx) < n: Kx = J
            for I in T.nodes_near(Kx, 3):
                for wh, mu in ((0, T.lam(I)), (1, T.lam2(I))):
                    t = 4*h*mu.imag/abs(w-mp.conj(mu))**2
                    ph = t*mp.log(mp.e/t)
                    if wh == 0: s += ph
                    sE += ph
            best = max(best, s); bestE = max(bestE, sE)
        print(f"kappa={mp.nstr(kap,4)} k={k}: sup sampled, nodes lambda_J: {mp.nstr(best,5)};  lambda_J and lambda'_J: {mp.nstr(bestE,5)}", flush=True)
