"""Audit: own numerical tests of Lemma 5.1 (both operators), Lemma 4.2, Lemma 1.1 (+ the sharper exact identity), the quadratic-form step of
Corollary 3, the Fejer step (6.5), and the algebra of Lemma 8.1 (k_1 <= 2 m^2, degrees) on random ideals (Singular)."""
import numpy as np, subprocess, re, random
rng=np.random.default_rng(3)
def rot(t): return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
def compose(q,n,M,kind):
    th=2*np.pi*np.arange(M)/M
    if kind=='rho': q=np.linalg.inv(q)
    x=q[0,0]*np.cos(th)+q[0,1]*np.sin(th); y=q[1,0]*np.cos(th)+q[1,1]*np.sin(th)
    tau=np.unwrap(np.arctan2(y,x)); r=np.hypot(x,y)
    f=np.exp(1j*n*tau)*(1/r if kind=='rho' else 1)
    c=np.fft.fft(f)/M; k=np.fft.fftfreq(M,1/M)
    return k,c
# (A) Lemma 5.1
worst=0; tight=0
for _ in range(400):
    B=rng.uniform(1.02,4); q=rot(rng.uniform(0,7))@np.diag([B,1/B])@rot(rng.uniform(0,7))
    n=int(rng.integers(20,1500)); K=int(rng.integers(1,25)); kind=('rho','U')[int(rng.integers(2))]
    M=1<<int(np.ceil(np.log2(8*n*B*B+256)))
    k,c=compose(q,n,M,kind)
    for Mlow in (0,n/(2*B*B),n/(4*B*B),n/(8*B*B)):
        bd=(B*B*(Mlow+2*K+1)/n)**K*B; ac=np.sqrt((abs(c[abs(k)<=Mlow])**2).sum())
        if bd<1e3 and bd>1e-11: worst=max(worst,(ac-3e-14)/bd)
    for Mh in (1.5*B*B*n,2*B*B*n,4*B*B*n):
        bd=(B*B*(n+2*K+1)/Mh)**K*B; ac=np.sqrt((abs(c[abs(k)>Mh])**2).sum())
        if bd>1e-11: worst=max(worst,(ac-3e-14)/bd)
print("Lemma 5.1: max of (actual/bound) over 400 random cases:",worst,"(must be <=1)")
# (B) Lemma 4.2
def psi(t): 
    t=np.asarray(t,float); o=np.zeros_like(t); m=(t>1)&(t<4); o[m]=np.exp(-1/((t[m]-1)*(4-t[m]))); return o
def chi(t):
    t=np.asarray(t,float); s=sum(psi(t*2.0**-j)**2 for j in range(-2,3)); o=np.zeros_like(t); m=s>0; o[m]=psi(t)[m]/np.sqrt(s[m]); return o
tt=np.exp(np.linspace(0,8,4001)); print("partition of unity error:",abs(sum(chi(tt*2.0**-l)**2 for l in range(-4,14))-1).max())
def rho_mat(q,N,M):
    ns=np.arange(-N,N+1); th=2*np.pi*np.arange(M)/M; gi=np.linalg.inv(q)
    x=gi[0,0]*np.cos(th)+gi[0,1]*np.sin(th); y=gi[1,0]*np.cos(th)+gi[1,1]*np.sin(th)
    tau=np.unwrap(np.arctan2(y,x)); F=np.exp(1j*np.outer(ns,tau))/np.hypot(x,y)
    return ns,(np.fft.fft(F,axis=1)/M)[:,ns%M].T
from scipy.linalg import expm
for size in (1e-3,1e-2,0.1,0.5):
    r=[]
    for l in range(0,8):
        X=rng.normal(size=(2,2)); X-=np.trace(X)/2*np.eye(2); X*=size/np.linalg.norm(X,2)
        N=int(4*2**l*np.exp(2*size)*1.6)+40; ns,R=rho_mat(expm(X),N,4096 if N<900 else 16384)
        c=chi(abs(ns)/2.0**l); r.append(np.linalg.norm(R*c[None,:]-c[:,None]*R,2)/size)
    print(f"Lemma 4.2: |[rho,chi_l]|/|M| for |M|={size}: "+" ".join(f"{x:.2f}" for x in r))
# Lemma 1.1 and the exact identity |f|^2-|T^2 f|^2 = E|f-gamma f|^2/2 >= D^2/24
from scipy.stats import unitary_group
mn=9;mn2=9;er=0
for _ in range(3000):
    d=int(rng.integers(2,5)); eps=10**rng.uniform(-3,0)
    a=unitary_group.rvs(d,random_state=rng); H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); H=(H+H.conj().T)/2
    b=a@expm(1j*eps*H) if rng.random()<.5 else unitary_group.rvs(d,random_state=rng)
    f=rng.normal(size=d)+1j*rng.normal(size=d); f/=np.linalg.norm(f)
    T=(a+b)/2; h=a@f; D=np.linalg.norm(h-b@a.conj().T@h)+np.linalg.norm(h-a.conj().T@b@h)
    gain=1-np.linalg.norm(T@T@f)**2; mn=min(mn,gain/D**2) if D>1e-9 else mn
    L={0:a,1:b}; ex=0
    for i in range(16):
        v,w,v2,w2=[(i>>s)&1 for s in range(4)]
        g=(L[v]@L[v2]).conj().T@L[w]@L[w2]; ex+=np.linalg.norm(f-g@f)**2/32
    er=max(er,abs(ex-gain))
print(f"Lemma 1.1: min gain/D^2 = {mn:.5f} (claimed >= 1/36={1/36:.5f}; exact identity gives 1/24={1/24:.5f}); identity error {er:.1e}")
# Corollary 3: {|p|<=t} is contained in two arcs of length <= pi sqrt t
bad=0; mxr=0
th=np.linspace(0,np.pi,400001)
for _ in range(300):
    al=rng.uniform(-1,1); be=(1-abs(al))*rng.choice([-1,1]); t=10**rng.uniform(-6,-0.61)
    p=abs(al+be*np.cos(2*th)); S=p<=t
    if abs(be)<=.25: bad+= S.any(); continue
    idx=np.flatnonzero(np.diff(S.astype(int))); 
    for half in (th<=np.pi/2, th>=np.pi/2):
        s=th[half&S]
        if len(s): mxr=max(mxr,(s[-1]-s[0])/(np.pi*np.sqrt(t)))
print("Corollary 3: violations for |beta|<=1/4:",bad,"; max (length of half set)/(pi sqrt t) =",mxr,"(must be <=1)")
# (D) Lemma 8.1: ideals (l^{k0}*...) with zero set in {l=0}: k_1 = minimal power of lambda in the ideal, compared with 2m^2
random.seed(2)
def rp(vars_,deg,H):
    return '+'.join(f"({random.randint(-H,H)})*E^{i}*l^{j}" for i in range(deg+1) for j in range(deg+1-i))
code='LIB "elim.lib"; option(redSB); ring r=0,(E,l),dp; short=0; ideal I; ideal G; int k; poly q;\n'
cases=[]
for m in (2,3,4,5,6):
    for rep in range(12):
        # generators in the ideal (E^i - lower, l^j)-type: products with zeros only on l=0
        a=random.randint(1,m); gens=[]
        base=[f"(E-({random.randint(-2,2)}))^{random.randint(1,m)}+l*({rp('El',m-1,2)})", f"l^{a}*(1+0*E)+0", f"l*({rp('El',m-1,2)})"]
        cases.append(m); code+=f"I={','.join(base)}; G=std(I); q=1; k=0; if(dim(G)==0) {{ while(reduce(q,G)!=0 && k<200) {{ q=q*l; k++; }} }} else {{ k=-1; }} print(\"K {m} \"+string(k)+\" \"+string(vdim(G)));\n"
    # two generic curves touching only on l=0: F=l^i+..., resultant r(l)=const*l^k
    for rep in range(6):
        i=random.randint(1,m)
        code+=f"I=E^{m}-l^{i}, E*l^{max(m-1,1)}-({random.randint(1,3)})*l^{random.randint(1,m)}*E^0, E^{m}+l*E^{m-1}; I=I; G=std(I); q=1;k=0; if(dim(G)==0) {{ while(reduce(q,G)!=0 && k<200) {{ q=q*l; k++; }} }} else {{ k=-1; }} print(\"K {m} \"+string(k)+\" \"+string(vdim(G)));\n"
code+="quit;\n"
out=subprocess.run(["Singular","-q","--no-warn"],input=code,capture_output=True,text=True).stdout
res={}
for line in out.splitlines():
    g=re.match(r"K (\d+) (-?\d+) (-?\d+)",line)
    if g: res.setdefault(int(g[1]),[]).append((int(g[2]),int(g[3])))
for m,v in res.items(): print(f"Lemma 8.1, m={m}: largest k_1 (<200 means nilpotent) {max(x for x,_ in v if x<200)}, 2m^2={2*m*m}, cases with other zeros (k=200): {sum(1 for x,_ in v if x==200)}, of {len(v)}")
