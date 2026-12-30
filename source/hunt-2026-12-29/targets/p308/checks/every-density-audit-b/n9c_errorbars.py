"""Statistical error of the ratios in n9b: for some (L, g, P/sigma, kind, seed) the same exterior is evaluated on 8 independent pairs (training set, test set).
Command line: L P1 P2 P3, as for n9b.  The source of n9 is executed with the two changes of n9b."""
import sys
L_ = int(sys.argv[1]); PS = tuple(int(x) for x in sys.argv[2:])
src = open('n9_end_to_end.py').read()
def sub(a, b):
    global src
    assert src.count(a) >= 1, a
    src = src.replace(a, b)
sub("L, k, nu, a, u = 12, 3, 0.8, -0.2, -0.4", "L, k, nu, a, u = %d, 3, 0.8, -0.2, -0.4" % L_)
sub("X = xi_c / f.sig; gs", "xi_c = xi_c.real + 1j * np.maximum(xi_c.imag, 1e-9 * f.sig); X = xi_c / f.sig; gs")
sub("if __name__ == '__main__':", "if False:")
exec(compile(src, 'n9_modified', 'exec'))

def job2(arg):
    g, ps, kind, seed = arg
    rng = np.random.default_rng(1000 * seed + 17); P = ps * F_.sig
    if kind != 'search': Th = rand_theta(rng, kind)
    else:
        best = (-1, None)
        for it in range(40):
            Th = rand_theta(rng, 'wide') if best[1] is None or it % 3 == 0 else best[1] * 10 ** rng.uniform(-.4, .4) + 0.3 * rng.uniform() * rand_theta(rng, 'wide')
            v = ratio(Th, g, P, 60, 25, np.random.default_rng(3))[0]
            if v > best[0]: best = (v, Th)
        Th = best[1]
    r = np.array([ratio(Th, g, P, 200, 40, np.random.default_rng(7000 + i)) for i in range(8)])
    return arg, r.mean(0), r.std(0, ddof=1), r[:, 0].min(), r[:, 0].max()

if __name__ == '__main__':
    jobs = [(g, ps, kd, sd) for g in (0.25, 2. ** -4, 2. ** -6, 2. ** -8) for ps in PS for kd, sd in (('mod', 0), ('wide', 0), ('corner', 0), ('corner', 1), ('search', 0))]
    print('L = %d' % L_)
    with Pool(8) as pool:
        for (g, ps, kd, sd), m, s, lo, hi in pool.imap(job2, jobs):
            print('g=2^-%d P/sigma=%3d %-6s seed %d: ratio %.4f +- %.4f (min %.4f, max %.4f)   mean|mu| %.4f +- %.4f' % (round(-np.log2(g)), ps, kd, sd, m[0], s[0], lo, hi, m[1], s[1]), flush=True)
