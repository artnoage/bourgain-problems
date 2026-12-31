# log-scale sanity check (high precision, real size of the parameters) of (D.13),(D.14),(5.4),(5.6),(4.10)=Lemma 5.3,(D.15),(6.11)ff
# all quantities are base-2 logarithms.  Evidence only (random samples), the proofs are by hand.
from mpmath import mp, mpf, log, exp, floor, ceil
import random
mp.dps=340
random.seed(7)
exec(open('lemmaD1.py').read().split("def test(")[0].split("mp.dps=420")[1])   # classes Lin, Pow, Jump, constants
eps=mpf(10)**-5; g=mpf(10)**-4
def lg(x): return log(x)/L2
def check(F,m0,frac,trials=4000,nmax=3500):
    m0=mpf(floor(m0)); lA=-(mpf(99)/100*m0+3)+frac
    ms=[m0]
    for _ in range(nmax+1): ms.append(ceil((1+mu)*ms[-1]))
    viol={}; marg={}
    def ck(name,lhs,rhs):     # lhs<=rhs
        d=(rhs-lhs)
        marg[name]=min(marg.get(name,mpf('inf')),d/m0)
        if d<0: viol[name]=viol.get(name,0)+1
    lab=lambda x: lA-F.L(x*L2)/L2            # log2 abar_j, x=log2 j
    def ls(x):                               # log2 s_j within (G1), often extreme
        lo=eps*lA-mpf('1.1')*x; hi=-eps*lA+mpf('0.1')*x
        r=random.random()
        return lo if r<.35 else hi if r<.7 else lo+(hi-lo)*mpf(random.random())
    for _ in range(trials):
        n=random.choice([0,1,2,3,random.randint(0,60),random.randint(0,800),random.randint(0,nmax)])
        m=ms[n]; m1=ms[n+1]; Y=3*m/q; Y1=3*m1/q; Mn=F.C*(1+Y*L2)**F.al
        un=lambda x: max(-mpf('1.01')*m-q*x,-mpf('1.6')*m)
        lcl=lambda x: -(mpf('1.01')+g)*m-q*x
        G=lambda y: F.inv(y*L2)/L2
        # modes: random scale between 1 and Y_n, with emphasis on the critical zones
        def mode():
            r=random.random()
            if r<.1: return mpf(0)
            if r<.4: x=G(mpf(random.uniform(0,1.1))*m)       # near the active/close zone
            else: x=Y*mpf(random.random())**random.choice([1,2,8])
            return min(x,Y)
        x=mode(); xp=mode(); s1=ls(x); s2=ls(xp)
        a=lab(x)+s1; ap=lab(xp)+s2
        ab=lab(x)
        if ab>=-mpf('0.99')*m: ck('D13a',-mpf('0.99002')*m,a)
        if ab>=-mpf('0.995')*m: ck('D13b',-mpf('0.99502')*m,a); ck('D13b_j',x,m/M0)
        z=min(x*(1+mu),Y1); az=lab(z)+ls(z)
        if lab(z)<-mpf('0.99')*m: ck('D13c',az,-mpf('0.98999')*m)
        ck('D13d',a,-mpf('0.98999')*m0)
        close=a>=lcl(x); closep=ap>=lcl(xp)
        if close: ck('5.4',x,Y/16); ck('5.4q',q*x,2*mpf(10)**-7*m)
        i=Y+mpf(random.random())*(Y+5); ck('5.6',lab(i)+ls(i)-(-mpf('0.1')*m-q/2*i),-M0/2*i)
        # (4.10)
        def R(x,a,cl): return mpf(0) if cl else a-lg(100)-un(x)
        r=max(mpf(1),x-xp)+ (mpf(0) if random.random()<.7 else mpf(random.random())*5)     # log2 r>=1, j'>=j/r
        CL=-2*eps*lA+2*Y+2*g*m
        ck('4.10',R(xp,ap,closep),CL+Mn*r+R(x,a,close))
        ck('C_L',CL,(2*g+3*eps)*m)
        # (D.15): h in S_n, l=x in Lambda_n
        h=Y+mpf(10)**-300+mpf(random.random())**4*3*Y; ah=lab(h)+ls(h)-lg(100)
        ul=(-(mpf('1.01')+2*g)*m-q*x) if close else a-lg(100)
        ck('D15a',ah+2*h,-2*eps*lA+4*Y+ul); ck('D15b',ah+2*h,-2*eps*lA+4*Y-mpf('1.6')*m); ck('D15c',ah,-mpf('1.01')*m)
        # Lemma 6.5
        if m>=mpf('2.1')*m0:
            y=mpf('0.99')*m+lA; aa=G(y)*(1+mpf(10)**-60) if random.random()<.5 else G(y)+mpf(random.random())*(Y-G(y))
            aa=min(aa,Y); la=lab(aa)
            if la<-mpf('0.99')*m:
                kz=-1-4*aa
                ck('neg1',-eps*lA+3*aa+la, -mpf('0.0099')*m0+(2+2*eps)*lA+kz)
                ck('6.5 a^M0',M0*aa,-la); ck('6.11',la-lA,-mpf('1.08')*m0)
                l=aa+mpf(random.random())*(3*Y)
                ck('I_l',lab(l)+ls(l),-eps*lA+mpf('0.1')*aa+la)
            ck('6.5 chi',1-(1-mu/8)*m1+mpf('0.0001')*m0,(2+2*eps)*lA-1-4*Y)
    return viol,{k:mp.nstr(v,3) for k,v in marg.items()}
fams=[(Lin(M0),mpf(10)**31),(Pow('0.5'),mpf(10)**60),(Pow('0.9'),mpf(10)**220),(Pow('0.9',100),mpf(10)**240)]
m0=mpf(10)**240
for t0f in ('1e-20','0.01','0.5','1','3','100'):
    t0=mpf(t0f)*mpf('0.01')*m0/M0; fams.append((Jump('0.9',1,t0,t0*2),m0))
for F,m in fams:
    for fr in (mpf(0),mpf('0.999')):
        v,mg=check(F,m,fr)
        print(F.name,'| violations:',v)
    print('    margins/m0:',mg)
