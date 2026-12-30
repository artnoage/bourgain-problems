"""Follow-up of check_torus.py. (1) scan in mu for tau=0.1 (inside a small-potential regime) and tau=0.9: does the plain Lindstedt iteration converge?
(2) <psi_j, psi_1^3> against the first-order formula of 1.3 item 3 in terms of v."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
src = open('check_torus.py').read().split("for N, I, mu, n in [")[0]
exec(src)
print("(1) convergence scan, N=3, I=(1,1e-3,1e-6), n=14, 200 iterations")
for tau in (0.1, 0.9):
    for mu in (5e-2, 5e-3, 1e-3, 1e-4, 1e-5):
        lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(3, [1.0, 1e-3, 1e-6], mu, 14, tau=tau)
        ok = np.isfinite(err) and err < 1e-12
        div = min(abs(lam[j]**2-(np.dot(l, lam))**2) for j in range(3) for l in np.ndindex(9,9,9)
                  for l in [np.array(l)-4] if np.abs(l).sum() <= 6 and not (np.abs(l).sum() == 1 and abs(l[j]) == 1))
        s = f"tau={tau} mu={mu:.0e} residual={err:.1e} converged={ok} smallest divisor(|l|<=6)={div:.1e}"
        if ok:
            r = []
            for j in range(3):
                Ij, dev = act[j]
                m = L[j] != 0
                r.append((np.abs(qh[j])[m].sum()-abs(qh[j][mj[j]]))/np.sqrt(Ij))
            s += " action/(lam a^2/2)=" + np.array2string(np.array([act[j][0] for j in range(3)])/np.array([1.0,1e-3,1e-6]), precision=6)
            s += " rel.var=" + "%.0e" % max(act[j][1]/act[j][0] for j in range(3)) + " sums=" + "[" + " ".join("%.2e" % x for x in r) + "]"
        print(s)
print("(2) <psi_j,psi_1^3> for V = -2 sum v_i cos 2ix, V_1 = 0")
def psis(v, A=80):
    a = np.arange(1, A+1); S = a[:,None]+a[None,:]; D = abs(a[:,None]-a[None,:])
    H = np.diag(a.astype(float)**2)
    for m, vm in enumerate(v, 1):
        H += vm*((S==2*m).astype(float)-(D==2*m).astype(float))
    _, U = np.linalg.eigh(H); U *= np.sign(np.diag(U))[None,:]
    x = (np.arange(4*A)+.5)*np.pi/(4*A)
    return (np.sqrt(2/np.pi)*np.sin(np.outer(x,a)))@U, np.pi/(4*A)
r = np.random.default_rng(3)
for eps in (1e-2, 1e-3, 1e-4):
    v = eps*r.uniform(-1,1,20)*np.arange(1,21)**-1.5
    psi, w = psis(v)
    V = lambda i: v[i-1] if 1 <= i <= 20 else 0.0
    out = []
    for j in (5, 7, 11, 15, 21):
        num = w*np.sum(psi[:,j-1]*psi[:,0]**3)
        f = (V((j+3)//2)-3*V((j+1)//2)+3*V((j-1)//2)-V((j-3)//2))/(np.pi*j**2)
        out.append(f"j={j}: {num/f:.4f}")
    print(f"size of v {eps:.0e}: ratio numeric/formula ", ", ".join(out))
