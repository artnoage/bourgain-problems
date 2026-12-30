"""check4: Propositions 7.1 and 8.2 in the smallest model: cluster {0,e,b}, one ring variable v=V_y.
Xi(v)=Xb+tau^2 t t^T/(v-zo), tau^2=w*S0 (the largest value compatible with ||Xi_*||<~S0), sigma=S0/c0.
A source is a vector k=(k1 in C^{0,b}, k2): kappa=k1+k2*tau*t/(v-zo).  T is a quadratic form in k, so the supremum over all
sources of E[T;||Xi||>=S]/E[T] and of E[|mu|T]/E[T] is a generalized 3x3 eigenvalue.  We then search over zo, t, Xb.
Root law: a(v) of Lemma 3.1 for a set with gaps; f = P_w * b with b = indicator of a set with gaps."""
import numpy as np, sys
from scipy.linalg import eigh
rng=np.random.default_rng(8)
w=0.05; h=1.; c0=0.1
Zs=np.array([[.4,-1.,.3],[-1.,0.,-1.],[.3,-1.,-.5]])
phi00=np.array([1.,.7,-.6]); c00=(Zs@phi00)[0]
def gaps(center,rel,seed):   # A = [center-1,center+1] minus gaps at all dyadic distances from the centre (density point)
    r=np.random.default_rng(seed); G=[]
    for k in range(0,14):
        for s in (-1,1):
            d=2.**-k*r.uniform(.5,1.); G.append((center+s*d-rel*d/2,center+s*d+rel*d/2))
    G=sorted(G); I=[];lo=center-1.
    for a,b in G:
        if a>lo: I.append((lo,a))
        lo=max(lo,b)
    if lo<center+1.: I.append((lo,center+1.))
    return I
def Bfun(z,I):
    s=np.zeros(z.shape,complex)
    for a,b in I: s+=np.log((b-z)/(a-z))
    W=np.exp(s/2); return (W-1)/(W+1)      # w=exp(i pi h/2), h=s/(i pi)
def ind(v,I):
    y=np.zeros(v.shape,bool)
    for a,b in I: y|=(v>a)&(v<b)
    return y
def setup(h1,nphi):
    x,wt=np.polynomial.legendre.leggauss(nphi)
    pe,pb=np.meshgrid(phi00[1]+h1*x,phi00[2]+h1*x,indexing='ij'); W=np.outer(wt,wt).ravel()/4
    ph=np.stack([np.ones(pe.size),pe.ravel(),pb.ravel()],1); return ph,W
u0,uw=np.polynomial.legendre.leggauss(8)
def mesh(c1,s1,c2,s2,lo,hi,m=26):    # graded mesh around two centres, per row
    e=np.sinh(np.linspace(-1,1,2*m+1)*1.)   # placeholder
    L=np.linspace(0,1,m)
    def side(c,s):
        r=s*(np.exp(L*np.log(1+4./s))-1); return np.concatenate([c-r[:,::-1][:, :-1],c+r],1)
    g=np.sort(np.clip(np.concatenate([side(c1,s1),side(c2,s2)],1),lo,hi),1)
    a,b=g[:,:-1],g[:,1:]; v=(a+b)[:,:,None]/2+(b-a)[:,:,None]/2*u0; q=(b-a)[:,:,None]/2*uw
    return v.reshape(len(g),-1),q.reshape(len(g),-1)
def run(S0,zo,t,Xb,ph,Wp,I,Ir,Slist):
    sg=S0/c0; tau2=w*S0; n=len(ph)
    V=(ph@Zs)/ph; M=-np.repeat(Zs[None],n,0).astype(complex); i=np.arange(3); M[:,i,i]+=V; c=V[:,0].real
    tt=np.outer(t,t)
    # pole of G in v: q(v)=0 -> locate via two evaluations of 1/q (Moebius): q=qi - p R/(1-bR) with base v=infinity
    def qall(R):          # Xi=Xb+R tt^T ; R shape (n,k)
        X=Xb[None,None]+R[:,:,None,None]*tt; A=(M[:,None]-X)[:,:,1:,1:]
        det=A[...,0,0]*A[...,1,1]-A[...,0,1]*A[...,1,0]
        r=np.einsum('nkij,nj->nki',X,ph.astype(complex)); r1=r[...,1:]
        y0=(A[...,1,1]*r1[...,0]-A[...,0,1]*r1[...,1])/det; y1=(A[...,0,0]*r1[...,1]-A[...,1,0]*r1[...,0])/det
        pt=np.stack([np.ones_like(y0),ph[:,1][:,None]+y0,ph[:,2][:,None]+y1],-1)
        q=-1j*sg-np.einsum('nki,nki->nk',pt,r); return q,pt
    R1=np.full((n,1),1e-3*S0+0j); q0,_=qall(R1*0); q1,_=qall(R1); slope=(q1-q0)/R1   # q ~ q0+slope*R for small R
    # solve q=0 approximately: R=-q0/slope ; v=zo+tau2/R
    Rz=-q0/slope; vz=zo+tau2/Rz
    c2=np.clip(vz.real,-1.5,1.5); s2=np.maximum(np.abs(vz.imag),1e-13)
    v,qw=mesh(np.full((n,1),zo.real),np.full((n,1),max(zo.imag,1e-13)),c2,s2,-h,h)
    f=w/np.pi/(v*v+w*w)*ind(v,Ir); nz=(qw*f).sum(1,keepdims=True); f=f/nz
    R=tau2/(v-zo); q,pt=qall(R)
    amp=np.stack([pt[...,0]/q,pt[...,2]/q,np.sqrt(tau2)*np.einsum('nki,i->nk',pt,t)/(v-zo)/q],-1)*np.sqrt(sg)
    zeta=c[:,None]-1j*sg-q; xb=c[:,None]+1j*sg
    Bx=Bfun(xb,I); Zsig=np.array([1.])  # Z_sigma(c)=Im calA(c+i sigma)/pi = Im B(xb)
    ZS=Bx.imag; mu=np.abs(q*(Bfun(np.where(zeta.imag>0,zeta,zeta.real+1e-300j),I)-Bx)/(zeta-xb))/np.maximum(ZS,1e-9)*np.where(zeta.imag>0,1,0)
    good=(ZS[:,0]>=.5*ZS.max())        # the set W_1
    W=(Wp*good)[:,None]*qw*f
    nX=np.linalg.norm(Xb,2); X=np.abs(R)     # ||Xi|| ~ |R| (|t|=1) up to Xb
    mat=lambda ww:np.einsum('nk,nki,nkj->ij',ww,amp.conj(),amp)
    T=mat(W); T=(T+T.conj().T)/2; D=np.sqrt(np.diag(T).real); T=T/np.outer(D,D)+1e-12*np.eye(3)
    out=[]
    for ww in [W*(X>=S) for S in Slist]+[W*mu]:
        Q=mat(ww); Q=(Q+Q.conj().T)/2/np.outer(D,D); out.append(eigh(Q,T,eigvals_only=True)[-1])
    return out
if __name__=="__main__":
    I0=gaps(c00,.02,1); Ir=gaps(0.,.02,2)
    for h1 in (.2,.05):
        ph,Wp=setup(h1,10); ph2,Wp2=setup(h1,24)
        print("h1=%.2f, relative gap size 0.02"%h1,flush=True)
        for S0 in (1e-3,1e-5,1e-7):
            sg=S0/c0; Sl=[sg**.5,sg**.75]; best=np.zeros(3); arg=[None]*3
            for tr in range(160):
                if tr<110 or arg[tr%3] is None:
                    x=rng.choice([rng.uniform(-1,1),rng.normal()*w,rng.normal()*w*.1]); eta=10**rng.uniform(-10,0); th=rng.uniform(0,np.pi)
                    Y=rng.normal(size=(2,2)); Y=(Y+Y.T)/2; P=rng.normal(size=2); Xb=np.zeros((3,3),complex); Xb[np.ix_([0,2],[0,2])]=S0*10**rng.uniform(-3,0)*(Y+1j*rng.random()*np.outer(P,P))
                else:      # hill climbing from the best point
                    x,eta,th,Xb=arg[tr%3]; x=x+rng.normal()*.03; eta=eta*10**rng.normal(0,.3); th=th+rng.normal()*.1
                t=np.array([np.cos(th),0,np.sin(th)])
                r=np.array(run(S0,x+1j*eta,t,Xb,ph,Wp,I0,Ir,Sl))
                for i in range(3):
                    if r[i]>best[i]: best[i]=r[i]; arg[i]=(x,eta,th,Xb)
            fin=[run(S0,a[0]+1j*a[1],np.array([np.cos(a[2]),0,np.sin(a[2])]),a[3],ph2,Wp2,I0,Ir,Sl)[i] for i,a in enumerate(arg)]
            print("  sigma=%.0e: sup E[T;|Xi|>=S]/E[T]: S=sigma^.5: %.3f [(sigma/S)^(1/6)=%.3f], S=sigma^.75: %.3f [%.3f];  sup E[|mu|T]/E[T]=%.3f"%(sg,fin[0],sg**(1/12),fin[1],sg**(1/24),fin[2]),"at x=%.3f eta=%.1e th=%.2f"%arg[2][:3],flush=True)
