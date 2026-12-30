# Lemma 5(c): S_exact(kappa)=sum_l (|mu_{>l}(kappa)|^2-|mu_{>l-1}(kappa)|^2) telescopes; S_block(kappa)=sum_l |mu_{>l}(k_l)|^2 sigma_l(k_l)^2 with
# k_l=W_l floor(kappa/W_l), W_l=Q_{l-1} ceil(2^{l+1} n_l/Q_{l-1}). Exact rational phases, three class-S data sets.
from fractions import Fraction as Fr
import cmath, math, random
random.seed(1)
def e(x):                        # x Fraction -> e(x), reduced mod 1 exactly
    x=x-(x.numerator//x.denominator); return cmath.exp(2j*math.pi*float(x))
class Data:
    def __init__(s,nus,n,Q,om): s.nus=nus;s.n=[1]+n;s.Q=[1]+Q;s.om=[None]+om;s.L=len(nus)
    def mu(s,i,k): return sum(p*e(k*v) for v,p in s.nus[i-1])
    def W(s,l): q=s.Q[l-1]; return q*(-((-2**(l+1)*s.n[l])//q))
def squares(primes,sign):
    # growth exactly (S1),(S3) (without the factor rho_l^{-l} which only (R1) needs)
    n=[];Q=[];om=[];nus=[]; q=4; Qp=1
    for l,p in enumerate(primes,1):
        nl=p*q
        if sign>0: r=nl*Qp*4**l; qn=r*(1+4**(l+1)*p)
        else: r=q*4**l*p*p; qn=r*p*2**(l+1)
        nus.append([(Fr(i*i%p,r*p),1.0/p) for i in range(p)]); n.append(nl);Q.append(r*p);om.append(Fr(1,r))
        Qp=r*p;q=qn
    return Data(nus,n,Q,om)
def rare(Lmax):
    n=[];Q=[];om=[];nus=[];npv=1;Qp=1
    for l in range(1,Lmax+1):
        p=l+2; q=npv*Qp*4**l; nl=p*q; QQ=2*Qp*4**l; QQ*=-((-8**l*nl)//QQ)
        nus.append([(Fr(1,QQ),1.0/p),(Fr(0),1-1.0/p)]); n.append(nl);Q.append(QQ);om.append(Fr(1,QQ)); npv=nl;Qp=QQ
    return Data(nus,n,Q,om)
def check(name,D,kaps,L0=1):
    worst=0;worstdiff=[0]*(D.L+1);mx=0
    for K in kaps:
        def tails(k):
            m=[D.mu(i,k) for i in range(1,D.L+1)]; t=[0]*(D.L+1); t[D.L]=1
            for l in range(D.L,0,-1): t[l-1]=t[l]*m[l-1]
            return m,t       # t[l]=mu_{>l}
        mK,tK=tails(K); tot=0
        for l in range(L0,D.L+1):
            W=D.W(l); k=W*((K.numerator//K.denominator)//W) if K>=0 else W*((K/W).numerator//(K/W).denominator)
            mk,tk=tails(Fr(k)); 
            blk=abs(tk[l])**2*(1-abs(mk[l-1])**2); ex=abs(tK[l])**2-abs(tK[l-1])**2
            worstdiff[l]=max(worstdiff[l],abs(blk-ex)*2**l); tot+=blk
        ex=1-abs(tK[L0-1])**2
        mx=max(mx,tot)
    print(f'{name}: levels {D.L}, max_kappa sum_l |mu_>l(k_l)|^2 sigma_l(k_l)^2 = {mx:.4f}; max over kappa of 2^l*|block term - telescoping term| by l: '+' '.join(f'{x:.2e}' for x in worstdiff[1:]))
def kaps(D,N):
    out=[]
    for _ in range(N):
        t=random.random(); 
        if t<0.4:   # log-uniform size
            j=random.randrange(D.L); out.append(Fr(random.randrange(1,2*D.Q[j+1]))+Fr(random.randrange(10**6),10**6))
        elif t<0.8: # adversarial: combination of halves / small multiples of the Q's
            out.append(sum((Fr(D.Q[i])*Fr(random.randrange(0,5),random.choice([2,3,4,7])) for i in range(1,D.L+1)),Fr(0)))
        else: out.append(-Fr(random.randrange(1,D.Q[random.randrange(D.L)+1])))
    return out
D=squares([5,7,11,13,17],+1); check('alpha_+ type (squares)',D,kaps(D,400))
D=squares([5,7,11,13,17],-1); check('alpha_- type (squares)',D,kaps(D,400))
D=rare(12); ks=kaps(D,200)+[Fr(sum(D.Q[a:b]),2) for a in range(1,12) for b in range(a+1,14)]
check('rare values (Theorem 5)',D,ks)
