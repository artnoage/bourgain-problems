"""Lemma F: chambers P_- = Q_J cap delta^perp with doubles (complex pairs). finite volume <=> all extremal rays of the closed cone have norm >= 0.
claims: finite volume => at least one double index, no empty J_i, and every double index has a genuine facet."""
from lemma81 import *
def rank(rows):
    return nullspace(rows,7)[1] if rows else 0
def work(a):
    d,J=a
    r=analyse((d,J,'all'))
    if not r['W'] or not r['interior']: return None
    fin=all(n>=0 for n in r['norms'])
    if not fin: return (d,J,False,None,None)
    if timelike_interior(r)<1e-9: return None
    gen=[]
    for i,s in enumerate(r['S']):
        on=[w for w in r['rays'] if sum(x*y for x,y in zip(F[s],w))==0]
        if rank(on)==5: gen.append(s)
    return (d,J,True,gen,len(r['rays']))
if __name__=='__main__':
    Mmax,B=int(sys.argv[1]),int(sys.argv[2])
    opts=((),(1,),(2,),(1,2))
    Js=[J for J in itertools.combinations_with_replacement(opts,4) if J.count((1,))<=2 and J.count((2,))<=2]
    args=[]
    for d in deltas(Mmax,B):
        mu1,mu2,mb2=d[:3]; M=mu1+mu2; mb1=2*M-2*mu1-sum(d[3:])//2+mb2
        if mb1<-1 or mb2<-1: continue
        for J in Js:
            ok=all((d[3+i] if j==1 else M-d[3+i])>=-1 for i in range(4) for j in J[i]) and all(not(J[i]==J[i+1] and d[3+i]>d[4+i]) for i in range(3))
            if ok: args.append((d,J))
    print('patterns',len(args),flush=True)
    with Pool(8) as p: R=[x for x in p.map(work,args,chunksize=50) if x]
    fin=[x for x in R if x[2]]; print('interior',len(R),'finite volume',len(fin))
    viol=0; cnt={}
    for d,J,_,gen,nr in fin:
        P=J.count((1,2)); cnt[(P,J.count(()),d[0]+d[1])]=cnt.get((P,J.count(()),d[0]+d[1]),0)+1
        miss=[i+1 for i in range(4) if J[i]==(1,2) and not('r%d_1'%(i+1) in gen or 'r%d_2'%(i+1) in gen)]
        if P==0 or () in J or miss: viol+=1; print('VIOLATION',d,J,gen,miss)
        else: print(' finite: mu',d[:2],'mb2',d[2],'m',d[3:],'J',J,'facets',gen,'vertices',nr)
    print('(P, number of empty J_i, M): count',cnt); print('violations',viol)
