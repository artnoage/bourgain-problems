#!/usr/bin/env python3
"""Audit B: own implementation of the finite dimensional system of Section 15 (true harmonics), typed from the text."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
import numpy as np

D0=44
WEAK={9,11,19,21,23}; SW={33,39}; REG=set(range(D0))-WEAK-SW
PAT={'a':{24:-1,25:2,27:-2,28:1},'b':{4:-1,5:2,7:-2,8:1},'c':{37:-1,38:2,40:-2,41:1},'z':{14:1,15:-2,17:2,18:-1}}
L1={2:-1,8:1,14:1,24:-1,38:-1,42:1}
L2={35:1,37:-1,68:-1,76:1,81:1,87:-1}
L3={0:1,14:-1,15:-1,36:1,59:1,66:-1}
S0={0:1,3:-1,20:-1,29:1,33:1,39:-1}
S1={24:1,27:-1,28:-1,33:1,37:1,39:-1}
TENT={'A':{20:1,21:-2,23:2,24:-1},'B':{8:1,9:-2,11:2,12:-1},'P':{4:-1,9:1,11:1,21:-1,23:-1,28:1},'M':{4:1,9:-2,19:2,24:-1}}
GK={'A':-1.0,'B':-1.0,'P':0.5,'M':0.5}

def kind(n):
    r=n%D0
    return 'w' if r in WEAK else ('s' if r in SW else 'r')

def background():
    """K_0: neutral sextics in C_0 u C_1, no switch mode, weak content <=2, orthogonal to the 8 patterns; one of +-k."""
    N=2*D0; by={}
    for t in cwr(range(N),3): by.setdefault((sum(t),sum(x*x for x in t)),[]).append(t)
    out=[]
    for L in by.values():
        for i in range(len(L)):
            for j in range(i+1,len(L)):
                if set(L[i])&set(L[j]): continue
                k={}
                for x in L[i]: k[x]=k.get(x,0)+1
                for x in L[j]: k[x]=k.get(x,0)-1
                if any(kind(n)=='s' for n in k): continue
                if sum(abs(v) for n,v in k.items() if kind(n)=='w')>2: continue
                cl={}
                for n,v in k.items(): cl[(n//D0,kind(n))]=cl.get((n//D0,kind(n)),0)+v
                if any(cl.values()): continue
                if any(sum(v*p.get(n-c*D0,0) for n,v in k.items()) for p in PAT.values() for c in (0,1)): continue
                out.append(k)
    return out
K0=background()

class Sys:
    def __init__(s,m):
        s.m=m
        s.E=[j*D0+n for j in range(m+1) for n in range(D0) if n not in SW]+[m*D0+33,m*D0+39]
        s.pos={n:i for i,n in enumerate(s.E)}; s.dim=len(s.E)
        per=[]; seen=set()
        def add(k,sh):
            t=tuple(sorted((s.pos[n+sh],v) for n,v in k.items()))
            u=tuple((a,-b) for a,b in t)
            if t in seen or u in seen: return
            seen.add(t); per.append(dict(t))
        for j in range(m):
            for k in K0: add(k,j*D0)
        if m==0:
            for k in K0:
                if all(n<D0 for n in k): add(k,0)
        for j in range(m+1): add(L1,j*D0)
        for j in range(1,m+1): add(L2,(j-1)*D0); add(L3,(j-1)*D0)
        add(S0,m*D0); add(S1,m*D0)
        s.per=per
        s.tent=[{X:{s.pos[n+j*D0]:v for n,v in TENT[X].items()} for X in 'ABPM'} for j in range(m+1)]
        # N and projection onto H
        rows=[]
        for j in range(m+1):
            rows.append([1.0 if n//D0==j and kind(n)=='r' else 0.0 for n in s.E])
            rows.append([1.0 if n//D0==j and kind(n)=='w' else 0.0 for n in s.E])
        rows.append([1.0 if kind(n)=='s' else 0.0 for n in s.E])
        rows.append([float(n%2) for n in s.E]); rows.append([1.0*n for n in s.E]); rows.append([1.0*n*n for n in s.E])
        A=np.array(rows); A/=np.linalg.norm(A,axis=1)[:,None]
        q,_=np.linalg.qr(A.T); s.Nq=q
        # V_1 basis (z,y_0..y_m)
        s.B1=np.array([s.v(1,[0]*(m+1))]+[s.v(0,[1 if i==j else 0 for i in range(m+1)]) for j in range(m+1)],float)
        q1,_=np.linalg.qr(s.B1.T); s.V1q=q1
    def v(s,z,y):
        """v(z,y) of (15.14), y=(y_0..y_m), y_{m+1}=0; works with Fractions"""
        m=s.m; y=list(y)+[0]; out=[0]*s.dim
        for j in range(m+1):
            tz=z*Fr(1,2**j) if isinstance(z,(int,Fr)) else z*2.0**-j
            co={'a':y[j+1]-y[j],'b':y[j+1]+y[j]-tz,'c':y[j+1],'z':tz}
            for q,p in PAT.items():
                for n,x in p.items(): out[s.pos[n+j*D0]]+=co[q]*x
        return out
    def theta(s,x):
        th=[Fr(x)]
        for j in range(s.m+1): th.append(min(th[j],Fr(1,2**j)-th[j]))
        return th          # theta_0..theta_{m+1}
    def projH(s,x): return x-s.Nq@(s.Nq.T@x)
    def projV1(s,x): return s.V1q@(s.V1q.T@x)

if __name__=="__main__":
    print("|K0| up to sign:",len(K0))
    for m in (1,2,3,5,8):
        S=Sys(m)
        # own checks of (15.16),(15.17),(15.24),(D1)-(D4) in exact arithmetic
        import random
        random.seed(m)
        for _ in range(3):
            z=Fr(random.randint(-9,9),7); y=[Fr(random.randint(-9,9),5) for _ in range(m+1)]; v=S.v(z,y); yy=y+[Fr(0)]
            assert all(sum(c*v[i] for i,c in k.items())==0 for k in S.per)
            for j in range(m+1):
                a=yy[j+1]-yy[j]; b=yy[j+1]+yy[j]-z*Fr(1,2**j)
                pr=[sum(c*v[i] for i,c in S.tent[j][X].items()) for X in 'ABPM']
                assert pr==[a,b,a+b,a-b]
        N=2**(m-1)
        for i in range(N+1):
            th=S.theta(Fr(i,2**m)); assert th[m+1]==0
            v=S.v(Fr(1),th[:m+1]); nv=sum(t*t for t in v); assert 10<=nv<=30
            assert all((2**m*t).denominator==1 for t in v)
            assert v[S.pos[38]]==2*th[1]
            for j in range(m+1):
                be=abs(Fr(1,2**j)-2*th[j]); pr=[sum(c*v[q] for q,c in S.tent[j][X].items()) for X in 'ABPM']
                assert (pr[0]==0 if th[j]<=Fr(1,2**(j+1)) else pr[1]==0)
                assert sorted(map(abs,pr[:2]))==[0,be] and abs(pr[2])==be==abs(pr[3])
                assert all(abs(v[q])<=be for X in 'ABPM' for q in S.tent[j][X])
                assert all(abs(v[S.pos[j*D0+n]])<=2*Fr(1,2**j) for n in REG)
        # orthogonality and spectral gap
        K=np.zeros((len(S.per),S.dim))
        for r,k in enumerate(S.per):
            for a,c in k.items(): K[r,a]=c
        G=K.T@K; ev=np.linalg.eigvalsh(G); nul=int((ev<1e-8).sum())
        print("m=%d |E|=%d |K_per|=%d null=%d expected=%d gap=%.3e gap*(m+1)^4=%.2f; exact checks of (15.16),(15.17),(15.24),(D1),(D3),(D4) ok"%(m,S.dim,len(S.per),nul,(2*(m+1)+4)+(m+2),ev[nul],ev[nul]*(m+1)**4))
