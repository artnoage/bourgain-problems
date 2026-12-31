# numerical check of the formulas as typed in INDEPENDENT-PROOF-TRIANGULAR-2.md (random coins); not part of the proof
import numpy as np
rng=np.random.default_rng(7)
def haar():
    Z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); q,r=np.linalg.qr(Z); return q*(np.diag(r)/abs(np.diag(r)))
def e2(s): return s[0]*s[1]+s[1]*s[2]+s[0]*s[2]
def mu(v):
    v=np.sort(v); a,b,c=v
    if b-a<1e-14: return -a
    lo,hi=-a,(c-4*a)/3+1e-12
    for _ in range(200):
        mid=(lo+hi)/2; X=np.sqrt(np.maximum(v+mid,0))
        if X[0]/X[1]+X[0]/X[2]<1: lo=mid
        else: hi=mid
    return (lo+hi)/2
def coords(C):
    B=abs(C)**2; S=np.trace(B)
    x=np.diag(B)-S/3
    y=np.array([(S-1)/3,(B[0,1]+B[1,2]+B[2,0]-1)/3,(B[0,2]+B[1,0]+B[2,1]-1)/3])
    return B,S,x,y
err=dict.fromkeys(['2.1','4.1','4.2','L4.1','5.1c','heron'],0)
for _ in range(2000):
    C=haar(); B,S,x,y=coords(C)
    phi=np.angle(np.linalg.det(C)); rho=abs(np.diag(C)); gam=np.angle(np.diag(C)); delta=phi-gam.sum()
    th=rng.uniform(0,7); b=rng.uniform(0,7,3); b[0]=-b[1]-b[2]
    p=np.linalg.det(np.eye(3)-np.exp(1j*th)*np.diag(np.exp(1j*b))@C)
    pt=np.sin((3*th+phi)/2)+np.sum(rho*np.sin(b+gam-(th+phi)/2))
    err['2.1']=max(err['2.1'],abs(p+2j*np.exp(1j*(3*th+phi)/2)*pt))
    BB=np.array([[1/3+x[(-i-j)%3]+y[(j-i)%3] for j in range(3)] for i in range(3)])
    err['4.1']=max(err['4.1'],abs(BB-B).max())
    eta=B[0,1]-B[1,0]; err['4.2']=max(err['4.2'],abs(eta-(y[1]-y[2])),abs(1-S+3*y[0]))
    err['L4.1']=max(err['L4.1'],abs(eta**2-((1-S)**2-4*e2(rho**2)+8*rho.prod()*np.cos(delta))))
    f=1/27-(x@x+y@y)/3+4*(x.prod()+y.prod())-0.25*(x@x-y@y)**2
    L=np.sqrt(B[0]*B[1]); f2=4*L[0]**2*L[1]**2-(L[2]**2-L[0]**2-L[1]**2)**2
    f3=4*np.imag(C[0,0]*np.conj(C[1,0])*np.conj(C[0,1]*np.conj(C[1,1])))**2
    err['5.1c']=max(err['5.1c'],abs(f-f2)); err['heron']=max(err['heron'],abs(f-f3))
print(err)
# mu on some examples
print('mu(1/9,1/9,-2/9)=',mu(np.array([1/9,1/9,-2/9])))
# number of critical zeros for random coins: regularity check
def crit(C):
    # solve rho_j cos a_j = k, sum rho_j sin a_j = sin(sigma+delta) by scanning k and signs
    phi=np.angle(np.linalg.det(C)); rho=abs(np.diag(C)); gam=np.angle(np.diag(C)); delta=phi-gam.sum()
    out=[]; km=rho.min(); ks=km*np.cos(np.linspace(0,np.pi,4001))
    for sg in range(8):
        s=np.array([1 if sg>>i&1 else -1 for i in range(3)])
        def G(k):
            a=s[:,None]*np.arccos(np.clip(k[None,:]/rho[:,None],-1,1))
            return (rho[:,None]*np.sin(a)).sum(0)-np.sin(a.sum(0)+delta), a
        v,_=G(ks); idx=np.where(v[:-1]*v[1:]<0)[0]
        for i in idx:
            lo,hi=ks[i],ks[i+1]; vl=v[i]
            for _ in range(60):
                mid=(lo+hi)/2; vm=G(np.array([mid]))[0][0]
                if vm*vl>0: lo=mid
                else: hi=mid
            k=(lo+hi)/2; a=G(np.array([k]))[1][:,0]; out.append((k,rho*np.sin(a),np.cos(a.sum()+delta),np.exp(-2j*(a.sum()+delta)-1j*phi)))
    return out
cnt={}; cnt2={}; worst=0; mg=9
for _ in range(400):
    C=haar(); B,S,x,y=coords(C); eta=y[1]-y[2]; cr=crit(C)
    cnt[len(cr)]=cnt.get(len(cr),0)+1
    for k,s,g,w in cr:
        worst=max(worst,abs(eta**2-(g-k)**2*((g-k)*(g+3*k)+4*e2(s))))
    cr=[c for c in cr if c[0]>0]   # (kappa,s,g) and (-kappa,-s,-g) are the same critical zero (theta -> theta+2pi)
    cnt2[len(cr)]=cnt2.get(len(cr),0)+1
    ws=[c[3] for c in cr]
    for i in range(len(ws)):
        for j in range(i): mg=min(mg,abs(ws[i]-ws[j]))
print('number of critical zeros (mod w=z^3):',cnt2,' identity (4.3) worst error',worst,' smallest distance of critical levels',mg)
