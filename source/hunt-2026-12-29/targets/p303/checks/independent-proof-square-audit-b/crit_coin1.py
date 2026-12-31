"""All critical points (all energies) of coin I (foldcoin.py), double precision Newton from a grid.  Test only, not a proof."""
import numpy as np
from critscan import all_crit, fold_np
K,C=fold_np()
print("unitary:",np.linalg.norm(C@C.conj().T-np.eye(4)))
for n in (120,240):
    s=all_crit(C,n); s.sort(key=lambda t:np.mod(t[1]+.3,np.pi))
    print("grid",n,": number of critical points on the torus (all bands):",len(s))
    en=[]
    for k,E,H in s:
        e=float(np.mod(E+.3,np.pi)-.3); d=float(np.linalg.det(H)); en.append(e)
        if n==240: print("  k=",np.round(k,6)," E mod pi = %.8f"%e," det H = %.6g"%d," type","degenerate" if abs(d)<1e-6 else ("saddle" if d<0 else "extremum"))
    ue=[]
    for e in en:
        if not any(abs(e-f)<1e-5 for f in ue): ue.append(e)
    dist=lambda a,b: abs((a-b+np.pi/2)%np.pi-np.pi/2)
    oth=[e for e in ue if dist(e,0)>1e-5]
    print("  different energies mod pi:",len(ue)," smallest distance of the others to 0:",min(dist(e,0) for e in oth)," smallest distance among the others:",min(dist(a,b) for i,a in enumerate(oth) for b in oth[:i]))
    # simple eigenvalue at each critical point, full support
    from check_lemma42 import bands
    gmin=9; 
    for k,E,H in s:
        w,V=bands(k[0],k[1],C); a=np.sort(np.mod(np.angle(w),2*np.pi)); gmin=min(gmin,np.min(np.diff(np.r_[a,a[0]+2*np.pi])))
    print("  smallest gap between the four eigenphases at the critical points:",gmin)
    def index(H):
        d=np.linalg.det(H); return 0 if abs(d)<1e-6 else (1 if d>0 else -1)
    print("  sum of indices (Euler characteristic of the torus: 0 for bands without crossings):",sum(index(H) for _,_,H in s))
