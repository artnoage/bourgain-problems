import math, itertools
import numpy as np
# (i) A={1..n}: U is an interval and min kappa^ on A > 31/32 for every n
for n in (1,2,3,5,10,50,1000):
    f=lambda x: np.mean(np.cos(np.arange(1,n+1)*x))
    lo,hi=0.0,math.pi/n
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>31/32: lo=mid
        else: hi=mid
    c=lo*n
    xs=np.linspace(lo*1.0000001,math.pi,20001)
    v=np.array([f(x) for x in xs]).max()
    kmin=min(math.sin(j*c/n)/(j*c/n) for j in range(1,n+1))
    print(n,"c_n=%.5f"%c,"max of the mean outside U: %.5f"%v,"min kappa^ = %.6f > 31/32: %s"%(kmin,kmin>31/32))
# (ii) union bound for the balanced random function, N >= 100 d^-2 log(2/d): 4 N exp(-N (d(1/sqrt2) - 2/N)^2/4) < 1
ok=True
for d in np.linspace(0.001,0.999,999):
    N0=math.ceil(100/d**2*math.log(2/d))
    for N in (N0,2*N0,10*N0,1000*N0):
        t=d/math.sqrt(2)-2/N
        ok&= math.log(4*N)-(N-1)*t*t/4<0
    ok&= N0 < 2*1296/d**2*math.log(72/d)
print("union bound and trivial range:",ok)
# (iii) detecting matrices: brute force for r=0,1,2 (kernel over {-1,0,1})
D=np.array([[1]])
for r in range(3):
    m,c=D.shape
    cnt=sum(1 for z in itertools.product((-1,0,1),repeat=c) if not (D@np.array(z)).any())
    print("m=%d columns=%d = m/2(log2 m+2)=%g, vectors in {-1,0,1}^c with Dz=0: %d"%(m,c,m/2*(math.log2(m)+2),cnt))
    D=np.block([[D,D,np.eye(m,dtype=int)],[D,-D,np.zeros((m,m),dtype=int)]])
print(4/(4-math.log(4)), 2/(2-math.log(2)), 8/(0.5-math.exp(-2))**2, 4*math.sqrt(2)/9, 2*math.sqrt(2)/3)
