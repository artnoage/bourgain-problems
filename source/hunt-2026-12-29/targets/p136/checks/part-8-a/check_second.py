# Second derivation of (ii),(iii): only the C^0 distance eta = sup |h-|P|^2/2| enters.
# Claim: if h is strictly convex, P* maximises P.v on {h<=1/2}, v^=v/|v|, then |P*-v^|^2 <= 6 eta (0<=eta<=1/2).
# Test with h = |P|^2/2 + eta * sum of bounded waves; also the exact limits of the changes for p=2,3,4.
import numpy as np, scipy.optimize as so
rng = np.random.default_rng(1); worst = 0
for trial in range(300):
    n = rng.integers(3, 10); eta = 10**rng.uniform(-4, -2)
    W = rng.normal(size=(4, n)); W *= (rng.uniform(.3, 4, 4)/np.linalg.norm(W, axis=1))[:, None]; ph = rng.uniform(0, 6.3, 4); c = rng.dirichlet(np.ones(4))*rng.choice([-1, 1], 4)
    f = lambda P: P@P/2+eta*(c*np.sin(W@P+ph)).sum(); g = lambda P: P+eta*((c*np.cos(W@P+ph))@W)
    v = rng.normal(size=n)
    r = so.root(lambda z: np.concatenate([g(z[:-1])-z[-1]*v, [f(z[:-1])-.5]]), np.concatenate([v/np.linalg.norm(v), [1/np.linalg.norm(v)]]), tol=1e-13)
    if not r.success: continue
    P = r.x[:-1]; worst = max(worst, np.linalg.norm(P-v/np.linalg.norm(v))/np.sqrt(6*eta))
print("300 random convex h: max |P*-v^|/sqrt(6 eta) = %.3f (<1)" % worst)
vN2 = 4/3+.5
print("limit of |Delta I_n|/kappa, n in N_p and S(Y_1): sqrt(6/11) = %.6f ; S(D_j): 2^-j * %.6f" % (vN2**-.5, 2*((4/3)**-.5-vN2**-.5)))
for p in (2, 3, 4):
    nu, B = p-2, 4**(p+1); L = 2*B+1; mo = lambda i: 2**nu*(2*i+1)
    NY = lambda j: sum(mo(j*L+B+a)**2 for a in range(B)); ND = lambda j: sum(mo(j*L+a)**2 for a in range(B))
    br = 6/44*(NY(0)+NY(1))-9/44*sum(4.0**-j*ND(j) for j in range(40)); Q = 4**nu*L*L*B
    print("p=%d: bracket = %.4f Q, Q = %d, Delta J_2 = -160 pi^2 bracket kappa^2 = %.4e kappa^2" % (p, br/Q, Q, -160*np.pi**2*br))
