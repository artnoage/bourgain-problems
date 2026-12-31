# Lemma 3.1(e) for the genus-2 surface group: b=b'b'' with b'o within the covering radius of the midpoint of [o,bo]
import numpy as np, math
rng=np.random.default_rng(1)
E=np.load('oct.npy'); a=E[:,0]; b=E[:,1]
c=1/np.conj(b)**2; q=a/np.conj(b); p=-np.conj(a)/np.conj(b)
orb=b/np.conj(a)               # g(0) in the unit disc
absc=np.abs(c)
def dist(z,w): # hyperbolic distance in the disc
    x=np.abs((z-w)/(1-np.conj(z)*w)); return 2*np.arctanh(np.minimum(x,1-1e-16))
for tau in [1e-1,1e-2,1e-3,1e-4]:
    S=np.where((absc>=tau/4)&(absc<=4*tau))[0]
    pick=rng.choice(S,min(300,len(S)),replace=False)
    r1=[];r2=[];sep=[];dd=[]
    for i in pick:
        d=2*math.acosh(abs(a[i])); u=b[i]/np.conj(a[i]); u=u/abs(u)
        m=math.tanh(d/4)*u
        # nearest orbit point
        near=np.where((absc>=math.sqrt(absc[i])/60)&(absc<=60*math.sqrt(absc[i])))[0]
        D=dist(orb[near],m); j=near[np.argmin(D)]; dd.append(D.min())
        # b''=b'^{-1} b ; b'^{-1}=(conj a', -b')
        a1,b1=np.conj(a[j]),-b[j]; a2=a1*a[i]+b1*np.conj(b[i]); b2=a1*b[i]+b1*np.conj(a[i])
        c2=1/np.conj(b2)**2; q2=a2/np.conj(b2)
        s=math.sqrt(absc[i]); r1.append(absc[j]/s); r2.append(abs(c2)/s); sep.append(abs(q2-p[j]))
    print('tau=%g: |c_b\'|/sqrt|c_b| in [%.3f,%.3f], |c_b\'\'|/sqrt|c_b| in [%.3f,%.3f], min|q_b\'\'-p_b\'|=%.3f, max dist to midpoint %.3f'%(tau,min(r1),max(r1),min(r2),max(r2),min(sep),max(dd)))
