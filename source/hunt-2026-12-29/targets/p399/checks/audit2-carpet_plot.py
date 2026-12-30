import re
src=open('carpet_fup.py').read().split("Q1 = ")[0]
exec(src)
orb=orbit(0.002); cen=(orb[:,1]+1j*orb[:,2])/orb[:,0]; rad=1/orb[:,0]
o=np.argsort(-rad)[:16]
for i in o: print('disc centre %.4f%+.4fi radius %.4f'%(cen[i].real,cen[i].imag,rad[i]))
print(len(orb))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9,9)); ax.add_patch(plt.Circle((0,0),1,fc='k'))
for ce,ra in zip(cen,rad):
    if abs(ce)<1e-9 and abs(ra-1)<1e-9: continue
    ax.add_patch(plt.Circle((ce.real,ce.imag),ra,fc='w',lw=0))
ax.set_xlim(-1.05,1.05); ax.set_ylim(-1.05,1.05); ax.set_aspect('equal'); plt.savefig('carpet.png',dpi=80)
# minimal distance / tangency test: signed inversive products of the discs (disjoint non tangent => product < -1)
idx=np.argsort(-rad)[:1500]; V=orb[idx]; P=V@J@V.T; np.fill_diagonal(P,-9); print('max off-diagonal inversive product (tangent = -1 for exterior orientation):', P[np.triu_indices(len(V),1)].max(), ' closest |P| to 1:', np.abs(np.abs(P[np.triu_indices(len(V),1)])-1).min())
