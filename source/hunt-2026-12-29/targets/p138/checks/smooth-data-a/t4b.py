# explicit form of (S.12) from the second derivation:
# E <= C_*(1.5 r+1) + (M0/4)(1+log r+log o) + C_*(1-b)(4 C_* b/M0)^{b/(1-b)} (log r)^{1/(1-b)},  b=alpha_*
import mpmath as mp, random
mp.mp.dps=60
random.seed(5)
def Emax(l1,l,Cs,b): return Cs*((1+l)**(b+1)-(1+l1)**(b+1))/(b+1)
worst=mp.inf; cnt=0
for it in range(120000):
    b=mp.mpf(random.choice([0,0.1,0.3,0.5,0.7,0.8,0.9,0.95]))
    M0=mp.mpf(random.choice([8,100,10**15])); Cs=M0*mp.mpf(10)**random.choice([0,0,random.uniform(0,1),random.uniform(0,4)])
    r=random.choice([4,5,6,8,16,100,1000,10**5,10**9,10**20])
    lo=mp.mpf(random.choice([0,random.uniform(0,3),random.uniform(0,40),10**random.uniform(0,3),10**random.uniform(0,40)]))
    ex=mp.mpf(random.choice([0,0,random.uniform(0,2),random.uniform(0,50),lo,lo*random.random(),lo*2]))
    k=random.choice([1,2,r-2,(r-2)//2])
    lc=lo+ex; lw=lc+mp.log1p(k*mp.exp(-ex))
    E=Emax(lc,lw,Cs,b)
    T=(4*Cs*b/M0)**(b/(1-b)) if b>0 else mp.mpf(1)
    B=Cs*(1.5*r+1)+M0/4*(1+mp.log(r)+lo)+Cs*(1-b)*T*mp.log(r)**(1/(1-b))
    cnt+=1
    q=(B-E)/B
    if q<worst: worst=q; arg=(b,M0,Cs,r,mp.nstr(lo,5),mp.nstr(ex,5),k)
    assert E<=B,(b,M0,Cs,r,lo,ex,k)
print("explicit inequality: no violation in",cnt,"samples; smallest relative slack",mp.nstr(worst,5),"at",arg)
