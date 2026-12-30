"""Repeat nonreal_on.py for the coins where the rate found was larger than expected (contour very close to the circle, so 2^15 points in k_1 are too few): 2^17 and 2^19 points, error taken over all 48 points of the contour."""
import sys
from nonreal_on import *
from nonreal_holo import Mz
def coefs2(C,zb,rho,n,m=48):
    V=[];er=0
    for j in range(m):
        z=zb+rho*np.exp(2j*np.pi*j/m); u=Mz(C,z,n); er=max(er,abs(u-Mz(C,z,n//4)).max()); V.append(u)
    F=np.fft.fft(np.array(V),axis=0)/m
    return [abs(F[k]).max() for k in range(m//2)],er
def two(a):
    seed,key=a; q,C,y,t=tune(seed,key)
    w,lo,hi=alllevels(C); w=np.array([complex(x) for x in w]); w1=complex(mp.expj(2*y[2])); z1=complex(mp.expj(y[2]))
    on=np.array([x for x in w if abs(abs(x)-1)<1e-7 and abs(x-w1)>=1e-6]); zr=np.exp(.5j*np.angle(on)); zr=np.concatenate([zr,-zr]); D=abs(zr-z1).min(); d=min(D/4,.2)
    Cn=np.array([[complex(C[i,j]) for j in range(4)] for i in range(4)]); out=[]
    for n in NS:
        c,er=coefs2(Cn,(1-d)*z1,.9*d,n); out.append((n,(c[12]/c[4])**(1/8),er,[c[j] for j in (1,4,8,12,16)]))
    return seed,key,D,.9*d/abs(zr-(1-d)*z1).min(),out
NS=(1<<17,1<<19)
if __name__=="__main__":
    if len(sys.argv)>1: NS=(1<<17,1<<18)
    L=[(3215,"T00"),(3812,"x1"),(3812,"T00"),(3635,"T00")]
    if len(sys.argv)>1: L=[(3530,"T00"),(4029,"x1"),(4165,"x1"),(3715,"x1"),(4181,"T00")]
    with Pool(4) as P:
        for s,k,D,b,o in P.imap(two,L,chunksize=1):
            print("seed %d %s dist %.4f rate expected %.3f"%(s,k,D,b))
            for n,r,er,c in o: print("    2^%d points: rate found %.3f, |M_n-M_{n/4}| on the whole contour <= %.0e, |a_n|rho^n for n = 1,4,8,12,16: %s"%(np.log2(n),r,er," ".join("%.1e"%x for x in c)),flush=True)
    print("done")
