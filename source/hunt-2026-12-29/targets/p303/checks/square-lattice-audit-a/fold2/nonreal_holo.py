"""Fold coins C_0 (A_2 stratum, exact normal form) that have a pair of NON-REAL critical points whose level w_1 is very close to the circle.
Statement tested (Lemma 2.1 with supplement; used in (4.2)): M(z), |z| < 1, continues holomorphically across the circle there: the only singular points of the circle are levels of REAL critical points.
Test: Taylor coefficients a_n of M at z_b = (1-d) z_1 from Cauchy's formula on the circle |z-z_b| = rho = .9 d (inside the disc).  d = 1/4 of the distance of z_1 to the nearest level of a real critical point.
  no singularity at w_1, 1/conj w_1:  |a_n| rho^n ~ (rho/dist(z_b, real levels))^n, i.e. about (.22)^n;     singularity:  ~ (.9)^n/n.
Control: the same at a level of a real critical point.
M(z): exact residue in k_2, trapezoidal rule in k_1 (two sizes, for the error)."""
import sys, numpy as np
from multiprocessing import Pool
from findfold import par, cf, alllevels
import mpmath as mp
def cof(A):
    """adjugate and determinant of an array of 4x4 matrices, shape (4,4,n)"""
    a=A; s=[a[0,i]*a[1,j]-a[0,j]*a[1,i] for i,j in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))]; c=[a[2,i]*a[3,j]-a[2,j]*a[3,i] for i,j in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))]
    s0,s1,s2,s3,s4,s5=s; c0,c1,c2,c3,c4,c5=c
    det=s0*c5-s1*c4+s2*c3+s3*c2-s4*c1+s5*c0
    B=np.empty_like(a)
    B[0,0]=a[1,1]*c5-a[1,2]*c4+a[1,3]*c3; B[0,1]=-a[0,1]*c5+a[0,2]*c4-a[0,3]*c3; B[0,2]=a[3,1]*s5-a[3,2]*s4+a[3,3]*s3; B[0,3]=-a[2,1]*s5+a[2,2]*s4-a[2,3]*s3
    B[1,0]=-a[1,0]*c5+a[1,2]*c2-a[1,3]*c1; B[1,1]=a[0,0]*c5-a[0,2]*c2+a[0,3]*c1; B[1,2]=-a[3,0]*s5+a[3,2]*s2-a[3,3]*s1; B[1,3]=a[2,0]*s5-a[2,2]*s2+a[2,3]*s1
    B[2,0]=a[1,0]*c4-a[1,1]*c2+a[1,3]*c0; B[2,1]=-a[0,0]*c4+a[0,1]*c2-a[0,3]*c0; B[2,2]=a[3,0]*s4-a[3,1]*s2+a[3,3]*s0; B[2,3]=-a[2,0]*s4+a[2,1]*s2-a[2,3]*s0
    B[3,0]=-a[1,0]*c3+a[1,1]*c1-a[1,2]*c0; B[3,1]=a[0,0]*c3-a[0,1]*c1+a[0,2]*c0; B[3,2]=-a[3,0]*s3+a[3,1]*s1-a[3,2]*s0; B[3,3]=a[2,0]*s3-a[2,1]*s1+a[2,2]*s0
    return B,det
om=np.exp(2j*np.pi/3)
def Mz(C,z,n):
    X=np.exp(2j*np.pi*(np.arange(n)+.5)/n); R=[]
    for q in range(3):
        Y=om**q; A=np.empty((4,4,n),complex); d=(X,1/X,np.full(n,Y),np.full(n,1/Y))
        for i in range(4):
            for j in range(4): A[i,j]=(i==j)-z*d[i]*C[i,j]
        R.append(cof(A))
    def co(f):  # Laurent coefficients in Y^-1, Y^0, Y^1 from the values at the cube roots of unity
        return [sum(f[q]*om**(-q*l) for q in range(3))/3 for l in (-1,0,1)]
    e,b,a=co([r[1] for r in R]); E,B,Aa=co([r[0] for r in R])
    sq=np.sqrt(b*b-4*a*e); y1=np.where(abs(b+sq)>abs(b-sq),-2*e/(b+sq),-2*e/(b-sq)); y2=np.where(abs(b+sq)>abs(b-sq),-(b+sq)/(2*a),-(b-sq)/(2*a))
    assert np.all(abs(y1)<1) and np.all(abs(y2)>1)
    I=E/e+(Aa*y1*y1+B*y1+E)/(y1*a*(y1-y2))
    return I.mean(axis=2)
def coefs(C,zb,rho,m=48,n=1<<15):
    V=[];er=0
    for j in range(m):
        z=zb+rho*np.exp(2j*np.pi*j/m); u=Mz(C,z,n)
        if j%12==0: er=max(er,abs(u-Mz(C,z,2*n)).max())
        V.append(u)
    V=np.array(V); F=np.fft.fft(V,axis=0)/m
    return [abs(F[k]).max() for k in range(m//2)],er
def one(seed):
    C=cf(par(seed)); w,lo,hi=alllevels(C); w=np.array([complex(x) for x in w]); Cn=np.array([[complex(C[i,j]) for j in range(4)] for i in range(4)])
    on=w[abs(abs(w)-1)<1e-7]; off=w[abs(abs(w)-1)>=1e-7]
    if len(off)==0: return None
    w1=min(off,key=lambda x:abs(abs(x)-1)); z1=np.exp(.5j*np.angle(w1)); zr=np.exp(.5j*np.angle(on)); zr=np.concatenate([zr,-zr]); D=abs(zr-z1).min(); d=min(D/4,.2); rho=.9*d; zb=(1-d)*z1
    c,er=coefs(Cn,zb,rho); base=rho/abs(zr-zb).min()
    # control: the real level nearest to w_1
    zs=zr[np.argmin(abs(zr-z1))]; oth=zr[abs(zr-zs)>1e-6]; ds=min(d,abs(oth-zs).min()/4); cc,ecc=coefs(Cn,(1-ds)*zs,.9*ds)
    return seed,len(on),abs(abs(w1)-1),D,d,base,c,er,cc
if __name__=="__main__":
    seeds=[int(s) for s in sys.argv[1:]]
    with Pool(4) as P:
        for r in P.imap(one,seeds):
            if r is None: continue
            s,no,h,D,d,base,c,er,cc=r; ex=lambda v:" ".join("%.1e"%v[k] for k in (1,4,8,12,16,20))
            print("seed %d r=%d | |w_1|-1 = %.2e, distance of z_1 to the real levels %.3f, d=%.4f (ratio of the pair's distance from the circle to d: %.1e); expected rate %.3f; error of M %.0e"%(s,no-1,h,D,d,h/2/d,base,er)); print("    |a_n|rho^n, n=1,4,8,12,16,20 at the NON-REAL level:",ex(c)," control, REAL level:",ex(cc),flush=True)
