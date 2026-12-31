from test_viol import *
for tt in (14, 17, 19):
    cs, b, M, bg = make_case(tt)
    for eps, dn, ceps in ((0.05, 0.02, 2.4), (0.05, 0.02, 1.2), (0.05, 0.01, 0.6), (0.025, 0.01, 0.6)):
        r = run_case(cs, b, M, bg, eps, dn, ceps=ceps)
        print(tt, 'eps', eps, 'dn', dn, 'coarsening', ceps * eps, 'npts', r[4], 'max|z| %.4f' % r[0], ' min gamma %.3e at n=%.2f y=%.5e e=%.4f p=%.4f l=%.2e' % (r[2], *r[3]))
        sys.stdout.flush()
