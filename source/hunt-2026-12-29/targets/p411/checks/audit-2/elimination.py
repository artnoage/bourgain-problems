"""Toy version of (8.2): fraction of s in [-1,1] for which the far site x (|x| ~ W) is bad for
(H_{omega0+s/W}, E(omega0+s/W)), E(.) a branch of eigenvalues of the box Q_{N'}(0).
Compared with: the same fraction for the frozen operator (omega0 fixed, phases on the line theta+s e, energy E(omega0))."""
import numpy as np
from multiprocessing import Pool
from model import pot, H_box, GOLD
from ldt import Jr

LAM = (2.0, 2.0)
U0 = 0.02
TH = (0.0, 0.0)          # completely resonant phases for both particles
U = lambda X, Y: U0 * (X == Y)
NP = 3


def job(a):
    om0, s, W, x, M, br = a
    gam = 0.4 * np.log(min(LAM))
    om = om0 + s / W
    ev = np.linalg.eigvalsh(H_box(NP, om, TH, LAM, U))
    E = ev[br]
    J = Jr(M, gam, pot(M, x, om, TH, LAM, U), E)
    # frozen
    ev0 = np.linalg.eigvalsh(H_box(NP, om0, TH, LAM, U))
    thf = (TH[0] + s * x[0] / W, TH[1] + s * x[1] / W)
    Jf = Jr(M, gam, pot(M, x, om0, thf, LAM, U), ev0[br])
    thr = np.exp(-2 * gam * M)
    return J > thr, Jf > thr, abs(E) >= 0.3


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    pool = Pool(8)
    W = 10 ** 4
    print("W =", W, " lambda =", LAM, " u =", U0, " theta =", TH, " N' =", NP)
    for om0 in (GOLD, np.sqrt(2) - 1, 0.2 + 1e-3 * np.pi):
        for x in ((7000, -3000), (5000, 5000), (0, 10000), (9000, -9000)):
            for M in (5, 10, 16):
                args = []
                for br in range(0, (2 * NP + 1) ** 2):
                    for s in rng.uniform(-1, 1, 16):
                        args.append((om0, s, W, x, M, br))
                r = np.array(pool.map(job, args, chunksize=8))
                far = r[:, 2]
                print("om0=%.6f x=%s M=%2d  bad: true curve %.4f  frozen %.4f   | with |E|>=0.3: %.4f  %.4f  (n=%d)" % (
                    om0, x, M, r[:, 0].mean(), r[:, 1].mean(), r[far, 0].mean(), r[far, 1].mean(), far.sum()), flush=True)
