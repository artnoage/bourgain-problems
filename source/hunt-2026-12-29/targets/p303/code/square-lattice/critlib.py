"""Module for the tests: random coins, the 16 critical levels w = z^2 as zeros of Disc(w), real critical points with their type
(M maximum, m minimum, s saddle of the eigenphase), words, small steps inside a component. Channels E, W, N, S; floating point."""
import numpy as np
from itertools import combinations
V=np.array([[1,0],[-1,0],[0,1],[0,-1]],float)
SUB=[S for m in range(5) for S in combinations(range(4),m)]
N=64; TH=2*np.pi*np.arange(N)/N; ZZ=np.exp(1j*TH/2)
def haar(d,rng):
    X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(2); Q,R=np.linalg.qr(X); return Q*(np.diag(R)/abs(np.diag(R)))
def disc4(q):
    """discriminant of the quartic q[0]+q[1]x+..+q[4]x^4"""
    e,d,c,b,a=q
    return (256*a**3*e**3-192*a*a*b*d*e*e-128*a*a*c*c*e*e+144*a*a*c*d*d*e-27*a*a*d**4+144*a*b*b*c*e*e-6*a*b*b*d*d*e-80*a*b*c*c*d*e+18*a*b*c*d**3
            +16*a*c**4*e-4*a*c**3*d*d-27*b**4*e*e+18*b**3*c*d*e-4*b**3*d**3-4*b*b*c**3*e+b*b*c*c*d*d)
def ABC(C):
    """det(1-zD(k)C) = sum A[b+1,a+1,n] x^a y^b z^n"""
    A=np.zeros((3,3,5),complex)
    for S in SUB:
        m=len(S); d=np.linalg.det(C[np.ix_(S,S)]) if m else 1.; a=int(sum(V[i][0] for i in S)); b=int(sum(V[i][1] for i in S)); A[b+1,a+1,m]+=(-1)**m*d
    return A
def quart(A,z):
    P=np.tensordot(A,z**np.arange(5),axes=(2,0)); return np.convolve(P[1],P[1])-4*np.convolve(P[2],P[0]),P
def levels(C):
    """the 16 zeros of Disc(w)/w^4"""
    A=ABC(C); Zp=ZZ[:,None]**np.arange(5); P=np.einsum('bam,nm->nba',A,Zp); q=np.zeros((N,5),complex)
    for i in range(3):
        for j in range(3): q[:,i+j]+=P[:,1,i]*P[:,1,j]-4*P[:,2,i]*P[:,0,j]
    co=np.fft.fft(disc4(q.T))/N; return np.roots(co[4:21][::-1])
def crit(C,tol=1e-6):
    """real critical points modulo (k,z)~(k+(pi,pi),-z): list of (arg w, type, k, z, eigenvalues of the Hessian), ordered by arg w"""
    A=ABC(C); out=[]
    for w in levels(C):
        if abs(np.log(abs(w)))>tol: continue
        z=np.exp(.5j*np.angle(w)); qq,PP=quart(A,z); rt=np.roots(qq[::-1]); i,j=min(((i,j) for i in range(4) for j in range(i)),key=lambda t:abs(rt[t[0]]-rt[t[1]])); x=(rt[i]+rt[j])/2
        al,be,ga=[PP[l]@x**np.arange(3) for l in (2,1,0)]                                       # p_C = al(x)y^2+be(x)y+ga(x), up to a monomial
        if abs(al)>1e-7: y=-be/(2*al)
        else:            # the fibre is (nearly) a union with a line x = const: use dp/dx = 0
            d=[PP[l][1]+2*x*PP[l][2] for l in (2,1,0)]; y=min(np.roots(d),key=lambda t:abs(2*al*t+be)+abs(al*t*t+be*t+ga))
        k=np.array([np.angle(x),np.angle(y)]); U=np.exp(1j*(V@k))[:,None]*C; lam,W=np.linalg.eig(U); m=abs(lam*z-1).argmin(); p=W[:,m]; H=np.zeros((2,2))
        for b in range(4):
            if b!=m:
                c=1j*lam[m]/(lam[m]-lam[b]); g=[np.vdot(W[:,b],V[:,e]*p) for e in range(2)]
                H+=2*np.real(c*np.array([[np.conj(g[f])*g[e] for f in range(2)] for e in range(2)]))
        h=np.linalg.eigvalsh((H+H.T)/2); out.append((np.angle(w),'M' if h[1]<0 else ('m' if h[0]>0 else 's'),k,z,h))
    out.sort(key=lambda t:t[0]); return out
def word(o): return ''.join(x[1] for x in o)
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def expi(A,t):
    l,U=np.linalg.eigh(A); return (U*np.exp(1j*t*l))@U.conj().T
def direction(rng):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); A=A+A.conj().T; return A/np.linalg.norm(A)
def same(o,p,dmax):
    """compares the critical points o, p of two close coins by continuity: 'ok', or the coins are (perhaps) not in the same component"""
    if len(o)!=len(p): return 'number'
    n=len(o); a=np.array([x[0] for x in o]); b=np.array([x[0] for x in p]); best=None
    for s in range(-1,2):
        d=np.abs(np.angle(np.exp(1j*(a-np.roll(b,-s))))).max()
        if best is None or d<best[0]: best=(d,s)
    q=[p[(i+best[1])%n] for i in range(n)]
    dk=max(np.abs(np.angle(np.exp(1j*np.add.outer(np.array([0,np.pi]),(x[2]-y[2]))))).max(1).min() for x,y in zip(o,q))
    dl=max(abs(np.angle(np.exp(1j*(x[0]-y[0])))) for x,y in zip(o,q))
    if any(x[1]!=y[1] for x,y in zip(o,q)): return 'type'
    return 'ok' if max(dk,dl)<=dmax else 'far'
