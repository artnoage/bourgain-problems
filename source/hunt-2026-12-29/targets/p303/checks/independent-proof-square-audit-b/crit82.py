"""All critical points (all energies) of the coin of 8.2, double precision Newton from a grid.  Test only, not a proof."""
import numpy as np
import my82_exact as X
from critscan import all_crit
C=np.array([[complex(float(X.C[r][c].r),float(X.C[r][c].i)) for c in range(4)] for r in range(4)])
print("unitary:",np.linalg.norm(C@C.conj().T-np.eye(4)))
for n in (120,200):
    s=all_crit(C,n); s.sort(key=lambda t:np.mod(t[1]+.3,np.pi))
    print("grid",n,": number of critical points on the torus (all bands):",len(s))
    en=[]
    for k,E,H in s:
        e=float(np.mod(E+.3,np.pi)-.3); d=float(np.linalg.det(H)); en.append(e)
        if n==200: print("  k=",np.round(k,6)," E mod pi = %.8f"%e," det H = %.6g"%d," type","degenerate" if abs(d)<1e-6 else ("saddle" if d<0 else "extremum"))
    ue=[]
    for e in en:
        if not any(abs(e-f)<1e-5 for f in ue): ue.append(e)
    dist=lambda a,b: abs((a-b+np.pi/2)%np.pi-np.pi/2)
    oth=[e for e in ue if dist(e,0)>1e-5]
    print("  different energies mod pi:",len(ue)," smallest distance of the others to 0:",min(dist(e,0) for e in oth)," smallest distance among the others:",min(dist(a,b) for i,a in enumerate(oth) for b in oth[:i]))
