"""Part C again: the same letters (same random seed) at four scales vs; the constants must not depend on vs."""
src = open('test_extra.py').read()
pre = src.split("# ---------------------------------------------------------------- A")[0]
cc = src.split("# ---------------------------------------------------------------- C")[1].split("for d in (1, 2, 3, 4, 5):")[0]
exec(pre); exec(cc)
for d in (1, 2, 3, 4, 5):
    print("d =", d)
    for seed in (1, 2):
        for e in (6, 8, 10, 12):
            random.seed(1000*d+seed); r = config(d, R(10)**-e)
            print("   seed %d vs=1e-%-2d  min A_{i,i+1}/(..) = %-10s max |A_ij|/(..), j>i = %-10s column 0 = %-10s |p_k-p_c|/vs = %s" % (seed, e, *[mp.nstr(x, 4) for x in r]))
