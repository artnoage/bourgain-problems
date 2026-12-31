# Numerical test of the Claim in Lemma 1.1(b) for N(x)=x1^3/(x1^2+x2^2), d=2, with the recipe of the text.
import numpy as np, sympy as sp
rng=np.random.default_rng(1)
# symbolic G = chi * N, chi = S(q^2), S = C^infty-like smoothstep (C^3 polynomial of degree 7 is enough for second derivatives)
z1,z2,b1,b2=sp.symbols('z1 z2 b1 b2')      # b = conj z (treated as independent)
u=sp.symbols('u')
n2=z1*b1+z2*b2
zz=z1**2+z2**2; zzb=b1**2+b2**2
q2=zz*zzb/n2**2
tt=(u-sp.Rational(1,16))/(sp.Rational(1,4)-sp.Rational(1,16))
S=35*tt**4-84*tt**5+70*tt**6-20*tt**7
N=z1**3/zz
G=S.subs(u,q2)*N
Z=[z1,z2]; B=[b1,b2]
dG=[sp.diff(G,Z[j]) for j in range(2)]
dbG=[sp.diff(G,B[j]) for j in range(2)]
LG=[[sp.diff(dG[j],B[k]) for k in range(2)] for j in range(2)]
f_dbG=sp.lambdify((z1,z2,b1,b2),dbG,'numpy',cse=True)
f_LG=sp.lambdify((z1,z2,b1,b2),LG,'numpy',cse=True)
f_G=sp.lambdify((z1,z2,b1,b2),G,'numpy',cse=True)
def chiN(z):
    z1,z2=z
    n=abs(z1)**2+abs(z2)**2; q=abs(z1**2+z2**2)/n
    with np.errstate(all='ignore'):
        val=f_G(z1,z2,np.conj(z1),np.conj(z2))
        NN=z1**3/(z1**2+z2**2)
    return np.where(q<=0.25,0,np.where(q>=0.5,NN,val))
def LeviG(z):
    """returns dbar G vector (dG/d zbar_k) and matrix G_{j kbar}; zero outside U"""
    z1,z2=z
    n=abs(z1)**2+abs(z2)**2; q=abs(z1**2+z2**2)/n
    U=(q>0.25)&(q<0.5)
    with np.errstate(all='ignore'):
        db=np.array(f_dbG(z1,z2,np.conj(z1),np.conj(z2)))
        L=np.array(f_LG(z1,z2,np.conj(z1),np.conj(z2)))
    return np.where(U,db,0),np.where(U,L,0),U
def basis(z):
    x=z.real; y=z.imag
    s=np.sqrt((y**2).sum(0)); e=y/s
    t=(x*e).sum(0)
    ep=np.array([-e[1],e[0]])      # e_perp
    Rs=(x*ep).sum(0)               # signed; replace ep by sign
    sg=np.where(Rs>=0,1,-1); ep=ep*sg; R=abs(Rs)
    return s,t,R,e,ep
def Levi_v_y(z):
    """Levi matrices (acting: L(a)=sum a_j conj(a_k) L_jk) of v and |y| in standard coordinates"""
    s,t,R,e,ep=basis(z)
    r2=R**2+t**2+s**2
    L11=2*R**4*s/r2**3
    L12=1j*R**3*(R**2+5*s**2+4j*s*t+t**2)/(2*r2**3)
    L22=-(-R**6-4*R**4*s**2-9*R**2*s**4-6*R**2*s**2*t**2+3*R**2*t**4+2*s**6+6*s**4*t**2+6*s**2*t**4+2*t**6)/(4*s*r2**3)
    # a = al e + be ep, al = a.e, be = a.ep
    E=np.array([e,ep])             # E[m,j]
    M=np.array([[L11+0j,L12],[np.conj(L12),L22+0j]])
    Lv=np.einsum('mj...,mn...,nk...->jk...',E,M,E)
    Ly=np.einsum('j...,k...->jk...',ep,ep)/(4*s)
    return Lv,Ly
def Levi_abs(z):
    n=np.sqrt((abs(z)**2).sum(0))
    I=np.eye(2)[:,:,None]
    # d_j = conj(z_j)/(2n); L_jk = delta/(2n) - conj(z_j) z_k/(4 n^3)
    return I/(2*n)-np.einsum('j...,k...->jk...',np.conj(z),z)/(4*n**3), n
def full(z,w,C1,C2,delta):
    db,LG_,U=LeviG(z)
    Lv,Ly=Levi_v_y(z)
    La,n=Levi_abs(z)
    m=z.shape[1]
    H=np.zeros((m,3,3),complex)
    # Re(w G): d_j dbar_k = 1/2( w G_{j kbar} + conj(w) conj(G_{k jbar}) ), d_w dbar_k = 1/2 G_{kbar}
    A=0.5*(w*LG_+np.conj(w)*np.conj(np.swapaxes(LG_,0,1)))
    A=A+C1*Lv+C2*Ly+delta*La
    # delta*|z| e^{|w|^2}
    ew=np.exp(abs(w)**2)
    A=A+delta*ew*La
    dabs=np.conj(z)/(2*n)          # d|z|/dz_j
    # mixed d_{z_j} dbar_w of |z| e^{|w|^2} = dabs_j * w e^{..}
    H[:,:2,:2]=np.moveaxis(A,2,0)
    H[:,:2,2]=np.moveaxis(delta*dabs*w*ew,1,0)
    # d_w dbar_k of Re(wG) = 1/2 G_{kbar}; so H[2,k]
    H[:,2,:2]=np.moveaxis(0.5*db+delta*np.conj(dabs)*np.conj(w)*ew,1,0)
    H[:,:2,2]+=np.moveaxis(0.5*np.conj(db),1,0)
    H[:,2,2]=delta*n*ew*(1+abs(w)**2)
    return H,U
def rand_z(m):
    # random unit vectors, with emphasis on region U and small |y|
    z=rng.normal(size=(2,m))+1j*rng.normal(size=(2,m))*(10**(-4*rng.random(m)))
    k=m//2
    # points with q in (1/4,1/2):  z = e^{i th}(cos f u + i sin f u_perp), q = cos 2f
    q=rng.uniform(0.2,0.55,k); f=np.arccos(q)/2; th=rng.uniform(0,2*np.pi,k); ph=rng.uniform(0,2*np.pi,k)
    sg=rng.choice([-1,1],k)
    z[:,:k]=np.exp(1j*th)*np.array([np.cos(f)*np.cos(ph)-1j*sg*np.sin(f)*np.sin(ph),np.cos(f)*np.sin(ph)+1j*sg*np.sin(f)*np.cos(ph)])
    return z/np.sqrt((abs(z)**2).sum(0))
if __name__=="__main__":
    # A: sup over U of |G_{jkbar}| *|w| (<=2) and of |dbar G|
    z=rand_z(400000)
    db,LG_,U=LeviG(z)
    LGm=np.moveaxis(LG_,2,0); nr=np.linalg.norm(LGm,ord=2,axis=(1,2)); ndb=np.sqrt((abs(db)**2).sum(0))
    A=max(2*nr.max(),ndb.max()); print("A (item (i)) ~",A, 2*nr.max(), ndb.max())
    # A of item (v): sup of |2 L12|*|z| and -L22*|y| :  exact bounds 5 and 1/2
    A=max(A,5.0)
    c1=2*(np.sqrt(3)/4)**5
    for delta in (0.5,0.1,0.02):
        C1=(A+A**2/(4*delta))/c1
        C3=A+A**2/(4*delta)+C1**2*A**2/delta+C1*A
        C2=max(4*C3,C1)
        mins=[]
        for rep in range(6):
            z=rand_z(200000); w=2*np.sqrt(rng.random(200000))*np.exp(2j*np.pi*rng.random(200000))
            H,U=full(z,w,C1,C2,delta)
            herm=abs(H-np.conj(np.swapaxes(H,1,2))).max()/abs(H).max()
            # scale: congruence with diag(1,1,1) then in units; use eigenvalues of normalised matrix D^-1 H D^-1
            d=np.sqrt(abs(np.einsum('nii->ni',H).real))
            Hn=H/(d[:,:,None]*d[:,None,:])
            ev=np.linalg.eigvalsh(Hn)[:,0]; mins.append(ev.min())
        print("delta",delta,"C1",C1,"C2",C2,"min normalised eigenvalue",min(mins),"herm defect",herm)
    # smaller constants: how small can C1, C2 be? (only information)
    delta=0.1
    for C1 in (10,30,100,300,1000):
        for C2f in (1,3,10,30):
            z=rand_z(200000); w=2*np.sqrt(rng.random(200000))*np.exp(2j*np.pi*rng.random(200000))
            H,U=full(z,w,C1,C2f*C1,delta)
            d=np.sqrt(abs(np.einsum('nii->ni',H).real)); Hn=H/(d[:,:,None]*d[:,None,:])
            print(C1,C2f*C1,np.linalg.eigvalsh(Hn)[:,0].min())
