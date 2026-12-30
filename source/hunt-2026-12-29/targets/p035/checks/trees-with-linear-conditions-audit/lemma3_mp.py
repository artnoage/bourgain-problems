# high precision re-check of Lemma 3 (all parts), mpmath 120 digits, incl. suspicious pairs
import mpmath as mp, random
mp.mp.dps=150
random.seed(3)
C1=mp.mpf('3.4')
def th(t):
    if t<=0: return mp.mpf(1)
    if t>=1: return mp.mpf(0)
    return 1-(10*t**3-15*t**4+6*t**5)
def th1(t):
    if t<=0 or t>=1: return mp.mpf(0)
    return -30*t**2*(1-t)**2
def run(lam,N):
    lam=mp.mpf(lam); a=mp.exp(lam/2); b=mp.exp(3*lam); L=2*mp.exp(2*lam)
    chi=lambda n: mp.mpf(1) if n==0 else th(mp.log(abs(n))/lam-1)
    phi=lambda n: n*chi(n)
    dphi=lambda n: mp.mpf(1) if n==0 else chi(n)+th1(mp.log(abs(n))/lam-1)/lam
    def p(n):
        s=abs(n)
        if s<=a: return mp.mpf(0)
        t=min(s,b)
        P=C1/lam*((t*mp.log(t)-t-lam/2*t)-(-a))
        return P+(C1*mp.mpf(5)/2*(s-b) if s>b else 0)
    def dp(n):
        s=abs(n)
        if s<=a: return mp.mpf(0)
        return mp.sign(n)*C1/lam*(min(mp.log(s),3*lam)-lam/2)
    H=lambda n: n*n/2 if abs(n)<=L else L*abs(n)-L*L/2
    dH=lambda n: max(-L,min(L,n))
    worst=dict(a=mp.mpf(0),b=mp.mpf(0),c=mp.mpf(0),d=mp.mpf(0)); viol=0
    def rnd():
        k=random.randrange(7)
        l={0:lambda:random.uniform(-3,3.6*float(lam)),1:lambda:float(lam)+random.uniform(-2,2),2:lambda:2*float(lam)+random.uniform(-2,2),
           3:lambda:3*float(lam)+random.uniform(-2,2),4:lambda:float(lam)/2+random.uniform(-2,2),5:lambda:random.uniform(float(lam)-1,2*float(lam)+1),6:lambda:None}[k]()
        if l is None: return mp.mpf(0)
        return random.choice([-1,1])*mp.exp(mp.mpf(l))
    for it in range(N):
        y=rnd()
        if random.random()<.5: x=y*mp.exp(mp.mpf(random.uniform(-1.3,1.3)*random.choice([1,.1,.01,1e-4])))*random.choice([1,1,1,-1])
        else: x=rnd()
        Bp=p(x)-p(y)-dp(y)*(x-y); BH=H(x)-H(y)-dH(y)*(x-y)
        la=abs(phi(x)-phi(y)-dphi(y)*(x-y)); dch=abs(chi(x)-chi(y))
        if Bp<-mp.mpf(10)**-60*(1+abs(x)+abs(y)): viol+=1
        if la>0:
            if Bp<=0: viol+=1; print('viol a',x,y); continue
            worst['a']=max(worst['a'],la/Bp)
        near=(x*y>0) and mp.exp(-1)<=abs(x)/abs(y)<=mp.e
        if dch>0 and x!=0:
            if Bp<=0: viol+=1; print('viol bc',x,y); continue
            if near: worst['b']=max(worst['b'],lam*abs(x)*dch**2/Bp)
            else: worst['c']=max(worst['c'],abs(x)*dch/Bp)
        dph=(phi(x)-phi(y))**2
        if dph>0:
            if BH<=0: viol+=1; print('viol d'); continue
            worst['d']=max(worst['d'],dph/BH)
    print('lam',lam,'viol',viol,{k:mp.nstr(v,6) for k,v in worst.items()})
for lam in [4,6,20,50,100,400]:
    run(lam,20000)
