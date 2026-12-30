# (3.7) in high precision: sup_n |psi(n)| e^{5|n|} kappa^2 for lam=400, resonances 2x = k w + delta
import mpmath as mp, random
mp.mp.dps=60
w=(mp.sqrt(5)-1)/2
def dist(y): return abs(y-mp.nint(y))
def kap(x,K=60): return min(dist(2*x-k*w)*(1+abs(k))**mp.mpf('1.01') for k in range(-K,K+1))
random.seed(3)
L=12; lam=mp.mpf(400)
best=0; bs=0
for k in range(-9,10):
    for q in (1,3,6,10,15,22):
        x=(k*w)/2+random.choice([0,mp.mpf(1)/2])+mp.mpf(10)**(-q)*random.choice([-1,1])*mp.mpf(random.uniform(0.5,2))
        A=mp.zeros(2*L+1)
        for i in range(2*L+1):
            A[i,i]=mp.cos(2*mp.pi*(x+(i-L)*w))
            if i<2*L: A[i,i+1]=A[i+1,i]=1/lam
        E,Q=mp.eigsy(A)
        kp=kap(x)
        # the eigenfunction of x: the one continuing from a=0; by N(E(x))=1-2||x|| order: ||x|| versus ||x+a w||, a = resonance partner
        # order of E(x+aw) is reverse to order of ||x+aw||
        order=sorted(range(-L,L+1),key=lambda a:-dist(x+a*w))
        j=order.index(0)
        amp=max(abs(Q[n+L,j])*mp.e**(5*abs(n)) for n in range(-L,L+1))
        sl=abs(sum(Q[n+L,j]**2*(-2*mp.pi*mp.sin(2*mp.pi*(x+n*w))) for n in range(-L,L+1)))
        best=max(best,amp*kp**2); bs=max(bs,mp.log(sl)/mp.log(kp))
        if q in (3,22) and k%3==0: print(k,q,'kappa',mp.nstr(kp,3),'amp',mp.nstr(amp,3),'amp*kappa^2',mp.nstr(amp*kp**2,3),'slope',mp.nstr(sl,3))
print('max amp kappa^2',mp.nstr(best,5),' max log slope/log kappa',mp.nstr(bs,5))
