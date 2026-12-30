import numpy as np, sys, pickle
from walk import *
from multiprocessing import Pool
# tanh-sinh nodes on (0,1)
h=0.12; k=np.arange(-28,29); u=np.pi/2*np.sinh(h*k); TS_x=1/(1+np.exp(-2*u)); TS_c=1/(1+np.exp(2*u)); TS_w=h*np.pi/2*np.cosh(h*k)/np.cosh(u)**2/2*1.0
TS_w=h*(np.pi/2)*np.cosh(h*k)/(2*np.cosh(u)**2)*1.0
sel=(TS_w>1e-13)
TS_x,TS_c,TS_w=TS_x[sel],TS_c[sel],TS_w[sel]
def lattice_values(C,choose=None):
    """returns dict: word, phases, per arc integrals, y_S for spheres, z for hidden classes"""
    q=qarr(C); cr=crit(C)
    if any(c[1] is None for c in cr): return None
    W=word(cr); th=[a for a,_ in W]; L=''.join(l for _,l in W); ps=parse(L); n=len(th)
    if len(ps)!=1:
        if choose is None: return None
    ph=ps[0] if choose is None else ps[choose]
    A=[];M=[];Rr=[];MR=[]
    err=0
    for k in range(n):
        a=th[k]; b=th[(k+1)%n]+(2*np.pi if k==n-1 else 0); l=b-a
        t=a+l*TS_x; oR,oI,D,e=periods_real(q,t,-1 if ph[k][0]=='O' else 1); err=max(err,e)
        A.append(l*(TS_w*oI).sum()); M.append(l*l*(TS_w*TS_c*oI).sum())
        Rr.append(l*(TS_w*oR).sum()); MR.append(l*l*(TS_w*TS_c*oR).sum())
    size={'N':0.,'O-':.5,'O+':.5,'D-':1.,'D+':1.,'G':1.}
    # Im I : sign changes at N phases
    Ns=[k for k in range(n) if ph[k]=='N']; 
    if len(Ns)!=2: return None
    k0=Ns[0]; F=[0.0]*(n+1); mean=0; sg=0; 
    order=[(k0+i)%n for i in range(n)]
    val=0; vals={}
    for i,kk in enumerate(order):
        if ph[kk]=='N': 
            sg=-1 if i==0 else 1
            vals[kk]=val
        a=th[kk]; b=th[(kk+1)%n]+(2*np.pi if kk==n-1 else 0); l=b-a
        s=2*sg*size[ph[kk]]
        mean+=val*l+s*M[kk]; val+=s*A[kk]
    closure=val; mean/=2*np.pi
    z={kk:abs(vals[kk]-mean) for kk in Ns}
    zz={kk:vals[kk]-mean for kk in Ns}
    return dict(q=q,cr=cr,th=th,L=L,ph=ph,A=A,z=z,zz=zz,closure=closure,err=err,Ns=Ns,R=Rr)
def triples(d):
    out=[]; n=len(d['L'])
    for kk in d['Ns']:
        al=d['A'][(kk-1)%n] if d['ph'][(kk-1)%n][0]=='O' and d['L'][(kk-1)%n]=='s' and d['L'][kk]=='s' else None
        ga=d['A'][(kk+1)%n] if d['L'][(kk+1)%n]=='s' and d['L'][(kk+2)%n]=='s' else None
        out.append((al,d['A'][kk],ga,d['z'][kk]))
    return out
def volume(q,nr=160,nt=256):
    """V = 2 int A d^2w over |w|<1 times 2 (symmetric), A = area of the fibre lattice; crude quadrature"""
    r,wr=np.polynomial.legendre.leggauss(nr); r=(r+1)/2; wr=wr/2
    t=2*np.pi*(np.arange(nt)+.5)/nt
    w=(r[:,None]*np.exp(1j*t)[None,:]).ravel(); rr=quartic(q,w); I,J=IJ(rr); g2=I/12; g3=J/432
    ar=np.array([area(a,b) for a,b in zip(g2,g3)]).reshape(nr,nt)
    return 2*2*(ar*(r*wr)[:,None]).sum()*2*np.pi/nt
def cagm(a,b):
    for _ in range(60):
        a1=(a+b)/2; b1=np.sqrt(a*b+0j)
        if abs(a1-b1)>abs(a1+b1): b1=-b1
        if abs(a1-b1)<1e-15*abs(a1): return a1
        a,b=a1,b1
    return a
def area(g2,g3):
    e=np.roots([4,0,-g2,-g3]); e=e[np.argsort(-e.real)]
    e1,e2,e3=e
    w1=np.pi/cagm(np.sqrt(e1-e3+0j),np.sqrt(e1-e2+0j)); w2=1j*np.pi/cagm(np.sqrt(e1-e3+0j),np.sqrt(e2-e3+0j))
    return abs((np.conj(w1)*w2).imag)
def job(seed):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(40):
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr): continue
        if sum(c[3] for c in cr)!=16: continue
        d=lattice_values(C)
        if d is None: continue
        T=triples(d)
        if any(x is None for t in T for x in t): continue
        out.append((seed,C,d,T))
    return out
if __name__=='__main__':
    n0,n1=int(sys.argv[1]),int(sys.argv[2])
    with Pool(8) as p: R=[x for r in p.map(job,range(n0,n1)) for x in r]
    print('coins with r=16, q=4:',len(R))
    pickle.dump([(s,C,T,d['L']) for s,C,d,T in R],open('q4coins.pkl','wb'))
    for s,C,d,T in R[:12]:
        t=[2*z+(a+2*b+c) for a,b,c,z in T]
        Vf=t[0]**2/2-sum((a+2*b+c)**2/4+(a*a+c*c)/2 for a,b,c,z in T)
        print(s,d['L'],'closure %.1e imag %.1e'%(d['closure'],d['err']),'t1,t2 %.10f %.10f'%tuple(t),'V formula %.6f'%Vf,'V integral %.6f'%volume(d['q']))
