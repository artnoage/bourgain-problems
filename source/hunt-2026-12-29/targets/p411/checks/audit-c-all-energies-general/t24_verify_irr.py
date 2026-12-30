# Independent check for irrational omega: L(e,y) from (I_{2n}-I_n)/n, I_n = int log||M_n(x+iy,e)|| dx, extended precision, plain products.
import numpy as np, sys
from t20_verify import vfun, PI
def I(c,b,om,e,y,n,Nx):
    x=np.arange(Nx,dtype=np.longdouble)/Nx; z=x+1j*np.longdouble(y)
    one=np.ones(Nx,np.clongdouble); a11,a12,a21,a22=one.copy(),0*one,0*one,one.copy(); lg=np.zeros(Nx,np.longdouble); out={}
    for j in range(2*n):
        t=e-vfun(c,b,z+np.longdouble(j)*om)
        a11,a12,a21,a22=t*a11-a21,t*a12-a22,a11,a12
        s=np.sqrt(abs(a11)**2+abs(a12)**2+abs(a21)**2+abs(a22)**2); a11,a12,a21,a22=a11/s,a12/s,a21/s,a22/s; lg+=np.log(s)
        if j+1 in (n,2*n): out[j+1]=lg.mean()
    return (out[2*n]-out[n])/n
f=np.load(sys.argv[1]); c=f['c'].astype(np.longdouble); b=f['b'].astype(np.longdouble); om=np.longdouble(float(f['om'])); y=float(sys.argv[2]); kmax=int(sys.argv[3])
print('c_1,c_3 =',c[0],c[2],' b_1,b_3,b_5,b_7,b_9 =',[float(t) for t in b[:9:2]])
b=np.where(np.arange(1,len(b)+1)<=kmax,b,0); b5=b.copy(); b5[4]=0; b1=np.zeros_like(b); b1[4]=b[4]
for e in (0.5+0.6j,2.0+0.6j,3.5+0.5j,4.8+0.3j,5.4+0.1j,-3.0+0.6j):
    r=[]
    for bb in (b,2*b,b5,b1):
        r.append(I(c,bb,om,np.clongdouble(e),y,40,768)-I(c,bb,om,np.clongdouble(e),-y,40,768))
    l=I(c,b,om,np.clongdouble(e),y,40,768)-2*PI*y-np.log(np.longdouble(2))
    print(f'e={e}: l(e)-log2={float(l):+.5f}  L(e,y)-L(e,-y): solution {float(r[0]):+.1e} | 2b {float(r[1]):+.1e} | b_5:=0 {float(r[2]):+.1e} | only b_5 {float(r[3]):+.1e}')
