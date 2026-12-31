"""Geometric part of Lemma 2.4 of [P]: curves inside of the strips required by (2.3) with an angle >= theta0/2 must meet;
the curves are random polygons which satisfy exactly the consequences used in the text (strip theta0 L/20, end points near +-L e, first exit from the disc of radius L)."""
import numpy as np
rng=np.random.default_rng(4)
def curve(x,phi,L,th,n):
    w=th*L/20; u=np.linspace(-1,1,n)*L*(1+1e-3)+rng.normal(size=n)*L/n*rng.choice([0,3]); v=(2*rng.random(n)-1)*w*.999
    v[n//2]=0; u[n//2]=0
    if rng.random()<.5: v=np.where(np.arange(n)<n//2,w,-w)*.999*rng.choice([-1,1]); v[n//2]=0
    r=np.hypot(u,v); i=n//2
    b=i
    while b<n-1 and r[b]<L: b+=1
    a=i
    while a>0 and r[a]<L: a-=1
    if r[a]<L or r[b]<L: return None
    e=np.array([np.cos(phi),np.sin(phi)]); f=np.array([-e[1],e[0]]); return x+u[a:b+1,None]*e+v[a:b+1,None]*f
def cross(P,Q):
    p,r=P[:-1],np.diff(P,axis=0); q,s=Q[:-1],np.diff(Q,axis=0); den=r[:,None,0]*s[None,:,1]-r[:,None,1]*s[None,:,0]
    w=q[None]-p[:,None]; t=(w[...,0]*s[None,:,1]-w[...,1]*s[None,:,0])/np.where(den==0,1,den); u=(w[...,0]*r[:,None,1]-w[...,1]*r[:,None,0])/np.where(den==0,1,den)
    return bool(((den!=0)&(t>=-1e-12)&(t<=1+1e-12)&(u>=-1e-12)&(u<=1+1e-12)).any())
N=bad=0
while N<6000:
    th=rng.choice([1e-2,1e-3]); L=1.; R=th*L/50; al=th/2*rng.choice([1,1,1.3,4]); a=2*np.pi*rng.random(); x=R*np.array([np.cos(a),np.sin(a)])*rng.choice([1,1,rng.random()])
    P=curve(np.zeros(2),0.,L,th,rng.integers(5,80)|1); Q=curve(x,al*rng.choice([-1,1]),L,th,rng.integers(5,80)|1)
    if P is None or Q is None: continue
    N+=1; bad+=not cross(P,Q)
print('pairs',N,'without a common point',bad)
