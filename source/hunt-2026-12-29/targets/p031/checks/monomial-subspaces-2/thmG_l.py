from thmG import *
rng=np.random.default_rng(11)
def E(d,ids): 
    I=np.eye(d,dtype=int); return [list(I[i]) for i in ids]
print(" group          case                                   |A|   ||P_A||   ||P_B|sigma||  ||Phi||  ||Phi^-1||   err")
def show(nm,case,G,cs,theta):
    out=iso(G,cs,theta,rng)
    if out is None: print(f" {nm:12s} {case:36s} no sigma"); return
    print(f" {nm:12s} {case:36s} {out['nA']:6d} {out['normPA']:9.4f} {out['PBsig']:12.4f} {out['Phi']:10.3f} {out['Psi']:10.3f}   {out['err']:.1e}",flush=True)
for d in (6,7,8,9,10):
    G=Grp([2]*d)
    # two subgroups of index 8 in general position: x1=x2=x3=0 and x4=x5=x6=0
    H1=G.subgroup(E(d,range(3,d))); H2=G.subgroup(E(d,[0,1,2]+list(range(6,d))))
    x=[0]*d; x[0]=1
    show("Z2^%d"%d,"l=2, index 8, 8, general position",G,[H1,H2],0.2)
    show("Z2^%d"%d,"l=2, index 8, 8, cosets",G,[G.coset(x,H1),H2],0.2)
for d in (7,8,9,10):
    G=Grp([2]*d)
    H1=G.subgroup(E(d,range(3,d))); H2=G.subgroup(E(d,[0,1,2]+list(range(6,d)))); 
    H3=G.subgroup(E(d,list(range(6,d)))+[[1,0,0,1,0,0]+[0]*(d-6),[0,1,0,0,1,0]+[0]*(d-6),[0,0,1,0,0,1]+[0]*(d-6)])
    show("Z2^%d"%d,"l=3, index 8,8,8 (three 'lines')",G,[H1,H2,H3],0.2)
for n in (256,512,1024):
    G=Grp([n]); 
    show("Z%d"%n,"l=2: 8Z, 1+16Z",G,[G.subgroup([[8]]),G.coset([1],G.subgroup([[16]]))],0.2)
for n in (210,420,840,1680):
    G=Grp([n]); 
    show("Z%d"%n,"l=2: 10Z, 21Z",G,[G.subgroup([[10]]),G.subgroup([[21]])],0.2)
for n in (17*16,17*16*2,17*16*4,17*16*6):
    G=Grp([n]); 
    show("Z%d"%n,"l=3: 16Z, 17Z, 1+17Z",G,[G.subgroup([[16]]),G.subgroup([[17]]),G.coset([1],G.subgroup([[17]]))],0.2)
