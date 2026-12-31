# Lemma S.1 (a),(b),(c) for several admissible L.  High precision; m_n exact integers.
from mpmath import mp, mpf, log, exp, floor, ceil
import sys
mp.dps=60
M0=mpf(10)**15
q=10**8
kap=mpf(1)/25
l2=log(2)

class Piece:
    """L' = given nondecreasing piecewise function; pieces (t_i, kind, params) with closed-form integrals.
       kinds: ('c',c) constant; ('p',C,al) C(1+t)^al"""
    def __init__(s,pieces,Cs,al,name):
        s.p=pieces; s.Cs=mpf(Cs); s.al=mpf(al); s.name=name
        s.L0=[mpf(0)]
        for i in range(len(pieces)-1):
            s.L0.append(s.L0[-1]+s._int(i,pieces[i][0],pieces[i+1][0]))
    def _int(s,i,a,b):
        k=s.p[i][1]
        if k[0]=='c': return k[1]*(b-a)
        C,al=k[1],k[2]
        return C*((1+b)**(1+al)-(1+a)**(1+al))/(1+al)
    def L(s,t):
        i=max(j for j in range(len(s.p)) if s.p[j][0]<=t)
        return s.L0[i]+s._int(i,s.p[i][0],t)
    def inv(s,y):
        i=max(j for j in range(len(s.p)) if s.L0[j]<=y)
        k=s.p[i][1]; a=s.p[i][0]; r=y-s.L0[i]
        if k[0]=='c': return a+r/k[1]
        C,al=k[1],k[2]
        return (r*(1+al)/C+(1+a)**(1+al))**(1/(1+al))-1
    def Gam(s,x): return s.inv(x*l2)/l2

def wn_log2(Lf,m,m0,logA):
    # w_n=min{<j>: bar a_j<2^{-0.99m}} : L(log w) > logA+0.99 m log2 ; returns lower and exact (if small) log2 w_n
    y=logA+mpf('0.99')*m*l2
    if y<0: return mpf(0)
    t=Lf.inv(y)
    if t<40:
        w=floor(exp(t))+1
        # guard
        while Lf.L(log(w))<=y: w+=1
        while w>1 and Lf.L(log(w-1))>y: w-=1
        return log(w)/l2
    return t/l2

def test(Lf,m0,nmax,step):
    logA_hi=-(mpf('0.99')*m0+2)*l2; logA_lo=-(mpf('0.99')*m0+3)*l2
    m=m0; bad=[]; mins={'a1':mpf('inf'),'a2':mpf('inf'),'b':mpf('inf'),'c':mpf('inf')}
    n=0; ncase3=0
    while n<=nmax:
        m1=-((-1001*m)//1000)
        if n<200 or n%step==0:
            G=Lf.Gam(mpf(m1)); K=G/2     # log2 K_{n+1}
            a1=K-(n+7+log(mpf(m1))/l2)
            Mn=Lf.Cs*(1+3*mpf(m)/q*l2)**Lf.al
            a2=mpf('1e-5')*m-Mn*(log(Mn)/l2+n+7)
            for logA in (logA_hi,logA_lo):
                w=wn_log2(Lf,mpf(m),m0,logA)
                b=mpf(m0+4)/M0-(K-w)
                mins['b']=min(mins['b'],b)
                b2=-(kap/2)*logA/l2-(K-w)
                if b2<0: bad.append(('b2',n))
                if w<5+K:
                    ncase3+=1
                    c=-(kap/2)*logA/l2-K
                    mins['c']=min(mins['c'],c)
                    if c<0: bad.append(('c',n))
                if b<0: bad.append(('b',n))
            if a1<0: bad.append(('a1',n))
            if a2<0: bad.append(('a2',n))
            mins['a1']=min(mins['a1'],a1); mins['a2']=min(mins['a2'],a2)
        m=m1; n+=1
    print(Lf.name,'m0=%.2e'%m0,'bad:',bad[:6],len(bad),{k:mp.nstr(v,6) for k,v in mins.items()},'case3 count',ncase3,'last m_n=%s'%mp.nstr(mpf(m),4))

fam=[]
fam.append(Piece([(mpf(0),('c',M0))],M0,0,'L=M0 t'))
for al in ('0.3','0.5','0.9'):
    fam.append(Piece([(mpf(0),('p',M0,mpf(al)))],M0,al,'L\'=M0(1+t)^%s'%al))
for T in (1,10,1000):
    for al in ('0.5','0.9'):
        fam.append(Piece([(mpf(0),('c',M0)),(mpf(T),('p',M0,mpf(al)))],M0,al,'M0 till %d then M0(1+t)^%s'%(T,al)))
        fam.append(Piece([(mpf(0),('c',M0)),(mpf(T),('p',10**6*M0,mpf(al)))],10**6*M0,al,'M0 till %d then 1e6 M0(1+t)^%s'%(T,al)))
for Lf in fam:
    # threshold for "m0 large": try increasing m0
    for e in (24,30,40,60,100,200):
        m0=10**e
        test(Lf,m0,60000,97)
