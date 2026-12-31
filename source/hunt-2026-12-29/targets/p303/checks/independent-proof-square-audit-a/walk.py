"""Walk along a wall of Dirac coins (Part 3): path of Lemma 3.4 from a random p_0 to a point with f=0; first event other than the
Dirac event; coins on both sides."""
import numpy as np, sys
from scipy.linalg import expm, logm
from qw import haar, critical_points, Z, summary
from walls import dirac_plane, complement, dirac_coin, balanced_in, herm, Dk, refine, conormal_pair
from dirac import Plane, HD

PI = np.pi


def path34(P, c, npts=60):
    """path in {H_D != 0}, y fixed, as in the proof of Lemma 3.4; list of coordinate vectors, ends with f=0,w!=0"""
    w = np.array(c[:2], float)
    y1, y2 = c[2:]
    m1, m2 = 1 + y1 ** 2, 1 + y2 ** 2
    sgn = 1.0
    if HD(c) < 0:
        w = -w
        sgn = -1.0
    c1 = lambda w: m2 * w[0] - m1 * w[1]
    c3 = lambda w: w[0] * w[1] * (w[0] - w[1])
    out = []

    def add(w):
        out.append(np.array([sgn * w[0], sgn * w[1], y1, y2]))

    def scale(w, lam):
        for t in np.linspace(0, 1, npts):
            add(w * lam ** t)
        return w * lam

    def rotate(w, target):
        r = np.linalg.norm(w)
        a0 = np.arctan2(w[1], w[0])
        a1 = np.arctan2(target[1], target[0])
        d = (a1 - a0 + PI) % (2 * PI) - PI
        for t in np.linspace(0, 1, npts):
            add(r * np.array([np.cos(a0 + t * d), np.sin(a0 + t * d)]))
        return r * np.array([np.cos(a0 + d), np.sin(a0 + d)])

    rho1 = P.rho()[0]
    case = []

    def minratio(w, target, which):
        a0 = np.arctan2(w[1], w[0])
        a1 = np.arctan2(target[1], target[0])
        d = (a1 - a0 + PI) % (2 * PI) - PI
        a = a0 + d * np.linspace(0, 1, 400)
        v = np.stack([np.cos(a), np.sin(a)])
        return v

    def alpha(w):
        case.append('alpha')
        tgt = np.array([1, -rho1])
        v = minratio(w, tgt, 'a')
        lo = c1(v).min()
        up = abs(c3(v)).max() + 1e-12
        assert lo > 0
        lam = min(1.0, 0.7 * np.sqrt(lo / up) / np.linalg.norm(w))
        w = scale(w, lam)
        return rotate(w, tgt)

    if c1(w) > 0:
        w = alpha(w)
    else:
        case.append('beta')
        if w[0] < 0 < w[1]:
            tgt = np.array([-1, rho1])
            case.append('sector1')
        elif w[0] > w[1] > 0:
            eps = 0.5 * min(1, m2 / m1)
            tgt = np.array([1, eps])
            case.append('sector2')
        elif w[1] < w[0] < 0:
            eps = 0.5 * min(1, m1 / m2)
            tgt = np.array([-eps, -1])
            case.append('sector3')
        else:
            raise RuntimeError('sector')
        v = minratio(w, tgt, 'b')
        lo = c3(v).min()
        assert lo > 0
        up = abs(c1(v)).max()
        lam = max(1.0, 1.4 * np.sqrt(up / lo) / np.linalg.norm(w))
        w = scale(w, lam)
        w = rotate(w, tgt)
        if case[-1] != 'sector1':
            w = alpha(w)
    s = [np.sign(HD(x)) for x in out]
    assert len(set(s)) == 1, 'H_D changes sign on the path'
    assert abs(P.f(*out[-1][:2])) < 1e-9 * (1 + np.linalg.norm(out[-1][:2]) ** 2)
    return out, case


def state(P, c, N=24, iters=40):
    K = P.K(*c)
    C = dirac_coin(P.E, K, P.F)
    return C, critical_points(C, N=N, iters=iters, tol=1e-10)


if __name__ == '__main__':
    seed = int(sys.argv[1])
    rng = np.random.default_rng(seed)
    # pure test of Lemma 3.4 first
    cnt = {}
    for t in range(3000):
        P = Plane(dirac_plane(rng))
        c = rng.standard_normal(4) * rng.choice([0.3, 1, 3, 10], 4)
        if abs(HD(c)) < 1e-6:
            continue
        pts, case = path34(P, c, npts=80)
        cnt['/'.join(case)] = cnt.get('/'.join(case), 0) + 1
    print('Lemma 3.4: paths ok', cnt)
