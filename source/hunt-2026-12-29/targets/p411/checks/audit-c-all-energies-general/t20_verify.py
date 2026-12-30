# Independent check: hidden case <=> L(e,y)=L(e,-y) for complex e in the domain and large y.
# omega=p/q rational: L(e,y) = (1/q) int log rho(A_q(x+iy)) dx  (plain transfer matrices, extended precision).
import numpy as np, sys
def vfun(c,b,z):
    s=np.zeros_like(z)
    for k in range(1,len(c)+1):
        if c[k-1]!=0 or b[k-1]!=0:
            E=np.exp(2j*np.longdouble(np.pi)*0+2j*PI*k*z); s=s+c[k-1]*(E+1/E)+b[k-1]*(E-1/E)/1j
    return s
PI=np.longdouble('3.14159265358979323846264338327950288')
def L(c,b,p,q,e,y,Nx=64):
    x=np.arange(Nx,dtype=np.longdouble)/(Nx*q); z=x+1j*np.longdouble(y)
    one=np.ones(Nx,np.clongdouble); a11,a12,a21,a22=one.copy(),0*one,0*one,one.copy(); lg=np.zeros(Nx,np.longdouble)
    for j in range(q):
        t=e-vfun(c,b,z+np.longdouble((j*p)%q)/q)
        a11,a12,a21,a22=t*a11-a21,t*a12-a22,a11,a12
        s=np.maximum(np.maximum(abs(a11),abs(a12)),np.maximum(abs(a21),abs(a22))); a11,a12,a21,a22=a11/s,a12/s,a21/s,a22/s; lg+=np.log(s)
    tr=a11+a22; det=a11*a22-a12*a21; r=np.sqrt(tr*tr/4-det); rho=np.maximum(abs(tr/2+r),abs(tr/2-r))
    return (lg+np.log(rho)).mean()/q
if __name__=='__main__':
    f=np.load(sys.argv[1]); c=f['c'].astype(np.longdouble); b=f['b'].astype(np.longdouble); y=float(sys.argv[2]); kmax=int(sys.argv[3])
    b=np.where(np.arange(1,len(b)+1)<=kmax,b,0)
    b3=b.copy(); b3[4]=0
    for e in (0.7+0.8j,2.0+0.7j,3.5+0.6j,4.5+0.5j,5.3+0.2j,-3.0+0.7j):
        for Nx in (48,64):
            r=[]
            for bb in (b,2*b,b3,0*b):
                r.append(L(c,bb,3,100,np.clongdouble(e),y,Nx)-L(c,bb,3,100,np.clongdouble(e),-y,Nx))
            print(f'e={e} y={y} Nx={Nx}: L(e,y)-2 pi y-log 2={float(L(c,b,3,100,np.clongdouble(e),y,Nx)-2*PI*y-np.log(np.longdouble(2))):.6f}; L(e,y)-L(e,-y): solution b {float(r[0]):.2e}; 2b {float(r[1]):.2e}; b_5 removed {float(r[2]):.2e}; b=0 {float(r[3]):.2e}')
