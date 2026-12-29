"""Sanity checks (floating point, NOT part of the proof) of Section 4 on random coins of U(3)."""
import numpy as np
from crit3 import haar,crit
rng=np.random.default_rng(11)
def data(C):
    p=np.argsort(abs(np.diag(C))); C=C[np.ix_(p,p)]; r=abs(np.diag(C)); C=np.diag(np.conj(np.diag(C))/r)@C
    d=np.angle(np.linalg.det(C)); J=abs(C[0,1])**2-abs(C[1,0])**2; return C,r,d,J
bad=0; stats={}
for it in range(3000):
    C,r,d,J=data(haar(3,rng)); f=r[0]**2*r[1]**2+r[0]**2*r[2]**2+r[1]**2*r[2]**2-2*np.prod(r)*np.cos(d)
    assert abs(J*J-((1-(r**2).sum())**2-4*f))<1e-9
    pts=[]
    for a,u,v in crit(C,14):
        # lambda D^{-1}u=v: lambda^3=prod v/u ; X=(3w-d)/2, psi_j=(w-d)/2+phi_j, e^{i phi_j}=lambda u_j/v_j
        lam=np.exp(1j*np.angle(np.prod(v/u))/3); w=np.angle(lam); ph=np.angle(lam*u/v)
        X=(3*w-d)/2; psi=(w-d)/2+ph; k=r*np.cos(psi); s=r*np.sin(psi)
        assert np.ptp(k)<1e-6, k
        S=np.sin(X); c=np.cos(X); assert abs(S-s.sum())<1e-6
        if abs(np.exp(1j*psi.sum())-np.exp(1j*(X-d)))>1e-6: raise SystemExit('phase')
        sg=np.sign(s[2]); pts.append((sg*k[0],sg*s,sg*c))
    left=sum(1 for k,s,c in pts if s[1]<0)
    mid=sum(1 for k,s,c in pts if s[1]>0 and s[0]*s[1]+s[1]*s[2]+s[2]*s[0]<0)
    ext=[(k,s,c) for k,s,c in pts if s[0]*s[1]+s[1]*s[2]+s[2]*s[0]>0]
    for k,s,c in pts:
        e2=s[0]*s[1]+s[1]*s[2]+s[2]*s[0]
        assert abs(f-(k*k-e2)*(3*k*k-2*c*k-e2))<1e-6 and abs(J*J-(c-k)**2*((c-k)*(c+3*k)+4*e2))<1e-6
    key=(len(pts),left,mid,len(ext)); stats[key]=stats.get(key,0)+1
    # fixed-r structure: region II iff delta^- < |delta| < delta^b
    tri=1/r[0]<1/r[1]+1/r[2]; reg2=False
    if tri:
        G=lambda x:(r[0]**2-x)**-.5-(r[1]**2-x)**-.5-(r[2]**2-x)**-.5
        lo,hi=0,r[0]**2*(1-1e-14)
        for _ in range(200):
            m=(lo+hi)/2
            if G(m)<0: lo=m
            else: hi=m
        ks=lo**.5
        def de(k):
            s=np.array([-(r[0]**2-k*k)**.5,(r[1]**2-k*k)**.5,(r[2]**2-k*k)**.5]); S=s.sum(); c=-(1-S*S)**.5
            return -np.angle((c-1j*S)*np.prod(k+1j*s))
        J2=lambda dd:(1-(r**2).sum())**2-4*(r[0]**2*r[1]**2+r[0]**2*r[2]**2+r[1]**2*r[2]**2-2*np.prod(r)*np.cos(dd))
        if J2(de(-ks))>0:
            top=de(ks) if J2(de(ks))>0 else np.inf
            reg2=de(-ks)<abs(d)<top
    if reg2!=(mid==1): bad+=1
print('(critical orbits, sigma1<0, middle saddles, extrema): count'); print(stats); print('violations of the fixed-r description:',bad)
