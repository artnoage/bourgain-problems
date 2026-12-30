"""omega_-^2 (from T_-), omega_+^2 (from T_+), V (area integral); relation for b_1; for coins with any r"""
from ints_plus import *
def gram(names):
    n=len(names); G=np.zeros((n,n))
    def ip(s,t):
        if s==t: return -0.5 if s[0]=='h' else -2.0
        a,b=sorted((s,t))
        if a[0]=='h' and b[0]=='h': return 0.5
        # j index
        ja=a[1]; jb=b[1]
        if a[0]=='b' and b[0] in 'ch' and ja==jb: return 1.0
        if a[0]=='a' and b[0]=='b' and ja==jb: return 1.0
        if a[0]=='R' and b[0]=='b' : a,b=b,a
        if a[0]=='b' and b[0]=='R': return 1.0 if b.split('_')[1]==a[1] else 0.0
        if b[0]=='b' and a[0]=='R': return 1.0 if a.split('_')[1]==b[1] else 0.0
        if a[0]=='R' and b[0]=='R':
            i,j=a[1:].split('_'); k,l=b[1:].split('_')
            return 2.0 if i==k and j!=l else 0.0
        return 0.0
    for i in range(n):
        for j in range(n): G[i,j]=ip(names[i],names[j])
    return G
def norm2(o,P_):
    base=['h1','h2','b2']+[k for k in ('a1','c1','a2','c2') if k in o]+['R%d_1'%i for i in range(1,P_+1)]
    G=gram(base); Y=np.array([o[k] for k in base])
    if len(base)!=7: return None,None,None,base
    x=np.linalg.solve(G,Y)
    n2=Y@x
    # prediction of all other pairings from the Gram matrix
    pred={}
    for k in o:
        if k in base: continue
        g=np.array([gram([k,b])[0,1] for b in base])
        # class k as a combination of base is given by its products only if V has dim 7
        pred[k]=(g@np.linalg.solve(G,Y),o[k])
    sig=np.linalg.eigvalsh(G)
    return n2,pred,(sum(sig>0),sum(sig<0)),base
def area(K,nr=60,nth=240):
    P=Per(K); x,g=np.polynomial.legendre.leggauss(nr); tot=0
    # rho = u^2 , graded towards 1 too
    for xi,gi in zip(x,g):
        u=(xi+1)/2; rho=u*u*(3-2*u) ; dr=6*u*(1-u)
        s=0
        for t in (np.arange(nth)+0.5)*2*np.pi/nth:
            o1,o2,e,co=P.lat(rho*np.exp(1j*t)); s+=abs((np.conj(o1)*o2).imag)
        tot+=s*2*np.pi/nth*gi/2*dr/rho
    return 4*tot
if __name__=='__main__':
    import sys
    from collections import Counter
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); seen=Counter(); quota=int(sys.argv[3])
    it=0
    while it<N:
        C=haar(rng); K=Coin2(C); r=len(K.real_crit())
        if seen[r]>=quota: continue
        try:
            om,e1,Pn,_=periods(K); op,e2,_,_,_=periods_plus(K)
        except Exception as ex: print('fail',ex); continue
        if max(e1,e2)>1e-9: continue
        seen[r]+=1; it+=1
        nm,pm_,sm,bm=norm2(om,Pn); np_,pp,sp,bp=norm2(op,Pn)
        d=max([abs(a-b)/(1+abs(b)) for a,b in list(pm_.values())+list(pp.values())]) if pm_ is not None and pp is not None else None
        V=area(K)
        print('r',r,'omega_-^2 %.10f omega_+^2 %.10f  area V %.6f'%(nm,np_,V),'sign',sm,sp,'max rel. deviation of predicted pairings %.1e'%d,'(%d predictions)'%(len(pm_)+len(pp)))
