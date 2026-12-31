# Lemma 4.3 of the paper, d=2, N(x)=x_1^3/|x|^2: smallest eigenvalue of the Levi form of u at random points with y != 0.
# All derivatives are exact (sympy). The cut-off is a C^2 step in kappa^2. Illustration, no proof.
import numpy as np, sympy as sp
x1,x2,y1,y2,p,q=V=sp.symbols('x1 x2 y1 y2 p q',real=True)
n2=x1**2+x2**2+y1**2+y2**2; ny=sp.sqrt(y1**2+y2**2)
z1=x1+sp.I*y1; z2=x2+sp.I*y2; zz=sp.expand(z1**2+z2**2); re,im=[sp.expand(t) for t in zz.as_real_imag()]
a3=sp.expand(z1**3*(re-sp.I*im)); r3,i3=[sp.expand(t) for t in a3.as_real_imag()]; mod2=re**2+im**2
ReN,ImN=r3/mod2,i3/mod2
k2=mod2/n2**2; s=(k2-sp.Rational(1,16))/(sp.Rational(1,4)-sp.Rational(1,16)); S=6*s**5-15*s**4+10*s**3
g=p*ReN-q*ImN
funs={'g':g,'chig':S*g,'v':-(x1*y2-x2*y1)**2/(ny*n2),'y':ny,'z':sp.sqrt(n2)*(1+sp.exp(p**2+q**2))}
def levi(f):
    X=[x1,x2,p]; Y=[y1,y2,q]
    M=sp.Matrix(3,3,lambda i,j:(sp.diff(f,X[i],X[j])+sp.diff(f,Y[i],Y[j])+sp.I*(sp.diff(f,X[i],Y[j])-sp.diff(f,Y[i],X[j])))/4)
    F=sp.lambdify(V,list(M),'numpy',cse=True)
    return lambda Z: np.stack([np.broadcast_to(np.asarray(c,dtype=complex),(len(Z),)) for c in F(*Z.T)],-1).reshape(len(Z),3,3)
Lf={k:levi(f) for k,f in funs.items()}
rng=np.random.default_rng(5); M=400000
Z=rng.normal(size=(M,6)); Z[:,2:4]*=(10**rng.uniform(-2.5,0.5,size=M))[:,None]
Z[:,0:4]/=np.sqrt((Z[:,0:4]**2).sum(1))[:,None]
r=2*np.sqrt(rng.uniform(size=M)); t=rng.uniform(0,2*np.pi,size=M); Z[:,4]=r*np.cos(t); Z[:,5]=r*np.sin(t)
kap2=sp.lambdify(V,k2,'numpy')(*Z.T)
A=np.where((kap2>1/4)[:,None,None],Lf['g'](Z),np.where((kap2>1/16)[:,None,None],Lf['chig'](Z),0)); Lv,Ly,Lz=Lf['v'](Z),Lf['y'](Z),Lf['z'](Z)
nyv=np.sqrt((Z[:,2:4]**2).sum(1)); nn=Z[:,2:4]/nyv[:,None]
Lyf=np.zeros_like(Ly); Lyf[:,:2,:2]=(np.eye(2)-nn[:,:,None]*nn[:,None,:])/(4*nyv[:,None,None]); print('formula (ii): deviation %.1e'%(np.abs(Ly-Lyf).max((1,2))*nyv).max())
R=np.abs(Z[:,0]*nn[:,1]-Z[:,1]*nn[:,0]); al=np.einsum('ni,nij,nj->n',nn,Lv[:,:2,:2],nn).real
print('formula (iv): deviation %.1e'%np.abs(al-2*nyv*R**4).max())
print('Levi form of g where kappa>1/2: largest entry %.1e (pluriharmonic)'%np.abs(A[kap2>1/4]).max())
D=np.abs(Lv).max((1,2))*nyv; print('|y| * Levi(v): max %.2f;  mixed terms n,a\' : max %.2f'%(D.max(),np.abs(np.einsum('ni,nij->nj',nn,Lv[:,:2,:2])).max()))
for dl in (0.5,0.1):
    for C1,C2 in ((0,0),(0,1e9),(100,1e5),(1000,1e7),(10000,1e9)):
        e=np.linalg.eigvalsh(A+C1*Lv+C2*Ly+dl*Lz)[:,0]
        print('delta',dl,'C1 %g C2 %g'%(C1,C2),'min eigenvalue %.5f'%e.min(),'share of negative values: %.5f'%(e<0).mean())
