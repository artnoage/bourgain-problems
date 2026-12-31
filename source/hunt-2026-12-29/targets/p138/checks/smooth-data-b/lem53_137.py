# Lemma 5.3 (new form, (4.9)) and (13.7), sampled in logarithmic variables with the true parameters and extreme s.  mpmath, 40 digits
import random
from mpmath import mp, mpf, log, exp
import importlib.util,sys
mp.dps=40
random.seed(3)
src=open('lemS1.py').read().split("fam=[]")[0]
exec(src)
eps=mpf(10)**-5; g=mpf(10)**-4; l2=log(2)
def fam():
    F=[]
    F.append(Piece([(mpf(0),('c',M0))],M0,0,'M0 t'))
    F.append(Piece([(mpf(0),('p',M0,mpf('0.5')))],M0,'0.5','M0(1+t)^.5'))
    F.append(Piece([(mpf(0),('p',M0,mpf('0.9')))],M0,'0.9','M0(1+t)^.9'))
    for T in ('0.01','1','5'):
        F.append(Piece([(mpf(0),('c',M0)),(mpf(T),('p',10**4*M0,mpf('0.7')))],10**4*M0,'0.7','jump at %s'%T))
    return F
def run(Lf,m0,k):
    m=mpf(m0)
    for _ in range(k): m=mpf(-((-1001*int(m))//1000))
    logA=-(mpf('0.99')*m0+random.choice([2,3]))*l2
    lY=3*m/q*l2
    Mn=Lf.Cs*(1+lY)**Lf.al
    lCL=-2*eps*logA+2*lY+2*g*m*l2          # C_L = A^{-2eps}Y_n^2 2^{2g m_n}
    lu=lambda t:max(-mpf('1.2')*m*l2-q*t,-mpf('2.4')*m*l2)
    lthr=lambda t:-(mpf('1.2')+g)*m*l2-q*t
    worst=mpf('inf'); worst137=mpf('inf'); cnt=0;far=0
    cap=lY*mpf('1.4')/ (3/mpf(q)) /M0      # log<j> for close modes is <= 1.3 m/M0
    for _ in range(3000):
        def rt():
            z=random.random()
            if z<0.4: return lY*mpf(random.random())
            if z<0.7: return min(lY,mpf(random.random())*3*mpf('1.3')*m*l2/M0)
            return min(lY,abs(mpf('1.2')*m*l2/M0*(1+mpf(random.gauss(0,1))*mpf(10)**(-random.randint(0,12)))))
        t=rt(); tp=rt() if random.random()<0.5 else min(lY,max(mpf(0),t+mpf(random.gauss(0,1))*mpf(10)**(-random.randint(0,16))*lY))
        ls=eps*logA-mpf('1.1')*t; lsp=-eps*logA+mpf('0.1')*tp
        if random.random()<0.3: ls=mpf(0)
        if random.random()<0.3: lsp=mpf(0)
        la=logA+ls-Lf.L(t); lap=logA+lsp-Lf.L(tp)
        close=la>=lthr(t); closep=lap>=lthr(tp)
        lR=mpf(0) if close else la-log(50)-lu(t)
        lRp=mpf(0) if closep else lap-log(50)-lu(tp)
        lr=max(l2,t-tp)
        sl=lCL+Mn*lr+lR-lRp
        worst=min(worst,sl/m); cnt+=1; far+= (not close)
        # (13.7): l in Lambda_n with log t, h in S_n
        th=lY*(1+mpf(random.expovariate(1))*mpf(10)**(-random.randint(0,12)))
        lah=logA-eps*logA+mpf('0.1')*th-Lf.L(th)-log(50)
        lul=(-(mpf('1.2')+2*g)*m*l2-q*t) if close else la-log(50)
        rhs=-2*eps*logA+4*lY
        worst137=min(worst137,(rhs+min(lul,-mpf('2.4')*m*l2)-lah-2*th)/m if False else (rhs+lul-lah-2*th)/m,(rhs-mpf('2.4')*m*l2-lah-2*th)/m)
    return worst,worst137,cnt,far
for Lf in fam():
    for m0,k in ((10**8,0),(10**12,0),(10**12,5000),(10**20,0),(10**40,100)):
        w,w2,c,f=run(Lf,m0,k)
        print(Lf.name,'m0=%.0e k=%d'%(m0,k),'min slack (4.9)/m_n = %s'%mp.nstr(w,6),' min slack (13.7)/m_n = %s'%mp.nstr(w2,6),'samples',c,'far',f)
