# P(E in sigma(H_n)) for Bernoulli laws at special energies, e.g. E=0 and V in {0,1} (then the transfer matrices generate SL_2(Z)).
# phi(z+1) = (E-V_z) phi(z) - phi(z-1), phi(0)=0, phi(1)=1; E is an eigenvalue iff phi(n+1)=0.  Computed modulo a prime 2^31-1.
import numpy as np, math
p = np.int64(2**31-1)
rng = np.random.default_rng(3)

def prob(E, letters, ns, samples):
    nmax = max(ns); cnt = {n: 0 for n in ns}
    done = 0
    batch = 1_000_000
    while done < samples:
        a = np.zeros(batch, dtype=np.int64); b = np.ones(batch, dtype=np.int64)
        for z in range(1, nmax+1):
            v = np.where(rng.random(batch) < .5, letters[0], letters[1]).astype(np.int64)
            a, b = b, ((E-v)*b-a) % p
            if z in cnt: cnt[z] += int((b == 0).sum())
        done += batch
    return {n: cnt[n]/done for n in ns}

ns = [10, 11, 20, 21, 40, 41, 80, 81, 120, 121, 160, 161, 200, 201, 240, 241]
for E, L in [(0, (0, 1)), (0, (1, -1)), (1, (0, 1)), (0, (0, 3)), (0, (2, -2)), (0, (0, 2))]:
    r = prob(E, L, ns, 4_000_000)
    print('E', E, 'letters', L, ' '.join('%d:%.2e' % (n, r[n]) for n in ns))
    for (n1, n2) in [(41, 81), (81, 121), (121, 161), (161, 201), (201, 241)]:
        if r[n1] > 0 and r[n2] > 0:
            print('    rate between', n1, n2, ': %.4f per site' % (math.log(r[n1]/r[n2])/(n2-n1)), end='')
    print()
