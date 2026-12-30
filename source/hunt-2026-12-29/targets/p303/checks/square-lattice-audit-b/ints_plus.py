"""same for T_+ : D_+ = 2 l - A_Q, classes over G phases"""
from ints import *
def periods_plus(K):
    P=Per(K); L=K.word(); n=len(L); idx=[i for i in range(n) if L[i][1]=='G']
    out={}; err=0; IN=[]
    for j,i in enumerate(idx,1):
        a,b=L[i][2]; w1=np.exp(1j*(a+b)/2); I,e=Iacc(P,w1); err=max(err,e); IN.append(I)
        out['h%d'%j]=4*np.pi*abs(I.real)
        out['b%d'%j]=adint(P,a,b,'r')
        im=(i-1)%n; ip=(i+1)%n
        if L[im][0]=='e': out['a%d'%j]=adint(P,*L[im][2],'r')
        if L[(i+2)%n][0]=='e': out['c%d'%j]=adint(P,*L[ip][2],'r')
    ps=[w for X,Y,w in K.complex_crit() if abs(w)<1]
    for k,w in enumerate(ps,1):
        I,e=Iacc(P,w); err=max(err,e)
        for j in (1,2): out['R%d_%d'%(k,j)]=4*np.pi*abs((IN[j-1]-I).real)
    return out,err,len(ps),L,IN
def rel8(o):
    n=o['h1']+o['h2']
    v=[2*(o['b2']+n)+2*n,2*n,-4*o['h1']]+[-o['R%d_1'%i] for i in range(1,5)]
    rel,res,rel2,res2=relation(v)
    M,mb2,mu1=rel[:3]; mi=rel[3:]; mu2=M-mu1; mb1=mb2+2*mu2-sum(mi)/2
    norm=4*M*(M+mb2)-4*mu1**2-sum(x*x for x in mi)
    if (mu1,mu2)<(-mu1,-mu2) or (mu1==mu2==0 and (mb2,mb1)<(-mb2,-mb1)): mu1,mu2,mb1,mb2,mi,M=-mu1,-mu2,-mb1,-mb2,[-x for x in mi],-M
    return (mu1,mu2),(mb1,mb2),tuple(sorted(mi)),norm,res
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); done=0
    from collections import Counter
    cp=Counter(); cm=Counter(); both=Counter()
    while done<N:
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit())!=8: continue
        done+=1
        try:
            om,e1,_,_=periods(K); op,e2,_,_,_=periods_plus(K)
        except Exception as ex: print('fail',ex); continue
        rm=rel8(om); rp=rel8(op)
        gm=rm[3]==-4 and abs(rm[4])<1e-6; gp=rp[3]==-4 and abs(rp[4])<1e-6
        if gm: cm[rm[:3]]+=1
        if gp: cp[rp[:3]]+=1
        if gm and gp: both[(rm[0],rm[1],rp[0],rp[1])]+=1
        else: print('unresolved',done,rm if not gm else '',rp if not gp else '','%.1e %.1e'%(e1,e2))
    print('T_-  (mu),(mb1,mb2),(m_i^(1))'); [print(v,k) for k,v in cm.most_common()]
    print('T_+'); [print(v,k) for k,v in cp.most_common()]
    print('both'); [print(v,k) for k,v in both.most_common(20)]
