"""Test only: checks for the note. (A) The table of 6.4 for all words (6.3), N = 8-(i+j+i'+j') and the steps sig/2 of kappa (9.2, Step 4).
(B) Lemma 8.2: the vector e of the proof for all integer patterns with |m| <= 3 that satisfy (8.6)."""
import numpy as np, itertools
from fractions import Fraction as Fr
sig=1
def T(v,s=1): # a + s*sig*<v,a>v , <a,b>=a0*b1-a1*b0
    v=np.array(v); return np.eye(2,dtype=int)+s*sig*np.outer(v,[-v[1],v[0]])
def eig(c):
    out=[]
    for l in (1,-1):
        m=c-l*np.eye(2,dtype=int); r=m[0] if m[0].any() else m[1]; v=np.array([-r[1],r[0]]); v=v//np.gcd(*v); out.append(v)
    return out
ip=lambda a,b:int(a[0]*b[1]-a[1]*b[0])
d0=np.array([1,0])
def typ(c):
    d=c@d0; n=ip(d0,d)
    if n==0: return ('N' if d[0]==1 else 'G'),n
    return {1:'O',2:'D'}[abs(n)]+('+' if n*sig>0 else '-'),n
def run(i,j,i2,j2):
    w='s'+'se'*i+'ee'+'es'*j+'s'+'s'+'se'*i2+'ee'+'es'*j2+'s'
    # start in N: c d0 = d0
    c=np.array([[1,0],[0,-1]]); c0=c.copy(); tr=[]
    for l in w:
        r,v=eig(c); a=r if l=='e' else v; c=T(a)@c; assert (c@c==np.eye(2)).all(); tr.append((l,)+typ(c)+(Fr(int(c[0,0]),int(c[1,0])) if c[1,0] else None,))
    N=8-(i+j+i2+j2); return tr,(c==T(d0,-N)@c0@T(d0,N)).all(),w
bad=0
for t in itertools.product(range(5),repeat=4):
    if sum(t)<=4:
        tr,ok,w=run(*t); bad+=not ok
        for a,b in zip(tr,tr[1:]):
            if a[3] is not None and b[3] is not None: assert b[3]-a[3]==Fr(sig,2),(a,b)
print("(A) words for which the table does not close up:",bad," example:",[x[1] for x in run(1,1,0,0)[0]])
# (B)
A3=np.array([[2,-1,0],[-1,2,-1],[0,-1,2]]); 
def gram(m,mu):
    G=np.zeros((8,8)); G[:3,:3]=-A3; G[4:7,4:7]=-A3; M=np.array(list(m[0])+[mu[0]]+list(m[1])+[mu[1]],float)
    G[3,3]=G[7,7]=-.5; G[3,1]=G[1,3]=G[7,5]=G[5,7]=1; G[3,7]=G[7,3]=.5
    return G+.5*np.outer(M,M)
from scipy.optimize import linprog
def test(m,mu):
    G=gram(m,mu); w,Q=np.linalg.eigh(G); 
    if (abs(w)>1e-9).sum()!=6: return None
    ker=Q[:,abs(w)<1e-9]; Gp=np.linalg.pinv(G,rcond=1e-10)
    # feasibility of positive x: values x_i>0 (all 8), ker^T x=0
    r=linprog(np.zeros(8),A_eq=ker.T,b_eq=np.zeros(2),bounds=[(1,None)]*8)
    if r.status!=0: return 'no x with all pairings positive'
    idx=[0,1,2,4,5,6]+[3]*(mu[0]==0)+[7]*(mu[1]==0); m1,m2=np.array(m[0]),np.array(m[1]); nu=mu[0]+(m1[0]+2*m1[1]+m1[2])/2
    s=lambda y:y[0]+2*y[1]+y[2]
    val=None
    def mk(y1,y2,z1,z2): return np.array(list(y1)+[z1]+list(y2)+[z2],float)
    if mu==(0,0):
        f=[m1[0],m1[2],m2[0],m2[2]]
        if 0 in f or min(f)<0<max(f):
            a=np.zeros(4)
            if 0 in f: a[f.index(0)]=1
            else: p=int(np.argmax(f));q=int(np.argmin(f)); a[p]=-f[q]; a[q]=f[p]
            t=10+sum(a); val=mk((a[0],(t-a[0]-a[1])/2,a[1]),(a[2],(t-a[2]-a[3])/2,a[3]),0,0)
        else:
            n=abs(nu); assert n>=1; val=mk((0,n-1,0),(2*n,0,0),1,0)
    elif mu[0] and mu[1]:
        if nu==0: return 'L_J /= T_-'
        for i in (1,5):
            S=[0,1,2,4,5,6]; Gi=np.linalg.inv(G[np.ix_(S,S)]); j=S.index(i)
            if Gi[j,j]<-1e-12: 
                co=Gi[:,j]; e=np.zeros(8); e[S]=co; val=G@e; break
        assert val is not None,(m,mu)
    elif mu[1]==0:
        k=np.array([nu-mu[0]+m1[0],2*(nu-mu[0]),nu-mu[0]+m1[2],m2[0]-nu,m2[2]-nu]); assert not (k>0).all() and not (k<0).all(),(m,mu)
        y=np.zeros(5)
        if m2[1]==0:
            if k[3]==0: y[3]=1
            elif k[1]==0: y[1]=1
            else: y[1]=1; q=3 if k[3]*k[1]<0 else 4; y[q]=-k[1]/k[q]
        else:
            z=[i for i in range(5) if k[i]==0]
            if z: y[z[0]]=1
            else: p=int(np.argmax(k));q=int(np.argmin(k)); y[p]=-k[q]; y[q]=k[p]
        t=y[3]+y[4]; val=mk(y[:3],(y[3],0,y[4]),(t-s(y[:3]))/2,0)
    else: return 'mu_1 = 0, mu_2 /= 0: by symmetry'
    assert abs(ker.T@val).max()<1e-7,(m,mu,ker.T@val); assert min(val[idx])>-1e-9; e2=val@Gp@val; assert e2<-1e-9,(m,mu,e2)
    return 'vector e is correct'
from collections import Counter
R=Counter(); B=3
rng=range(-B,B+1)
for a1,b1,c1,a2,b2,c2 in itertools.product(rng,repeat=6):
    # nu = mu_j + s_j/2, sum rule
    s1=a1+2*b1+c1; s2=a2+2*b2+c2
    if (s1-s2)%2: continue
    F=(a1*a1+c1*c1+a2*a2+c2*c2)/2+(s1*s1+s2*s2)/4   # = 2+2nu^2
    n2=(F-2)/2
    if n2<0: continue
    n=round(2*np.sqrt(n2))/2
    if abs(n*n-n2)>1e-9: continue
    for nu in {n,-n}:
        u1=nu-s1/2;u2=nu-s2/2
        if u1!=int(u1) or u2!=int(u2): continue
        R[test(((a1,b1,c1),(a2,b2,c2)),(int(u1),int(u2)))]+=1
print('(B) patterns:'); [print('  ',k,v) for k,v in R.items()]
