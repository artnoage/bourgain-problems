# Crossing of the two classes for a potential WITHOUT reflection symmetry: v(x)=2*lam*cos(2 pi x)+2*beta*sin(4 pi x).
# (1) find phases x with E_b(x)=E_j(x+n1*omega) and opposite slopes, (2) minimise the gap over real t in high precision,
# (3) find the complex zeros of D(t)=(lambda1-lambda2)^2, (4) winding number of D around the zero, (5) compare with L(e1).
import gmpy2, numpy as np, math, sys
from gmpy2 import mpfr, mpc
PREC=1100
gmpy2.get_context().precision=PREC
PI=gmpy2.const_pi()
def om_of(name):
    return {'golden':(gmpy2.sqrt(mpfr(5))-1)/2,'cubic':gmpy2.root(mpfr(2),3)-1}[name]
class Model:
    def __init__(s,lam,beta,name): s.lam=lam; s.beta=mpfr(repr(beta)); s.om=om_of(name); s.omf=float(s.om); s.bf=beta
    def vf(s,x): return 2*s.lam*np.cos(2*np.pi*x)+2*s.bf*np.sin(4*np.pi*x)
    def v(s,x): return 2*s.lam*gmpy2.cos(2*PI*x)+2*s.beta*gmpy2.sin(4*PI*x)
def eloc(m,x,r=7):
    n=np.arange(-r,r+1); H=np.diag(m.vf(x+n*m.omf))+np.diag(np.ones(2*r),1)+np.diag(np.ones(2*r),-1)
    w,U=np.linalg.eigh(H); k=np.argmax(np.abs(U[r,:])); a=abs(U[r,k]); return w[k],a,U[:,k]
def find_crossings(m,n1,ngrid=4000,r=7):
    xs=(np.arange(ngrid)+0.5)/ngrid; E=[];A=[]
    f=[];
    for x in xs:
        e1,a1,_=eloc(m,x,r); e2,a2,_=eloc(m,x+n1*m.omf,r); f.append((e1-e2,min(a1,a2),e1,e2))
    out=[]
    for i in range(ngrid-1):
        if f[i][0]*f[i+1][0]<0 and min(f[i][1],f[i+1][1])>0.8 and abs(f[i][0]-f[i+1][0])<0.05:
            s1=(f[i+1][2]-f[i][2])*ngrid; s2=(f[i+1][3]-f[i][3])*ngrid
            if s1*s2<0: out.append((xs[i],xs[i+1],s1,s2))
    return out
def refine(m,n1,a,b,r=7):
    g=lambda x: eloc(m,x,r)[0]-eloc(m,x+n1*m.omf,r)[0]
    fa=g(a)
    for _ in range(60):
        c=0.5*(a+b); fc=g(c)
        if fa*fc<=0: b=c
        else: a=c; fa=fc
    return 0.5*(a+b)
def tri_solve(diag,sig,rhs):
    n=len(diag); c=[None]*n; d=[None]*n; p=diag[0]-sig; c[0]=1/p; d[0]=rhs[0]/p
    for i in range(1,n):
        p=diag[i]-sig-c[i-1]; c[i]=1/p; d[i]=(rhs[i]-d[i-1])/p
    y=[None]*n; y[-1]=d[-1]
    for i in range(n-2,-1,-1): y[i]=d[i]-c[i]*y[i+1]
    return y
def pair(m,n1,x,e1,ub,uj,R,r=7,it=14):
    """s=lambda1+lambda2, p=lambda1*lambda2 for the two eigenvalues near e1 of the box [-R,n1+R]  (or n1<0: [n1-R,R])"""
    lo,hi=(-R,n1+R) if n1>0 else (n1-R,R)
    diag=[m.v(x+n*m.om) for n in range(lo,hi+1)]
    N=len(diag)
    Y=[[mpfr(0)]*N,[mpfr(0)]*N]
    for j in range(-r,r+1):
        Y[0][j-lo]=mpfr(float(ub[j+r])); Y[1][n1+j-lo]=mpfr(float(uj[j+r]))
    sig=mpfr(e1)+mpfr(10)**(-9)
    sold=None
    for k in range(it):
        Y=[tri_solve(diag,sig,Y[0]),tri_solve(diag,sig,Y[1])]
        # bilinear Gram matrix and H
        def dot(a,b): return sum(a[i]*b[i] for i in range(N))
        def ap(a): return [diag[i]*a[i]+(a[i-1] if i>0 else 0)+(a[i+1] if i<N-1 else 0) for i in range(N)]
        n0=gmpy2.sqrt(dot(Y[0],Y[0])); Y[0]=[a/n0 for a in Y[0]]
        c=dot(Y[0],Y[1]); Y[1]=[Y[1][i]-c*Y[0][i] for i in range(N)]
        n2=gmpy2.sqrt(dot(Y[1],Y[1])); Y[1]=[a/n2 for a in Y[1]]
        A0=ap(Y[0]); A1=ap(Y[1])
        h11=dot(Y[0],A0); h12=dot(Y[0],A1); h22=dot(Y[1],A1)
        s=h11+h22; D=(h11-h22)**2+4*h12**2
        if sold is not None and abs(D-sold[1])<mpfr(2)**(-PREC+90) and abs(s-sold[0])<mpfr(2)**(-PREC+90): break
        sold=(s,D)
    return s,D
def lyap(m,e,N=2000000,x0=0.1234):
    a,b=1.0,0.0; S=0.0; om=m.omf
    # vectorised over blocks is not possible for a product; use plain loop with 40 phases in parallel instead
    K=200; NN=N//K; xs=(np.arange(K)+0.37)/K; a=np.ones(K); b=np.zeros(K); S=np.zeros(K)
    for n in range(NN):
        a,b=(e-m.vf(xs+n*om))*a-b,a
        if n%20==19:
            nr=np.hypot(a,b); S+=np.log(nr); a/=nr; b/=nr
    nr=np.hypot(a,b); S+=np.log(nr)
    return S.mean()/NN
def lyap_y(m,e,y,NN=20000,K=100):
    om=m.omf; xs=(np.arange(K)+0.37)/K+1j*y; a=np.ones(K,complex); b=np.zeros(K,complex); S=np.zeros(K)
    f=lambda x:2*m.lam*np.cos(2*np.pi*x)+2*m.bf*np.sin(4*np.pi*x)
    for n in range(NN):
        a,b=(e-f(xs+n*om))*a-b,a
        if n%10==9:
            nr=np.sqrt(abs(a)**2+abs(b)**2); S+=np.log(nr); a/=nr; b/=nr
    nr=np.sqrt(abs(a)**2+abs(b)**2); S+=np.log(nr)
    return S.mean()/NN
if __name__=='__main__':
    for lam,beta,name in ((2,0.15,'cubic'),(3,0.3,'cubic'),(3,0.3,'golden')):
        m=Model(lam,beta,name)
        print('v=2*%g*cos(2pi x)+2*%g*sin(4pi x), omega=%s'%(lam,beta,name))
        for n1 in (12,-17,23,-31,40,60,-85,120):
            cr=find_crossings(m,n1)
            if not cr: print('  n1',n1,'no crossing found'); continue
            # take the crossing with the largest |slope difference|
            cr.sort(key=lambda c:-abs(c[2]-c[3])); a,b,s1,s2=cr[min(1,len(cr)-1)]
            x1=refine(m,n1,a,b); e1,_,ub=eloc(m,x1); e2,_,uj=eloc(m,x1+n1*m.omf)
            R=45
            # minimise D over real t by parabolas
            t=mpfr(x1); h=mpfr(10)**(-5)
            for k in range(60):
                sL,DL=pair(m,n1,t-h,e1,ub,uj,R); s0,D0=pair(m,n1,t,e1,ub,uj,R); sR,DR=pair(m,n1,t+h,e1,ub,uj,R)
                A2=(DL-2*D0+DR)/(2*h*h); A1=(DR-DL)/(2*h); dt=-A1/(2*A2); t=t+dt
                hn=max(abs(dt)*mpfr('1e-1'),h*mpfr('1e-8'))
                Dm=pair(m,n1,t,e1,ub,uj,R)[1]
                if abs(dt)<gmpy2.sqrt(Dm/A2)*mpfr('1e-6') and h<gmpy2.sqrt(Dm/A2): break
                h=max(hn,gmpy2.sqrt(abs(Dm/A2))*mpfr('1e-2'))
            smin,Dmin=pair(m,n1,t,e1,ub,uj,R); gap=gmpy2.sqrt(Dmin); slope=gmpy2.sqrt(A2)
            # complex zero of D
            z=mpc(t,gap/slope); dz=mpc(gap/slope*mpfr('1e-3'),0)
            for k in range(40):
                f0=pair(m,n1,z,e1,ub,uj,R)[1]; f1=pair(m,n1,z+dz,e1,ub,uj,R)[1]; st=-f0*dz/(f1-f0); z=z+st
                if abs(st)<abs(z.imag)*mpfr('1e-30'): break
                dz=st*mpfr('1e-3') if abs(st)>0 else dz
            # winding number of D on |t-zeta|=Im(zeta)/2 ; and smallness of |D| on it
            K=24; prev=None; tot=mpfr(0); mn=None
            for j in range(K+1):
                w=z+z.imag/2*mpc(gmpy2.cos(2*PI*j/K),gmpy2.sin(2*PI*j/K)); Dv=pair(m,n1,w,e1,ub,uj,R)[1]
                if prev is not None: tot+=gmpy2.phase(Dv/prev)
                prev=Dv; mn=abs(Dv) if mn is None else min(mn,abs(Dv))
            ev=float(smin/2); L=lyap(m,ev)
            y=0.01; acc=(lyap_y(m,ev,2*y)-lyap_y(m,ev,y))/(2*np.pi*y)
            lg=-float(gmpy2.log(gap))
            print('  n1=%4d e1=%+.6f slopes %.2f %.2f  L(e1)=%.5f acc=%.3f  -log gap=%9.4f  minus L|n1|=%7.4f | Im zeta/(gap/|a_b-a_j|)=%.8f winding=%.6f min|D| on circle/(gap^2)=%.3f'%(n1,ev,s1,s2,L,acc,lg,lg-L*abs(n1),float(z.imag/(gap/slope)),float(tot/(2*PI)),float(mn/Dmin)))
            sys.stdout.flush()
