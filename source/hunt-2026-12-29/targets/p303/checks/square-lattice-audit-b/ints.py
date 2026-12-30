"""integers mu_1, mu_2, m_b, m_i from periods, for arbitrary r (uses classes a,b,c,h,R)"""
from periods import *
import flint
def adint(P,a,b,which,tol=1e-13,depth=0,ng=20):
    x,g=np.polynomial.legendre.leggauss(ng)
    f=lambda u,v: sum((P.realimag(np.exp(1j*(u+(v-u)*(xi+1)/2)))[1 if which=='v' else 0])*gi for xi,gi in zip(x,g))*(v-u)/2
    def rec(u,v,I0,d):
        m=(u+v)/2; I1=f(u,m); I2=f(m,v)
        if abs(I1+I2-I0)<tol*(1+abs(I0)) or d>30: return I1+I2
        return rec(u,m,I1,d+1)+rec(m,v,I2,d+1)
    return rec(a,b,f(a,b),0)
def Iacc(P,w):
    v1=P.I(w,segs=8,ng=24); v2=P.I(w,segs=10,ng=30)
    return v2,abs(v1-v2)
def periods(K):
    """dict name -> positive pairing with x_- (same normalisation)"""
    P=Per(K); L=K.word(); n=len(L); idx=[i for i in range(n) if L[i][1]=='N']
    out={}; err=0
    IN=[]
    for j,i in enumerate(idx,1):
        a,b=L[i][2]; w1=np.exp(1j*(a+b)/2); I,e=Iacc(P,w1); err=max(err,e); IN.append(I)
        out['h%d'%j]=4*np.pi*abs(I.imag)
        out['b%d'%j]=adint(P,a,b,'v')
        # a_j : arc before if both letters s
        l0=L[i][0]          # letter at the start of the N arc = s_b
        im=(i-1)%n; ip=(i+1)%n
        if L[im][0]=='s': out['a%d'%j]=adint(P,*L[im][2],'v')
        if L[(i+2)%n][0]=='s': out['c%d'%j]=adint(P,*L[ip][2],'v')
    ps=[w for X,Y,w in K.complex_crit() if abs(w)<1]
    for k,w in enumerate(ps,1):
        I,e=Iacc(P,w); err=max(err,e)
        for j in (1,2): out['R%d_%d'%(k,j)]=4*np.pi*abs((IN[j-1]-I).imag)
    return out,err,len(ps),L
def relation(vals,scale=1e10):
    n=len(vals); M=flint.fmpz_mat(n,n+1)
    for i in range(n):
        M[i,i]=1; M[i,n]=int(round(vals[i]*scale))
    R=M.lll()
    return [int(R[0,i]) for i in range(n)],int(R[0,n])/scale,[int(R[1,i]) for i in range(n)],int(R[1,n])/scale
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); done=0
    from collections import Counter
    cnt=Counter()
    while done<N:
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit())!=8: continue
        done+=1
        try: o,err,P_,L=periods(K)
        except Exception as ex: print('fail',ex); continue
        n=o['h1']+o['h2']
        v=[2*(o['b2']+2*n),2*n,-4*o['h1']]+[-o['R%d_1'%i] for i in range(1,5)]
        # coefficients: M, m_b2, mu_1, m_i ; relation: 2M(b2+n)+(2 m_b2+2M) n -4 mu1 h1 - sum m_i R_i = 0
        v=[2*(o['b2']+n)+2*n,2*n,-4*o['h1']]+[-o['R%d_1'%i] for i in range(1,5)]
        rel,res,rel2,res2=relation(v)
        M,mb2,mu1=rel[:3]; mi=rel[3:]; mu2=M-mu1; mb1=mb2+2*mu2-sum(mi)/2
        norm=4*M*(M+mb2)-4*mu1**2-sum(x*x for x in mi)
        if (mu1,mu2)<(-mu1,-mu2) or (mu1==mu2==0 and mb2<0): mu1,mu2,mb1,mb2,mi,M=-mu1,-mu2,-mb1,-mb2,[-x for x in mi],-M
        print('mu',mu1,mu2,'m_b',mb1,mb2,'m_i^(1)',mi,'m_i^(2)',[M-x for x in mi],'check(-4):',norm,'res %.1e'%res,'err %.1e'%err,'second vector size',max(abs(x) for x in rel2))
        cnt[(abs(mu1),abs(mu2))]+=1
    print(cnt)
