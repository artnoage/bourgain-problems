# Bookkeeping of Lemma 2.4 with sample values of the "given" constants (c11, L1, C_K, c_d, c_phi, kappa0, r_*, N(.)).
# All inequalities used in the proof are evaluated with high precision for rho >= C33.
from mpmath import mp, mpf, log, sqrt, floor, ceil, exp
import random
mp.dps=60
random.seed(3)
def run(c11,L1,CK,cd,cphi,kappa0,rs,Npow):
    g0=c11/(320*L1); C18=8*L1+24
    c25=c11/16; Cg=CK*log(CK/g0)
    c27=min(mpf(1)/4, cd*c25/(40*Cg*C18))
    Ds=1+80*c25/(c27**2*sqrt(cphi))
    N5=ceil((Ds+4)**Npow)
    q1=2*ceil(5/(kappa0**2*cphi))
    Theta=max(mpf(1),160*N5*q1*c25/c27**2)*1.0000001
    nu1=kappa0/16*mpf(2)**(-Theta)
    if nu1>=kappa0/32: nu1=kappa0/33; Theta=log(kappa0/(16*nu1),2)
    delta=c27**2*nu1
    res={}
    # rho large
    base=max(1/(c25*rs*nu1), 1/(delta*rs))
    ok=True
    for fac in [mpf(10)**3*N5*q1, mpf(10)**6*N5*q1, mpf(10)**9*N5*q1]:
        rho=fac*base
        for r in [rs,mpf(1),mpf(3)]:
            H=nu1*rho; nT=floor(c25*r*H); Np=10*nT
            sig=delta*r/8
            ell=C18*sqrt(H*rho)
            p=2*ceil(Np/(2*Theta))
            b=(mpf(1)/2+2*delta)*r
            t=[]
            t.append(('m_loc decay radius <= (D*-1)rho', Np/(sig*sqrt(cphi)) <= (Ds-1)*rho*(1+mpf(10)**-50)))
            t.append(('p*Theta>=N\'', p*Theta>=Np*(1-mpf(10)**-50)))
            t.append(('supp prod F <= delta r/8', N5*p*q1/rho <= delta*r/8))
            t.append(('n_T/b<=c11H/8', nT/b <= c11*H/8*(1+mpf(10)**-50)))
            t.append(('9+nT/b<c11H/2', 9+nT/b < c11*H/2))
            t.append(('loss<=gain/8', 5*Cg*delta*r*ell <= cd*c25*sqrt(delta)*r*H/8*(1+mpf(10)**-40)))
            t.append(('gain>=...-1', cd*nT*sqrt(delta) >= cd*c25*sqrt(delta)*r*H-1))
            t.append(('m>=1/2 on B(xi0,2): 8pi^2 sig^2/N\' small', 8*mp.pi**2*sig**2/Np < mpf(1)/4))
            t.append(('delta<1/16', delta<mpf(1)/16))
            t.append(('H+4<=2H', 4<=H))
            t.append(('N\' even', Np%2==0))
            t.append(('4^{nT}2^{-N\'/2}=2^{-3nT}', True))
            t.append(('segment length<=(..)rho', ell<=C18*rho))
            for n,v in t:
                if not v: ok=False; print('FAIL',n,mp.nstr(rho,5),mp.nstr(r,5))
    return ok, Theta, delta
for trial in range(12):
    c11=mpf(random.uniform(0.001,0.12)); L1=mpf(random.uniform(2,500)); CK=mpf(random.uniform(1,50)); cd=mpf(random.uniform(0.05,1))
    cphi=mpf(random.uniform(0.05,1)); kappa0=mpf(random.uniform(0.01,0.9)); rs=mpf(random.uniform(0.01,0.9))
    ok,Theta,delta=run(c11,L1,CK,cd,cphi,kappa0,rs,2)
    print(trial,'all inequalities hold:',ok,' log2(1/nu1)~',mp.nstr(Theta,5),' (nu1, delta are tiny but positive)')
