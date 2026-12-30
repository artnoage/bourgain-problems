# Direct test of Proposition 1.1(i) for the group of dodeca.py: inversive products <u_i, gamma u_j> of circles contained in Lambda
# (planes of the 6 far faces and of the removed face). Tangent circles <=> product = +-1 for different planes.
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from dodeca import *
base=[U[0]]+[U[j] for j in far]
B=60.
seen=set(); q=deque(); W=[]
for u in base:
    k=tuple(np.round(u if u[3]>=0 else -u,5)); seen.add(k); q.append(u); W.append(u)
while q:
    u=q.popleft()
    for S in gens:
        w=S@u
        if abs(w[3])>B: continue
        c=w if (w[3]>1e-9 or (abs(w[3])<=1e-9 and tuple(w)>tuple(-w))) else -w
        k=tuple(np.round(c,5))
        if k not in seen: seen.add(k); q.append(w); W.append(w)
W=np.array(W); P=np.abs(np.array(base)@J@W.T); print('planes in the orbit with height <=',B,':',len(W))
v=np.sort(P.ravel()); vals=[v[0]]
for t in v:
    if t-vals[-1]>1e-5: vals.append(t)
print('smallest different values of |<u_i,w>|:',np.round(vals[:12],5))
same=np.sum(np.abs(P-1)<1e-6); print('entries equal to 1:',same)
bad=[(i,j) for i,j in zip(*np.where(np.abs(P-1)<1e-6)) if min(np.abs(W[j]-base[i]).max(),np.abs(W[j]+base[i]).max())>1e-6]
print('entries equal to 1 for different planes (tangent circles):',len(bad))
