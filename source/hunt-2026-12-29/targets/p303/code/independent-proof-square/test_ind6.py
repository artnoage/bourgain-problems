"""End-to-end test of Lemma 6.1, (6.14) and of the table for Phi_3,Phi_4,Phi_5: I(t)=int_{-1}^{1} (A'+D)^{-*} G (A'+D)^{-1} ds for real t>0,
D=diag(d1 l1,d2 l2), l1=log(s), l2=log(s-t) (boundary values from Im s>0), is computed with 100 digits for t=10^-20..10^-70 and
(I(t)-I(0))/(2 pi t) is fitted with const+sum_{k>=3} Phi_k L^-k, L=log t."""
from mpmath import *
import time,sys
mp.dps=100
def Fm(l1,l2,A,G,d):
    a=A[0,0]+d[0]*l1; b=A[0,1]; c=A[1,0]; e=A[1,1]+d[1]*l2; D=a*e-b*c; N=((e/D,-b/D),(-c/D,a/D))
    out=[]
    for i in (0,1):
        for j in (0,1): out.append(sum(conj(N[p][i])*G[p,q]*N[q][j] for p in (0,1) for q in (0,1)))
    return out
xs=None
def nodes(n=70):
    global xs
    if xs is None: xs=calculus.quadrature.GaussLegendre(mp).calc_nodes(6,int(mp.prec*1.1))
    return xs
def quadv(f,pts):
    tot=[mpf(0)]*4
    for a,b in zip(pts[:-1],pts[1:]):
        h=(b-a)/2; m=(a+b)/2
        for x,w in nodes():
            v=f(m+h*x); tot=[p+w*h*q for p,q in zip(tot,v)]
    return tot
def I(t,A,G,d):
    pi_=1j*pi; Y=mpf(240)
    def grid(a,b,st=mpf(5)):
        n=int(ceil((b-a)/st)); return [a+(b-a)*k/n for k in range(n+1)]
    L=-log(t) if t>0 else None; tot=[mpf(0)]*4
    e1=lambda y,l1,l2: [exp(-y)*z for z in Fm(l1,l2,A,G,d)]
    if t==0:
        R=quadv(lambda y: e1(y,-y,-y),grid(mpf(0),Y)); Lf=quadv(lambda y: e1(y,-y+pi_,-y+pi_),grid(mpf(0),Y)); return [a+b for a,b in zip(R,Lf)]
    # s=t+e^-y, 0<y ; upper limit s=1: y0=-log(1-t)
    y0=-log(1-t); R=quadv(lambda y: e1(y,log(t+exp(-y)),-y),grid(y0,L-3)+grid(L-3,L+3,mpf(2))[1:]+grid(L+3,L+Y)[1:])
    Lf=quadv(lambda y: e1(y,-y+pi_,log(t+exp(-y))+pi_),grid(mpf(0),L-3)+grid(L-3,L+3,mpf(2))[1:]+grid(L+3,L+Y)[1:])
    # 0<s<t : s=t e^-y (0<s<t/2) and s=t-t e^-y
    g=grid(log(mpf(2)),log(mpf(2))+4,mpf(2))+grid(log(mpf(2))+4,Y)[1:]
    M1=quadv(lambda y: e1(y,-L-y,-L+log(1-exp(-y))+pi_),g); M2=quadv(lambda y: e1(y,-L+log(1-exp(-y)),-L-y+pi_),g)
    return [a+b+t*(c+e) for a,b,c,e in zip(R,Lf,M1,M2)]
T3={(0,1,1,0):1j/mpf(3)}
def tables():
    p=pi; T4={(0,1,1,0):-p/2+1j,(0,1,1,1):1j/mpf(4),(0,1,2,0):1j/mpf(2),(0,2,1,0):1j/mpf(2),(1,1,1,0):1j/mpf(4)}
    T5={(0,1,1,0):-2*p-7j*p**2/15+4j,(0,1,1,1):-2*p/5+1j,(0,1,2,0):-4*p/5+2j,(0,2,1,0):-6*p/5+2j,(1,1,1,0):-3*p/5+1j,(0,1,1,2):1j/mpf(5),(0,1,2,1):2j/mpf(5),(0,1,3,0):3j/mpf(5),
        (0,2,1,1):2j/mpf(5),(0,2,2,0):4j/mpf(5),(0,3,1,0):3j/mpf(5),(1,1,2,0):2j/mpf(5),(1,2,1,0):2j/mpf(5),(2,1,1,0):1j/mpf(5)}
    out=[]
    for T in (T3,T4,T5):
        U=dict(T)
        for (p1,p2,q1,q2),v in T.items(): U[(q1,q2,p1,p2)]=conj(v)
        out.append(U)
    return out
def Phis(A,G,d):
    """series of (A^*+Dbar(m))^-1 G (A+D(l))^-1; words"""
    def ser(n=3):
        out=[]
        for a in (0,1):
            P=[(a,(a,),1/d[a])]
            for deg in range(1,n+1):
                out+=[(a,e,w,c) for (e,w,c) in P]; P=[(e2,w+(e2,),-c*A[e,e2]/d[e2]) for (e,w,c) in P for e2 in (0,1)]
        return out
    R=ser(); T=tables(); out=[[mpc(0)]*4 for _ in T]
    for (a,e,w,c) in R:           # left factor = (right factor)^* : entry (e,a) with conj(c), word in m
        for (g,h,w2,c2) in R:
            if len(w)+len(w2)>4: continue
            # N_{a e}=c l^-w ; (N^*)_{e a}=conj(c) m^-w ; entry (i,j)=sum (N^*)_{i p} G_{pq} N_{q j}: i=e,p=a,q=g,j=h
            key=(w.count(0),w.count(1),w2.count(0),w2.count(1))
            for k in range(3):
                if key in T[k]: out[k][2*e+h]+=conj(c)*G[a,g]*c2*T[k][key]
    return out
if __name__=='__main__':
    cases=[('both real',(mpf('-0.31'),mpf('-0.22'))),('both imaginary',(mpc(0,'0.27'),mpc(0,'-0.35')))]
    A=matrix([[mpc('0.9','0.2'),mpc('0.3','-0.4')],[mpc('-0.2','0.5'),mpc('1.1','-0.3')]]); G=matrix([[mpf('1.2'),mpc('0.5','0.3')],[mpc('0.5','-0.3'),mpf('0.8')]])
    for nme,d in cases[int(sys.argv[1]) if len(sys.argv)>1 else 0:]:
        if nme=='both imaginary': A[0,0]+=1; A[1,1]+=1      # keeps Re M>0 on both sides of s=0, as (0.1) requires
        T=time.time(); I0=I(mpf(0),A,G,d); ks=[20+4*j for j in range(13)]; n=len(ks); B=matrix(n,4); Mx=matrix(n,n)
        for r,k in enumerate(ks):
            t=mpf(10)**(-k); It=I(t,A,G,d); L=log(t)
            for c in range(4): B[r,c]=(It[c]-I0[c])/t/(2*pi)
            Mx[r,0]=1
            for j in range(1,n): Mx[r,j]=(L/50)**(-(j+2))
        P=Phis(A,G,d); print(nme,'time %.0f'%(time.time()-T))
        for c in range(4):
            x=lu_solve(Mx,B[:,c]); print('  entry',(c//2+1,c%2+1),*['Phi_%d: fit %s table %s |'%(3+k,nstr(x[1+k]/mpf(50)**(-(3+k)),7),nstr(P[k][c],7)) for k in range(3)],flush=True)
