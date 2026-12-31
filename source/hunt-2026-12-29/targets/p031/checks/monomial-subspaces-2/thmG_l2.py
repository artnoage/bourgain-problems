from thmG import *
import thmG
rng=np.random.default_rng(11)
def exact_sigma(PB,m,cap,rng,tries=20):
    N=PB.shape[0]; W=np.abs(PB)
    for t in range(tries):
        acc=np.zeros(N); sig=[]
        cand=list(rng.permutation(N))
        for g in cand:
            if len(sig)==m: break
            if (acc+W[:,g]).max()<=cap: sig.append(g); acc+=W[:,g]
        if len(sig)==m: return sorted(sig)
    return None
def iso2(G,cosets,cap,rng):
    allel=set(tuple(e) for e in G.el); B=set().union(*cosets); A=allel-B
    PB=G.P(B); I=np.eye(G.N); PA=I-PB
    T,Ti=iso_union(G,cosets,0.2,rng); m=T.shape[1]
    sig=exact_sigma(PB,m,cap,rng)
    if sig is None: return None
    R=np.zeros((G.N,G.N)); R[sig,sig]=1
    v=R@PA; q=np.zeros((G.N,G.N),dtype=complex); q[sig,:]=np.linalg.solve(v[np.ix_(sig,sig)],v[sig,:])
    p=PB@(I-q); J=np.zeros((m,G.N)); J[np.arange(m),sig]=1
    ss=set(sig); rest=[g for g in range(G.N) if g not in ss]
    Phi=((I-R)@(T@J@q+(I-p-q))@PA)[rest,:]
    Emb=np.zeros((G.N,len(rest))); Emb[rest,np.arange(len(rest))]=1
    Psi=PA@((J.T@Ti@p)+(I-p-q))@(I-q)@Emb
    err=max(np.abs(Phi@Psi-np.eye(len(rest))).max(),np.abs(Psi@Phi-PA).max())
    return dict(nA=len(A),normPA=opnorm(PA),PBsig=opnorm(PB[:,sig]),Phi=opnorm(Phi),Psi=opnorm(Psi),err=err,T=opnorm(T),Ti=opnorm(Ti))
def E(d,ids): 
    I=np.eye(d,dtype=int); return [list(I[i]) for i in ids]
print(" group        case                                     |A|   ||P_A||   ||P_B|sigma||  ||Phi||  ||Phi^-1||   err")
def show(nm,case,G,cs,cap=0.8):
    try: out=iso2(G,cs,cap,rng)
    except RuntimeError as e: print(nm,case,"recursion:",e); return
    if out is None: print(f" {nm:10s} {case:38s} no sigma"); return
    print(f" {nm:10s} {case:38s} {out['nA']:6d} {out['normPA']:9.4f} {out['PBsig']:12.4f} {out['Phi']:10.3f} {out['Psi']:10.3f}   {out['err']:.1e}",flush=True)
for d in (6,7,8,9,10):
    G=Grp([2]*d)
    H1=G.subgroup(E(d,range(3,d))); H2=G.subgroup(E(d,[0,1,2]+list(range(6,d)))); x=[0]*d; x[0]=1
    show("Z2^%d"%d,"l=2, index 8, 8, general position",G,[H1,H2])
    show("Z2^%d"%d,"l=2, index 8, 8, coset+subgroup",G,[G.coset(x,H1),H2])
for d in (8,9,10,11):
    G=Grp([2]*d)
    H1=G.subgroup(E(d,range(4,d))); H2=G.subgroup(E(d,[0,1,2,3]+list(range(8,d)))) 
    H3=G.subgroup(E(d,list(range(8,d)))+[[1 if j in (i,i+4) else 0 for j in range(d)] for i in range(4)])
    show("Z2^%d"%d,"l=2, index 16 x 2",G,[H1,H2])
    show("Z2^%d"%d,"l=3, index 16 (three 'lines')",G,[H1,H2,H3])
for n in (256,512,1024,2048):
    G=Grp([n]); 
    show("Z%d"%n,"l=2: 8Z, 1+16Z",G,[G.subgroup([[8]]),G.coset([1],G.subgroup([[16]]))])
    show("Z%d"%n,"l=3: 8Z, 1+16Z, 3+32Z",G,[G.subgroup([[8]]),G.coset([1],G.subgroup([[16]])),G.coset([3],G.subgroup([[32]]))])
