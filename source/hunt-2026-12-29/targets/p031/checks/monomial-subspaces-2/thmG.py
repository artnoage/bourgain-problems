# Theorem G / (6.1): explicit isomorphism E_A -> l_oo^{|A|} from the second derivation (greedy set sigma), exact norms.
# Group: Delta = K' = prod Z_{n_i}; Gamma = dual group = the same product; character chi_a(g)=exp(2 pi i sum a_i g_i/n_i).
import numpy as np, itertools, math, sys
class Grp:
    def __init__(s,ns):
        s.ns=np.array(ns); s.N=int(np.prod(ns))
        s.el=np.array(list(itertools.product(*[range(n) for n in ns])),dtype=int)
        s.idx={tuple(e):i for i,e in enumerate(s.el)}
        ph=(s.el/s.ns)@s.el.T
        s.F=np.exp(2j*np.pi*ph)      # F[a,g]=chi_a(g), symmetric
    def subgroup(s,gens):
        S={tuple(np.zeros(len(s.ns),dtype=int))}; fr=list(S)
        while fr:
            nw=[]
            for x in fr:
                for g in gens:
                    y=tuple((np.array(x)+np.array(g))%s.ns)
                    if y not in S: S.add(y); nw.append(y)
            fr=nw
        return S
    def coset(s,x,S): return set(tuple((np.array(x)+np.array(y))%s.ns) for y in S)
    def annih(s,S):
        ids=[s.idx[x] for x in S]
        return [i for i in range(s.N) if np.allclose(s.F[ids,i],1)]
    def P(s,A): # matrix of P_A on l_oo(Gamma): (P f)(g)=1/N sum_h f(h) sum_{a in A} chi_a(g-h)
        ids=[s.idx[x] for x in A]
        if not ids: return np.zeros((s.N,s.N),dtype=complex)
        Fa=s.F[ids]  # |A| x N
        return (Fa.T@Fa.conj())/s.N
def opnorm(M): return np.abs(M).sum(axis=1).max() if M.size else 0.0

def basis_iso(G,coset):
    """isometry between E_D and l_oo^{|D|}: returns (T,Tinv): T: C^{|D|}->l_oo(Gamma) with range E_D, Tinv: restriction to transversal"""
    x=next(iter(coset)); K=set(tuple((np.array(y)-np.array(x))%G.ns) for y in coset)
    H=G.annih(K)                     # subgroup of Gamma, functions in E_K are constant on its cosets
    seen=-np.ones(G.N,dtype=int); tr=[]
    for g in range(G.N):
        if seen[g]<0:
            for h in H:
                j=G.idx[tuple((G.el[g]+G.el[h])%G.ns)]; seen[j]=len(tr)
            tr.append(g)
    chi=G.F[G.idx[tuple(x)]]
    T=np.zeros((G.N,len(tr)),dtype=complex)
    for g in range(G.N): T[g,seen[g]]=chi[g]*np.conj(chi[tr[seen[g]]])
    Ti=np.zeros((len(tr),G.N),dtype=complex)
    for i,g in enumerate(tr): Ti[i,g]=1
    return T,Ti

def greedy(G,anns,theta,m,rng):
    """set sigma with |sigma cap (g+H_i)| <= theta |H_i| for all cosets"""
    lab=[]
    for H in anns:
        seen=-np.ones(G.N,dtype=int); c=0
        for g in range(G.N):
            if seen[g]<0:
                for h in H: seen[G.idx[tuple((G.el[g]+G.el[h])%G.ns)]]=c
                c+=1
        lab.append((seen,np.zeros(c,dtype=int),int(math.floor(theta*len(H)+1e-9))))
    sig=[]
    for g in rng.permutation(G.N):
        if len(sig)==m: break
        if all(cnt[seen[g]]<t for seen,cnt,t in lab):
            sig.append(g)
            for seen,cnt,t in lab: cnt[seen[g]]+=1
    return sorted(sig)

def iso(G,cosets,theta,rng):
    """A = Delta minus union of the cosets. returns norms of the explicit isomorphism E_A -> l_oo^{|A|}.
       The complement B is split into B_i = D_i minus (D_1 u ... u D_{i-1}); for l=1 E_B is isometric to l_oo.
       For l>=2 we use T from the recursive construction."""
    allel=set(tuple(e) for e in G.el)
    B=set().union(*cosets); A=allel-B
    PB=G.P(B); PA=np.eye(G.N)-PB
    # isomorphism T: C^m -> E_B, Tinv : l_oo(Gamma)->C^m with Tinv T = 1 and Tinv = Tinv P_B
    T,Ti=iso_union(G,cosets,theta,rng)
    m=T.shape[1]
    anns=[G.annih(set(tuple((np.array(y)-np.array(next(iter(c))))%G.ns) for y in c)) for c in cosets]
    sig=greedy(G,anns,theta,m,rng)
    if len(sig)<m: return None
    R=np.zeros((G.N,G.N)); R[sig,sig]=1
    v=R@PA
    vs=v[np.ix_(sig,sig)]
    q=np.zeros((G.N,G.N),dtype=complex); q[sig,:]=np.linalg.solve(vs,v[sig,:])
    I=np.eye(G.N)
    p=PB@(I-q)
    J=np.zeros((m,G.N)); J[np.arange(m),sig]=1       # l_oo^sigma -> C^m
    Phi=(I-R)@(T@J@q+(I-p-q))@PA
    rest=[g for g in range(G.N) if g not in set(sig)]
    Phi=Phi[rest,:]                                  # E_A (extended by P_A) -> l_oo^{rest}
    Emb=np.zeros((G.N,len(rest))); Emb[rest,np.arange(len(rest))]=1
    Psi=PA@((J.T@Ti@p)+(I-p-q))@(I-q)@Emb            # inverse
    err=max(np.abs(Phi@Psi-np.eye(len(rest))).max(),np.abs(Psi@Phi-PA).max())
    return dict(nA=len(A),nB=m,normPA=opnorm(PA),PBsig=opnorm(PB[:,sig]),Phi=opnorm(Phi),Psi=opnorm(Psi),err=err,Tn=opnorm(T),Tin=opnorm(Ti),Phi_m=Phi,Psi_m=Psi)

def iso_union(G,cosets,theta,rng):
    Ts=[];Tis=[]
    for i,D in enumerate(cosets):
        prev=[D&c for c in cosets[:i]]; prev=[c for c in prev if c]
        if not prev:
            T,Ti=basis_iso(G,D); Ts.append(T); Tis.append(Ti@G.P(D)); continue
        if any(c==D for c in prev): continue
        # E_{D minus prev}: transfer to the group K_i = D - x
        x=next(iter(D))
        Bi=D-set().union(*prev)
        # work inside l_oo(Gamma) restricted to a transversal of ann(K_i)
        T0,Ti0=basis_iso(G,D)    # E_D ~ l_oo^{|D|}
        n=T0.shape[1]
        # P_{prev} in these coordinates
        PBp=Ti0@G.P(set().union(*prev))@T0; I=np.eye(n)
        # recursive T for union of prev inside E_D
        Tp,Tip=iso_union(G,prev,theta,rng)
        Tp=Ti0@Tp; Tip=Tip@T0; mm=Tp.shape[1]
        # sigma by greedy on coordinates (row sums of |PBp| restricted <= 1/2): exact greedy
        sig=[]; acc=np.zeros(n)
        for g in rng.permutation(n):
            if len(sig)==mm: break
            if (acc+np.abs(PBp[:,g])).max()<=0.75: sig.append(g); acc+=np.abs(PBp[:,g])
        if len(sig)<mm: raise RuntimeError("index too small")
        sig=sorted(sig)
        R=np.zeros((n,n)); R[sig,sig]=1
        PAp=I-PBp; v=R@PAp
        q=np.zeros((n,n),dtype=complex); q[sig,:]=np.linalg.solve(v[np.ix_(sig,sig)],v[sig,:])
        p=PBp@(I-q); J=np.zeros((mm,n)); J[np.arange(mm),sig]=1
        rest=[g for g in range(n) if g not in set(sig)]
        Phi=((I-R)@(Tp@J@q+(I-p-q))@PAp)[rest,:]
        Emb=np.zeros((n,len(rest))); Emb[rest,np.arange(len(rest))]=1
        Psi=PAp@((J.T@Tip@p)+(I-p-q))@(I-q)@Emb
        Ts.append(T0@Psi); Tis.append(Phi@Ti0@G.P(D))
    T=np.hstack(Ts); Ti=np.vstack(Tis)
    return T,Ti
if __name__=="__main__":
    rng=np.random.default_rng(5)
    print("A = Delta minus one subgroup H of index q: norms of the explicit isomorphism")
    print(" group            q    |A|    ||P_A||  (2-2/q)   ||Phi||  ||Phi^-1||  product   err")
    for ns,gens,q in [([2]*5,None,8),([2]*6,None,8),([2]*7,None,8),([2]*8,None,8),([2]*9,None,8),([2]*10,None,8),([2]*9,None,16),([2]*10,None,64),([2]*10,None,4),
                      ([64],[[8]],8),([256],[[8]],8),([1024],[[8]],8),([1000],[[10]],10),([900],[[30]],30),([32,32],[[0,1],[8,0]],8)]:
        G=Grp(ns)
        if gens is None:
            r_=int(math.log2(q)); d=len(ns)
            gens=[list(np.eye(d,dtype=int)[i]) for i in range(d-r_)]
        H=G.subgroup(gens); assert G.N//len(H)==q
        out=iso(G,[H],0.5 if q<=4 else 0.26,rng)
        if out is None: print(ns,q,"no sigma"); continue
        nm="Z2^%d"%len(ns) if ns==[2]*len(ns) else "x".join("Z%d"%n for n in ns)
        print(f" {nm:14s} {q:4d} {out['nA']:6d} {out['normPA']:9.4f} {2-2/q:8.4f} {out['Phi']:9.3f} {out['Psi']:9.3f} {out['Phi']*out['Psi']:9.2f}   {out['err']:.1e}",flush=True)
