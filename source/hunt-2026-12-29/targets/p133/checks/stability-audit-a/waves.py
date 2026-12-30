# double precision distorted waves theta_sigma=(p,q) on a grid, by the same Frobenius series, vectorised in k
import numpy as np
def series(alpha,k,a0,b0,nmax=110):
    alpha=np.asarray(alpha,dtype=complex); k=np.asarray(k,dtype=float); mu2=k*k+2
    a=np.zeros((nmax+1,len(k)),complex); b=np.zeros_like(a); a[0]=a0; b[0]=b0
    for n in range(1,nmax+1):
        be=alpha+n; b1=be-1; b2=be-2
        ra=(2*b1*b1+b1)*16*a[n-1]-4*(9*a[n-1]+6*b[n-1]); rb=(2*b1*b1+b1)*16*b[n-1]-4*(6*a[n-1]+9*b[n-1])
        if n>=2:
            ra+=-16*(b2*b2+b2)*a[n-2]+4*(9*a[n-2]+6*b[n-2]); rb+=-16*(b2*b2+b2)*b[n-2]+4*(6*a[n-2]+9*b[n-2])
        a[n]=ra/(16*be*be+k*k); b[n]=rb/(16*be*be-mu2)
    return a,b
def evalall(alpha,a,b,k,y):
    # returns arrays [len(y),len(k)] f1,f2,f1',f2'
    y=np.asarray(y,float); x=(1-np.tanh(2*y))/2
    x=np.where(y>6,np.exp(-4*y)/(1+np.exp(-4*y)),x)
    lx=-np.log1p(np.exp(4*y)); lx=np.where(y>8,-4*y-np.exp(-4*y),lx)
    nmax=a.shape[0]-1
    Pa=np.zeros((len(y),len(k)),complex);Pb=Pa.copy();Da=Pa.copy();Db=Pa.copy()
    X=x[:,None]
    for n in range(nmax,-1,-1):
        Pa=Pa*X+a[n];Pb=Pb*X+b[n];Da=Da*X+(alpha+n)*a[n];Db=Db*X+(alpha+n)*b[n]
    pre=np.exp(lx[:,None]*alpha[None,:]); fac=-4*(1-X)
    return pre*Pa,pre*Pb,pre*fac*Da,pre*fac*Db
def waves(k,y,nmax=110):
    """k>0 increasing starting near 0; y>=0 grid. returns dict sigma-> (p,q,p',q',delta)"""
    k=np.asarray(k,float); mu=np.sqrt(k*k+2)
    al1=-1j*k/4; al3=mu/4+0j
    s1=series(al1,k,1,0,nmax); s3=series(al3,k,0,1,nmax)
    y=np.asarray(y,float); y0=np.array([0.0])
    f10=[u[0] for u in evalall(al1,*s1,k,y0)]; f30=[u[0].real for u in evalall(al3,*s3,k,y0)]
    f1=evalall(al1,*s1,k,y); f3=[u.real for u in evalall(al3,*s3,k,y)]
    res={}
    for sg,(i,j) in {'+':(2,3),'-':(0,1)}.items():
        A1=(f10[i],f10[j]);A3=(f30[i],f30[j])
        D=A1[0]*A3[1]-A1[1]*A3[0]
        d=-np.angle(D); d=np.unwrap(2*d)/2
        d-=np.pi*np.round(d[0]/np.pi)
        detc=A1[0]*np.conj(A1[1])-A1[1]*np.conj(A1[0])
        c=(np.exp(-1j*d)*detc/(2j*D))
        assert np.max(np.abs(c.imag))<1e-9*(1+np.max(np.abs(c))),np.max(np.abs(c.imag))
        c=c.real; e=np.exp(1j*d)
        p=(e*f1[0]).imag+c*f3[0]; q=(e*f1[1]).imag+c*f3[1]
        dp=(e*f1[2]).imag+c*f3[2]; dq=(e*f1[3]).imag+c*f3[3]
        res[sg]=(p,q,dp,dq,d,c)
    return res
