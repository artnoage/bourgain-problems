"""k=4, c_2=0 (7.9(b)), c'=c''=0, K_1(f_*,f_*)!=0: the ratio dist/(|t|^3|lam|) at t^2L=lam for small lam.
It must tend to a constant != 0, of the size of k_** = K_1(f_*,f_*)/|f_*|^2.   usage: test_k4.py seed"""
import sys, textwrap
src = open('test_lemma72.py').read()
head, tail = src.split('if __name__ == "__main__":')
a = tail.index('    def run(k, c2'); b = tail.index('    Ls_theta =')
exec(head)
_iso = isotropic; last = {}
def isotropic(H):            # record the isotropic vector that run() really uses
    last['xi'] = _iso(H); return last['xi']
exec(textwrap.dedent(tail[a:b]))
lams = ['.04', '.02', '.01', '.005', '.0025', '.00125', '.000625']
for rep in range(4):
    D, rho, phi = run(4, mp.mpf(0), mp.mpc(0), mp.mpc(0), False)
    xi = last['xi']; xi = xi/mp.sqrt((xi.H*xi)[0]).real
    bb = xi.H*D.P2xf[2]; f = mp.matrix([bb[1], -bb[0]]); k = (f.H*D.K[1]*f)[0].real/(f.H*f)[0].real
    r = []
    for l in lams:
        L = solveL(2, mp.mpf(l), 10**9); r.append(dist(Rmat(D, L, rho), Gmat(D, L))[0]/abs(mp.e**L)**3/mp.mpf(l))
    print("k_** = %s   dist/(|t|^3|lam|) = %s   extrapolated lam->0: %s = %s |k_**|" % (fmt(k), [fmt(x) for x in r], fmt(2*r[-1] - r[-2]), fmt((2*r[-1] - r[-2])/abs(k))))
