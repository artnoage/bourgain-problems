"""Test of the word, of the types, and of the Gram matrix (9.29) through the period relations
   z_1 + s(y_1)/2 = z_2 + s(y_2)/2 = t/2     and     V = t^2/2 - q(y_1) - q(y_2)
for coins with r = 16 (all critical points real)."""
import sys
import numpy as np
from walk import *
from periods import *


def arcs(re):
    th = np.sort(np.array([np.angle(c['w']) for c in re]))
    kinds = [c['kind'] for c in sorted(re, key=lambda c: np.angle(c['w']))]
    return th, kinds


def arc_data(F, th, i):
    """integrals of Vv and R over the arc (th[i], th[i+1]) and the index at its middle"""
    r = len(th)
    a = th[i]; b = th[(i + 1) % r]
    if i == r - 1:
        b += 2 * np.pi
    L = b - a
    # nodes measured from the nearer end for accuracy
    tt = np.where(XN < 0, a + L * OP / 2, b - L * OM / 2)
    R, V, ind = real_imag(F, np.exp(1j * tt))
    assert np.all(np.isfinite(R)) and np.all(np.isfinite(V))
    assert np.ptp(ind) < 2e-2, ind
    return np.sum(V * DX) * L / 2, np.sum(R * DX) * L / 2, ind[len(ind) // 2], L


def types_from_word(kinds):
    """phases i = arc after letter i.  Returns list of types by (9.15)"""
    r = len(kinds)
    # start: find an N or G phase through the index and the letters: solve by trying all starts
    nxt = {('N', 's'): 'O-', ('O-', 's'): 'D-', ('O-', 'e'): 'G', ('D-', 'e'): 'O-', ('G', 'e'): 'O+',
           ('O+', 's'): 'N', ('O+', 'e'): 'D+', ('D+', 's'): 'O+'}
    sols = []
    for start in ('N', 'O-', 'D-', 'G', 'O+', 'D+'):
        t = start; seq = []
        for i in range(r):
            t = nxt.get((t, kinds[i]))
            if t is None:
                break
            seq.append(t)
        if t == start:
            sols.append(seq)
    return sols


def imI(F, th, kinds, types):
    """im I and re I (up to one common sign each) at the N- and G-phases, from (9.31) and the mean value 0"""
    r = len(th)
    q = {'N': 0, 'O-': .5, 'O+': .5, 'D-': 1, 'D+': 1, 'G': 1}
    p = {'N': 1, 'O-': .5, 'O+': .5, 'D-': 1, 'D+': 1, 'G': 0}
    # cumulative functions with double integration for the mean: do it by quadrature of the running integral
    out = []
    for which, zero in (('im', 'N'), ('re', 'G')):
        # sign flips at each phase of type `zero`
        sgn = np.zeros(r); s = 1
        for i in range(r):
            if types[i] == zero:
                s = -s
            sgn[i] = s
        if s != 1:
            raise RuntimeError('odd number of zero phases')
        coef = q if which == 'im' else p
        vals = [0.0]; mean = 0.0; tot = 0.0
        for i in range(r):
            a = th[i]; b = th[(i + 1) % r] + (2 * np.pi if i == r - 1 else 0)
            L = b - a
            tt = np.where(XN < 0, a + L * OP / 2, b - L * OM / 2)
            R, V, ind = real_imag(F, np.exp(1j * tt))
            g = (V if which == 'im' else R) * coef[types[i]] * sgn[i] / (2 * np.pi)
            inc = np.sum(g * DX) * L / 2
            # integral over arc of (value(a) + int_a^theta g) dtheta = value(a) L + int g (b - theta) dtheta
            bmt = np.where(XN < 0, L - L * OP / 2, L * OM / 2)
            mean += vals[-1] * L + np.sum(g * bmt * DX) * L / 2
            vals.append(vals[-1] + inc)
        assert abs(vals[-1]) < 1e-6 * (1 + max(map(abs, vals))), ('not periodic', vals[-1])
        mean /= 2 * np.pi
        v = np.array(vals[1:]) - mean   # value at the end of arc i
        out.append({i: v[i] for i in range(r) if types[i] == zero})
    return out


def volume(F, th, nr=40):
    """V = 4 int_{|w|<1} A d^2w"""
    r = len(th)
    tot = 0
    xr, dxr, omr, opr = ts_nodes(26, 0.12)
    rad = np.where(xr < 0, opr / 2, 1 - omr / 2)
    keep = (rad > 1e-12) & (rad < 1 - 1e-13)
    for i in range(r):
        a = th[i]; b = th[(i + 1) % r] + (2 * np.pi if i == r - 1 else 0)
        L = b - a
        tt = np.where(XN < 0, a + L * OP / 2, b - L * OM / 2)
        W = rad[keep][:, None] * np.exp(1j * tt)[None, :]
        A = area(F, W.ravel()).reshape(W.shape)
        tot += np.einsum('i,j,ij->', (rad * dxr / 2)[keep], DX * L / 2, A)
    return 4 * tot


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    want = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    rng = np.random.default_rng(seed)
    done = 0; tried = 0
    while done < want:
        C = normdet(haar(rng)); tried += 1
        w, re, cr = word(C)
        r = len(w)
        if r != 16:
            continue
        F = Fcoef(C)
        th, kinds = arcs(re)
        sols = types_from_word(kinds)
        assert len(sols) == 1, sols
        types = sols[0]
        data = [arc_data(F, th, i) for i in range(r)]
        for i in range(r):
            assert abs(data[i][2] - (2 if types[i][0] == 'O' else 1)) < 1e-3, (types[i], data[i])
        Ns = [i for i in range(r) if types[i] == 'N']; Gs = [i for i in range(r) if types[i] == 'G']
        assert len(Ns) == 2 and len(Gs) == 2
        im, re_ = imI(F, th, kinds, types)
        V = volume(F, th)
        res = []
        for n in Ns:
            ya, yb, yc = data[(n - 1) % r][0], data[n][0], data[(n + 1) % r][0]
            assert types[(n - 1) % r] == 'O+' and types[(n + 1) % r] == 'O-'
            z = 4 * np.pi * abs(im[n])
            res.append((ya, yb, yc, z))
        assert im[Ns[0]] * im[Ns[1]] < 0 and re_[Gs[0]] * re_[Gs[1]] < 0
        half_t = [z + (ya + 2 * yb + yc) / 2 for ya, yb, yc, z in res]
        qf = lambda a, b, c: (a + 2 * b + c) ** 2 / 4 + (a * a + c * c) / 2
        t = 2 * half_t[0]
        Vq = t * t / 2 - sum(qf(*x[:3]) for x in res)
        # the G side (classes in T_+): the arcs next to G_j are of type O; circles r; analogous relation
        rg = []
        for g in Gs:
            xa, xb, xc = data[(g - 1) % r][1], data[g][1], data[(g + 1) % r][1]
            rg.append((xa, xb, xc, 4 * np.pi * abs(re_[g])))
        half_g = [z + (a + 2 * b + c) / 2 for a, b, c, z in rg]
        tg = 2 * half_g[0]
        Vg = tg * tg / 2 - sum(qf(*x[:3]) for x in rg)
        print('coin %d word %s' % (tried, w))
        print('   N side: t/2 = %.10f %.10f   V(quadratic form) = %.8f   V(area integral) = %.8f' % (half_t[0], half_t[1], Vq, V))
        print('   G side: t/2 = %.10f %.10f   V(quadratic form) = %.8f' % (half_g[0], half_g[1], Vg))
        done += 1
