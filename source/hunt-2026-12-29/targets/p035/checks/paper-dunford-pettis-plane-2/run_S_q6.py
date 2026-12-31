import collections, test_theoremS as T
st = collections.defaultdict(float)
for sd in range(500, 516): T.run(sd, nw=20, n=5, q=4, stats=st)
for k in sorted(st): print(f'{k:22s} {st[k]:.4g}')
