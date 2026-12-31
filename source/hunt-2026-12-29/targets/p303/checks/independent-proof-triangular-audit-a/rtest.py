import subprocess, numpy as np, time, sys
from coins import *
from rmat import R_series

def crit_thetas(C, n=6000):
    ths = np.sort([c['theta'] % (TP/3) for c in critical_zeros(C, n)])
    keep = []
    for t in ths:
        if not keep or t-keep[-1] > 1e-10: keep.append(t)
    if len(keep) > 1 and keep[0]+TP/3-keep[-1] < 1e-10: keep.pop()
    return keep if keep else [0.0]

def Rcpp(Cs, args=("10", "8", "36"), nproc=1):
    lines = []
    for C in Cs:
        t = crit_thetas(C)
        lines.append(" ".join("%.17g %.17g" % (x.real, x.imag) for x in C.ravel())+" %d " % len(t)+" ".join("%.17g" % x for x in t))
    procs = []
    for k in range(nproc):
        p = subprocess.Popen(["./rmat", *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        p.stdin.write("\n".join(lines[k::nproc])+"\n"); p.stdin.close(); procs.append(p)
    out = [None]*len(Cs)
    for k, p in enumerate(procs):
        res = [np.array(l.split(), float) for l in p.stdout.read().strip().split("\n") if l.strip()]
        for i, v in enumerate(res): out[k+i*nproc] = (v[0::2]+1j*v[1::2]).reshape(3, 3)
        p.wait()
    return out

if __name__ == "__main__":
    rng = np.random.default_rng(2)
    C = haar(rng); t0 = time.time()
    r1 = Rcpp([C])[0]; print("time %.1f s, number of critical theta per period %d" % (time.time()-t0, len(crit_thetas(C))))
    r2 = Rcpp([C], ("14", "12", "40", "30"))[0]
    print("change with finer rules: %.1e ; hermitian defect %.1e" % (np.max(abs(r1-r2)), np.max(abs(r2-r2.conj().T))))
    for n in (60, 120, 240):
        s = R_series(C, n); print(n, "steps: eigenvalues of R - partial sum:", np.linalg.eigvalsh(r2-s))
    print("eigenvalues of R:", np.linalg.eigvalsh(r2))
