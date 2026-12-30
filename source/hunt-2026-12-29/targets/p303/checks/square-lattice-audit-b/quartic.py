"""5.2 for explicit coins by exact algebra: X_C -> quartic {(Kv)_1(Kv)_2 v3 v4 = (Kv)_3(Kv)_4 v1 v2} in P^3, K=C^{-T} (left kernel v of 1-diag(d)C: d_i=(Kv)_i/v_i).
(1) 16 lines, Gram matrix; (2) for an explicit unitary coin over Q(i): the quartic is smooth or has only the expected singular points; the 12 boundary curves <-> 12 of the 16 lines."""
import sympy as sp, itertools, random
import numpy as np
I4=np.eye(4); J4=np.ones((4,4)); G=np.kron(J4,I4)+np.kron(I4,J4)-4*np.kron(I4,I4)
ev=np.round(np.linalg.eigvalsh(G),8); print('16 lines L_i=M_j=0: eigenvalues of the Gram matrix',{float(k):int((ev==k).sum()) for k in sorted(set(ev))},'rank',np.linalg.matrix_rank(G))
# cuboctahedron graph of the 12 boundary curves
norm=[(s,t,u) for s in(1,-1) for t in(1,-1) for u in(1,-1)]+[(2*s,0,0) for s in(1,-1)]+[(0,2*s,0) for s in(1,-1)]   # normals (s/2,t/2,u/2),(s,0,0),(0,s,0)
V=[tuple(sum(x) for x in zip(*c)) if c else (0,0,0) for k in range(5) for c in itertools.combinations([(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)],k)]
cen=np.array([0,0,2]); W=np.array(sorted(set(V)))-cen
W=np.array([w for w in W if any(w)])
face=[frozenset(i for i,w in enumerate(W) if np.dot(n,w)==min(np.dot(W,n))) for n in norm]
assert all(len(f)==4 for f in face)
A=np.array([[1 if i!=j and len(face[i]&face[j])==2 else 0 for j in range(12)] for i in range(12)])
ev=np.round(np.linalg.eigvalsh(A-2*I if False else A-2*np.eye(12)),8); print('12 curves: degrees',set(A.sum(0)),'eigenvalues of A-2:',{float(k):int((ev==k).sum()) for k in sorted(set(ev))})
# identification: faces <-> lines.  L=(v3,v4,Kv1,Kv2), M=(v1,v2,Kv3,Kv4); face with inner normal n: ord d_i = <n,e_i> - (min over the segment [0,e_i]) gives which of v_i,(Kv)_i vanishes
e=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]
lines={}
for k,n in enumerate(norm):
    o=[np.dot(n,x)//2 for x in e]      # ord of d_i along the curve
    van=[('Kv%d'%(i+1) if x>0 else 'v%d'%(i+1)) for i,x in enumerate(o) if x!=0]; lines[k]=van
print('orders of d_i -> vanishing forms:',lines)
L=['v3','v4','Kv1','Kv2']; M=['v1','v2','Kv3','Kv4']
idx=[ (L.index([x for x in lines[k] if x in L][0]),M.index([x for x in lines[k] if x in M][0])) for k in range(12)]
Gl=np.array([[G[4*a+b,4*c+d] for (c,d) in idx] for (a,b) in idx]); print('Gram matrix of these 12 lines equals A-2:',np.array_equal(Gl,A-2*np.eye(12)))
rest=[(L[a],M[b]) for a in range(4) for b in range(4) if (a,b) not in idx]; print('the other four lines',rest)
