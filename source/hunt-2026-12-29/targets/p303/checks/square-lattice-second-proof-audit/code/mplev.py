"""High precision levels (mpmath)."""
import mpmath as mp, itertools, numpy as np

SUBS = [S for k in range(5) for S in itertools.combinations(range(4), k)]

def unitary_mp(C):
    """nearest unitary (Newton) of a double precision matrix, det = 1"""
    M = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4): M[i, j] = mp.mpc(C[i, j].real, C[i, j].imag)
    for _ in range(8):
        M = (M + mp.inverse(M.H))/2
    d = mp.det(M)
    return M*mp.exp(-1j*mp.arg(d)/4)

def pmul(a, b):
    r = [mp.mpc(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def padd(*L):
    n = max(len(a) for a in L); r = [mp.mpc(0)]*n
    for a in L:
        for i, x in enumerate(a): r[i] += x
    return r
def psc(c, a): return [c*x for x in a]

def minor(M, S):
    if not S: return mp.mpf(1)
    A = mp.matrix(len(S), len(S))
    for i, a in enumerate(S):
        for j, b in enumerate(S): A[i, j] = M[a, b]
    return mp.det(A)

def polys(M):
    q = [[[mp.mpc(0)]*3 for _ in range(3)] for _ in range(3)]
    for S in SUBS:
        a = 1+(0 in S)-(1 in S); b = 1+(2 in S)-(3 in S); k = (1 in S)+(3 in S)
        q[a][b][k] += (-1)**len(S)*minor(M, S)
    f = [[mp.mpc(0)] for _ in range(5)]
    for i in range(3):
        for j in range(3):
            f[i+j] = padd(f[i+j], pmul(q[i][1], q[j][1]), psc(-4, pmul(q[i][2], q[j][0])))
    e, d, c, b, a = f[0], psc(mp.mpf(1)/4, f[1]), psc(mp.mpf(1)/6, f[2]), psc(mp.mpf(1)/4, f[3]), f[4]
    g2 = padd(pmul(a, e), psc(-4, pmul(b, d)), psc(3, pmul(c, c)))
    g3 = padd(pmul(pmul(a, c), e), psc(2, pmul(pmul(b, c), d)), psc(-1, pmul(a, pmul(d, d))), psc(-1, pmul(pmul(b, b), e)), psc(-1, pmul(pmul(c, c), c)))
    D = padd(pmul(pmul(g2, g2), g2), psc(-27, pmul(g3, g3)))
    return q, g2, g3, D

def levels_mp(C, dps=60):
    with mp.workdps(dps):
        M = unitary_mp(C) if isinstance(C, np.ndarray) else C
        q, g2, g3, D = polys(M)
        lo = max(abs(x) for x in D[:4]); hi = max([abs(x) for x in D[21:]]+[mp.mpf(0)])
        core = D[4:21]
        r = mp.polyroots(core[::-1], maxsteps=400, extraprec=400)
        return r, lo, hi

if __name__ == '__main__':
    import sys
    from auditlib import *
    for s in range(11, 19):
        rng = np.random.default_rng(s)
        for n in range(40):
            C = haar(rng); K = levels(qcoef(C))
            if len(K[0]) < 8 or len(K[0])+2*len(K[1]) != 16:
                r, lo, hi = levels_mp(C)
                on = [x for x in r if abs(abs(x)-1) < mp.mpf(10)**(-25)]
                ins = [x for x in r if abs(x) < 1-mp.mpf(10)**(-25)]
                ang = sorted(float(mp.arg(x)) % (2*np.pi) for x in on)
                gaps = np.diff(ang+[ang[0]+2*np.pi])
                print('seed', s, 'coin', n, 'double: r', len(K[0]), 'inside', len(K[1]), '| 60 digits: r', len(on), 'inside', len(ins),
                      'min gap of real levels %.2e' % gaps.min(), 'largest | |w|-1 | on circle', mp.nstr(max(abs(abs(x)-1) for x in on), 3), 'D0..3', mp.nstr(lo, 3), mp.nstr(hi, 3))
