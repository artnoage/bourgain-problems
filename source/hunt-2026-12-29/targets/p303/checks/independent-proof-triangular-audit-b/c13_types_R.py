# one or more Haar random coins per type: eigenvalues of R by direct evolution (sanity check of the theorem)
import numpy as np, sys
sys.argv=[sys.argv[0],'0','0','4242']
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0])
from c11_walk_general import run
from collections import defaultdict
got = defaultdict(list)
while any(len(got[k]) < 4 for k in ('I','A','B','C-','C+','D','E')):
    C = haar(); r, b, s, c, d = params(C); rs = sorted(r); t = typ(rs, abs(b))
    if len(got[t]) < 4: got[t].append(np.array([[complex(z) for z in row] for row in C]))
N = 900; lst = [(t, C) for t in got for C in got[t]]
r = run([C for _, C in lst], N)
for i, (t, C) in enumerate(lst):
    e = np.linalg.eigvalsh(r[(i,N)]); e2 = np.linalg.eigvalsh(r[(i,N//2)])
    print("%-3s eigenvalues %s  min gap %.4f   change from %d to %d steps %.1e" % (t, np.round(e,4), min(np.diff(e)), N//2, N, max(abs(e-e2))))
