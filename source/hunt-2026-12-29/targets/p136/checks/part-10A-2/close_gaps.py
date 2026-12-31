"""Two or three gaps in 40 digits, not periodic: extremely narrow bands and extremely short gaps. Signs of rho_k, quotient in (53.4),
and the exact identity of Step 2 of the proof of Lemma 53.2.   Quadrature: tanh-sinh with subdivision towards both ends of the gap."""
from mpmath import mp, mpf, quad, sqrt, matrix, lu_solve, polyroots, fabs, nstr
mp.dps = 40
def rint(f, edges, k):
    """int over gap k of f/|R|^(1/2); lambda = end +- s, factors of R relative to the end, so that nothing cancels"""
    a, b = edges[2*k-1], edges[2*k]; L = b-a; tot = mpf(0)
    for end, sg in ((a, 1), (b, -1)):
        pts = [mpf(0)]+[L/2*mpf(10)**(-j) for j in range(24, -1, -2)]
        def g(s, end=end, sg=sg):
            r = mpf(1)
            for e in edges:
                r *= fabs((end-e)+sg*s) if e != end else s
            return f(end+sg*s, end, sg*s)/sqrt(r)
        tot += quad(g, pts)
    return tot
def analyse(edges, name):
    edges = [mpf(e) for e in edges]; N = (len(edges)-1)//2
    mom = [[rint(lambda x, e, s, j=j: x**j, edges, k) for j in range(N+2)] for k in range(1, N+1)]
    A = matrix(N, N); b1 = matrix(N, 1); b2 = matrix(N, 1)
    for k in range(N):
        for j in range(N): A[k, j] = mom[k][j]
        b1[k] = -mom[k][N]; b2[k] = -mom[k][N+1]
    p = lu_solve(A, b1); q = lu_solve(A, b2)
    P = lambda x: x**N+sum(p[j]*x**j for j in range(N)); Q = lambda x: x**(N+1)+sum(q[j]*x**j for j in range(N))
    mu = sorted(polyroots([mpf(1)]+[p[j] for j in range(N-1, -1, -1)], maxsteps=500, extraprec=200), key=lambda z: z.real); mu = [z.real for z in mu]
    inside = all(edges[2*k+1] < mu[k] < edges[2*k+2] for k in range(N))
    dP = lambda k: mp.fprod(mu[k]-mu[j] for j in range(N) if j != k)
    rho = [Q(mu[k])/dP(k) for k in range(N)]
    out = []
    for k in range(N):
        w = lambda x: fabs(mp.fprod(x-mu[j] for j in range(N) if j != k))
        s0 = rint(lambda x, e, s: w(x), edges, k+1); s2 = rint(lambda x, e, s: w(x)*(x-mu[k])**2, edges, k+1)
        s3 = rint(lambda x, e, s: w(x)*(x-mu[k])**2*(1+sum(fabs(rho[j])/((x-mu[j])*(mu[k]-mu[j])) for j in range(N) if j != k)), edges, k+1)
        out.append("rho_%d=%s quotient of (53.4)=%s identity defect=%s" % (k+1, nstr(rho[k], 10), nstr(-rho[k]*s0/s2, 12), nstr(-rho[k]*s0-s3, 2)))
    print(name, " mu inside:", inside, "\n    "+"\n    ".join(out), flush=True)
if __name__ == "__main__":
    for e in ('1e-2', '1e-5', '1e-10'):
        analyse(['0', '1', '2', 2+mpf(e), '3'], "band between the gaps of length "+e)
    analyse(['0', '1', '2', 2+mpf('1e-6'), 2+mpf('1e-6')+mpf('1e-9')], "gap of length 1e-9 at the distance 1e-6 from a long gap")
    analyse(['0', '1e-6', '5', '5.000001', '5.000002', '5.000003', '9'], "three gaps, all bands of length 1e-6, middle gap 1e-6")
    analyse(['0', '1', '1.0000000001', '7', '7.0000001', '7.0000002', '7.5'], "short gaps 1e-10 and 1e-7, short band 1e-7")
