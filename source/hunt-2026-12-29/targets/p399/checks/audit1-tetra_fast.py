# vectorised enumeration of the circles of the tetrahedron reflection group down to radius rmin (keeps descendants of circles with radius>=rmin*fac)
import numpy as np, pickle, sys
exec(open('tetra_circles.py').read().split("seen={}")[0].replace("m=int(sys.argv[1]) if len(sys.argv)>1 else 4","m=int(sys.argv[1])").replace("rmin=float(sys.argv[2]) if len(sys.argv)>2 else 0.002","rmin=float(sys.argv[2])"))
fac=0.25
def keyarr(W):
    s=np.maximum(1,np.abs(W).max(1))[:,None]
    q=np.round(W/s,9)+0.0
    return np.ascontiguousarray(np.c_[q,np.round(np.log(s),7)]).view([('',np.float64)]*5).ravel()
allv=V.copy(); allk=np.sort(keyarr(V)); front=V.copy()
for gen in range(80):
    W=np.vstack([front-2*((front@J@n)[:,None])*n[None,:] for n in N])
    r=1/np.abs(W[:,2]-W[:,3]); W=W[r>=rmin*fac]
    if len(W)==0: break
    k=keyarr(W); k,ix=np.unique(k,return_index=True); W=W[ix]
    pos=np.searchsorted(allk,k); pos=np.minimum(pos,len(allk)-1); new=allk[pos]!=k
    W=W[new]; k=k[new]
    if len(W)==0: break
    allk=np.sort(np.concatenate([allk,k])); allv=np.vstack([allv,W]); front=W
    print('gen',gen,'front',len(front),'total',len(allv),flush=True)
ac=allv[:,2]-allv[:,3]; rad=1/np.abs(ac); cen=np.c_[-allv[:,0]/ac,-allv[:,1]/ac]
sel=rad>=rmin
pickle.dump((allv[sel],cen[sel],rad[sel]),open(f'tetra_fast_m{m}.pkl','wb'))
print('m',m,'circles with radius>=',rmin,sel.sum())
for r in [0.032,0.016,0.008,0.004,0.002,0.001,0.0005,0.00025]:
    if r>=rmin: print(r,(rad>=r).sum(), end=' ; ')
print()
