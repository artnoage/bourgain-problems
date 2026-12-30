"""T9: ingredients of the second derivation (Section 5 of AUDIT.md). (i) rad(iota_{y0}(S)) = 1/D_S(y0) for spheres of every dimension;
(ii) length of {t : X+t nu' in the eps-neighbourhood of a round sphere of radius rho} <= 4 (rho eps)^{1/2} for eps <= rho."""
import numpy as np
rng = np.random.default_rng(5); e1 = e2 = 0
for d in range(2, 7):
    for p in range(1, d):
        for _ in range(200):
            Q, _ = np.linalg.qr(rng.normal(size=(d, d))); P = Q[:, :p+1]; z = rng.normal(size=d); r = np.exp(rng.normal())
            y0 = rng.normal(size=d)
            v = y0-z; vP = P.T@v; n2 = v@v-vP@vP
            D = np.sqrt((np.linalg.norm(vP)-r)**2+n2)*np.sqrt((np.linalg.norm(vP)+r)**2+n2)/r
            # p+2 random points of S, inverted; circumradius of the image sphere from p+2 affinely independent points
            W = rng.normal(size=(p+2, p+1)); W /= np.linalg.norm(W, axis=1)[:, None]; X = z+r*W@P.T
            Y = (X-y0)/((X-y0)**2).sum(1)[:, None]
            B = Y[1:]-Y[0]; U = np.linalg.qr(B.T)[0]; b = B@U           # coordinates in the affine hull (dimension p+1)
            c = np.linalg.solve(2*b, (b**2).sum(1)); rho = np.linalg.norm(c)
            if np.linalg.cond(b) < 1e5: e1 = max(e1, abs(rho*D-1))
            # (ii)
            eps = rho*rng.random(); c0 = Y[0]+U@c; X0 = c0+rho*rng.normal(size=d)/np.sqrt(d); nu = rng.normal(size=d); nu /= np.linalg.norm(nu)
            t = np.linspace(-6*rho, 6*rho, 20001); L = c0-(X0+t[:, None]*nu)
            lh = L@U; ln = np.sqrt(np.maximum((L**2).sum(1)-(lh**2).sum(1), 0)); dist = np.hypot(np.linalg.norm(lh, axis=1)-rho, ln)
            e2 = max(e2, (dist <= eps).sum()*(t[1]-t[0])/(4*np.sqrt(rho*eps)))
print(f"(i) max |rad(iota(S)) * D_S(y0) - 1| = {e1:.2e};  (ii) max length/(4 (rho eps)^(1/2)) = {e2:.3f} (must be <= 1)")
