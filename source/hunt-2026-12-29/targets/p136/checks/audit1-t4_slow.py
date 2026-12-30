# numerical test (high precision finite differences / direct) of (4.6),(4.7): the slow system from Lambda+Z4+P
import numpy as np, mpmath as mp, random
mp.mp.dps=40
random.seed(3)
def test(lam,B,m,eps,beta1=1):
    n=5*m+5
    freqs=[1,3,5,7]+[2*i+2 for i in range(n)]+[m+2*B+1]
    idx={f:i for i,f in enumerate(freqs)}
    def pol(shift,co):
        k={}
        for i,c in enumerate(co):
            if c: k[2*(shift+i)+2]=k.get(2*(shift+i)+2,0)+c
        return k
    cube=[-1,3,-3,1]
    kP={1:-1,3:3,5:-3,7:1}
    kis=[]
    for i in range(5*m-3):
        k=pol(i,[-c for c in cube]); 
        for f,c in pol(i+5,[B*c for c in cube]).items(): k[f]=k.get(f,0)+c
        kis.append(k)
    Ys=[pol(5*m,cube),pol(5*m+1,cube)]
    b=mp.mpf(B)**(-beta1*B*m)
    def z(k,w):
        r=mp.mpc(1)
        for f,c in k.items():
            r*= (mp.conj(w[idx[f]])**c if c>0 else w[idx[f]]**(-c))
        return r
    def Ham(w):
        L=sum(f*f*abs(w[i])**2 for f,i in idx.items()); M=sum(abs(x)**2 for x in w)
        Z4=lam*M**2-lam/2*sum(abs(x)**4 for x in w)
        W=mp.im(z(kP,w))**2*(1+b*sum(mp.re(z(Y,w)**2) for Y in Ys))+sum(mp.im(z(k,w))**2 for k in kis)
        return L,Z4,lam*abs(w[-1])**2*W
    # random actions/angles
    J=[mp.mpf(random.uniform(0.5,1.5)) for _ in freqs]; th=[mp.mpf(random.uniform(0,6)) for _ in freqs]
    w=[mp.sqrt(eps**2*J[i])*mp.expj(-th[i]) for i in range(len(freqs))]
    P=Ham(w)[2]
    dot=lambda k:sum(c*th[idx[f]] for f,c in k.items())
    mk=lambda k:mp.fprod(J[idx[f]]**abs(c) for f,c in k.items())
    g=J[-1]
    W=g*eps**14*mk(kP)*mp.sin(dot(kP))**2*(1+b*eps**16*sum(mk(Y)*mp.cos(2*dot(Y)) for Y in Ys))+g*eps**(16*B+14)*sum(mk(k)*mp.sin(dot(k))**2 for k in kis)
    print(f'lam={lam},B={B},m={m}: P/(lam eps^4) - (4.7) =',mp.nstr(P/(lam*eps**4)-W,5),' W=',mp.nstr(W,8))
test(mp.mpf(1),2,4,mp.mpf('0.7')); test(mp.mpf(-2),2,4,mp.mpf('0.9')); test(mp.mpf('0.3'),3,8,mp.mpf('0.8'))
