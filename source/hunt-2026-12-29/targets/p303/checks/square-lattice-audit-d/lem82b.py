from fractions import Fraction as F
import pickle, itertools, numpy as np
from lem82 import gram,q3,s3
sols=pickle.load(open('sols82.pkl','rb'))
from scipy.optimize import linprog
stat={}
def add(k): stat[k]=stat.get(k,0)+1
def check(s,y1,z1,y2,z2,Sig):
    """exact: relations (8.7) and e^2, positivity; returns e^2"""
    m1,mu1,m2,mu2,nu=s
    t=2*z1+s3(y1); assert t==2*z2+s3(y2),('t',s,y1,z1,y2,z2)
    lhs=(nu-mu1)*s3(y1)+m1[0]*y1[0]+m1[2]*y1[2]+(nu-mu2)*s3(y2)+m2[0]*y2[0]+m2[2]*y2[2]
    assert lhs==2*nu*t,('rel',s,y1,z1,y2,z2,lhs,2*nu*t)
    e2=F(t*t)/2-q3(y1)-q3(y2)
    vals={'a1':y1[0],'b1':y1[1],'c1':y1[2],'h1':z1,'a2':y2[0],'b2':y2[1],'c2':y2[2],'h2':z2}
    assert all(vals[k]>=0 for k in Sig),('pos',s,vals)
    return e2,[vals[k] for k in ('a1','b1','c1','h1','a2','b2','c2','h2')]
def neg(s): return (tuple(-x for x in s[0]),-s[1],tuple(-x for x in s[2]),-s[3],-s[4])
def swap(s): return (s[2],s[3],s[0],s[1],s[4])
def positive_point_exists(s):
    """LP: is there a vector x in T_- with all pairings with Sigma_0 >= 1 ?  (necessary condition)"""
    m1,mu1,m2,mu2,nu=s
    # unknown (al1,be1,ga1,al2,be2,ga2,z1,z2)
    A=[[.5,1,.5,-.5,-1,-.5,1,-1],
       [ (nu-mu1)+m1[0]-2*nu*.5, 2*(nu-mu1)-2*nu, (nu-mu1)+m1[2]-nu, (nu-mu2)+m2[0]-nu*0, 2*(nu-mu2), (nu-mu2)+m2[2], 0,0]]
    # t from j=1: t = 2 z1 + s(y1); relation: sum[...] - 2 nu t = 0
    A[1]=[float(nu-mu1+m1[0]-2*nu),float(2*(nu-mu1)-4*nu),float(nu-mu1+m1[2]-2*nu),float(nu-mu2+m2[0]),float(2*(nu-mu2)),float(nu-mu2+m2[2]),float(-4*nu),0.]
    b=[(1,None)]*6+[((1,None) if mu1==0 else (None,None)),((1,None) if mu2==0 else (None,None))]
    r=linprog([0]*8,A_eq=np.array(A,float),b_eq=[0,0],bounds=b,method='highs')
    return r.status==0
fails=[]
rng=np.random.default_rng(0)
idx=rng.permutation(len(sols))
def recipe(s):
    m1,mu1,m2,mu2,nu=s
    if mu1==0 and mu2==0:
        Sig=('a1','b1','c1','h1','a2','b2','c2','h2'); mm=[m1[0],m1[2],m2[0],m2[2]]
        assert sum(x*x for x in mm)==4
        if min(mm)<=0<=max(mm):
            v=[0]*4
            if 0 in mm: v[mm.index(0)]=1
            else:
                p=mm.index(max(mm)); n=mm.index(min(mm)); v[p]=-mm[n]; v[n]=mm[p]
            t=2*sum(v)+2
            y1=(v[0],F(t-v[0]-v[1],2),v[1]); y2=(v[2],F(t-v[2]-v[3],2),v[3])
            return 'HH1',check(s,y1,0,y2,0,Sig),None
        if mm[0]<0:
            k,r,_=recipe(neg(s)); return k,r,_
        assert mm==[1,1,1,1]
        if nu<1: return 'HH-all1-nu<1',None,None
        return 'HH2',check(s,(0,nu-1,0),1,(2*nu,0,0),0,Sig),None
    if mu1!=0 and mu2!=0:
        if nu==0: return 'DD-nu0',None,None
        out=[]
        for j in (0,1):
            mu=(mu1,mu2)[j]; e2=-1+(nu-mu)**2/(2*nu*nu)
            # values: dual of b_j.  t from (8.7): sum = 2(nu-mu_j) = 2 nu t
            t=(nu-mu)/nu; y=[(0,0,0),(0,0,0)]; y[j]=(0,1,0); z=[F(t)/2,F(t)/2]; z[j]-=1
            r=check(s,y[0],z[0],y[1],z[1],('a1','b1','c1','a2','b2','c2')); assert r[0]==e2
            out.append(r)
        r=min(out,key=lambda r:r[0]); return 'DD',r,None
    if mu1==0: 
        k,r,_=recipe(swap(s)); return k,(r if r is None else (r[0],r[1][4:]+r[1][:4])),_
    mu=mu1; m2b=m2[1]; Sig=('a1','b1','c1','a2','b2','c2','h2')
    k=[nu-mu+m1[0],2*(nu-mu),nu-mu+m1[2],m2[0]-nu,m2[2]-nu]
    if all(x>0 for x in k) or all(x<0 for x in k): return 'DH-samesign',None,None
    # candidates: single zero entries or pairs of opposite signs
    cand=[]
    for i in range(5):
        if k[i]==0: v=[F(0)]*5; v[i]=F(1); cand.append(v)
    for i in range(5):
        for l in range(5):
            if k[i]>0>k[l]: v=[F(0)]*5; v[i]=-k[l]; v[l]=k[i]; cand.append(v)
    best=None
    for v in cand:
        t=v[3]+v[4]; y1=(v[0],v[1],v[2]); y2=(v[3],F(0),v[4]); z1=F(t-s3(y1))/2
        r=check(s,y1,z1,y2,F(0),Sig)
        if best is None or r[0]<best[0]: best=r
    return 'DH',best,None
cnt=0
for i in range(len(sols)):
    s=sols[i]
    k,r,_=recipe(s)
    if r is None:
        # the lemma's hypothesis should fail: no point with all positive values
        pe=positive_point_exists(s); add((k,'positive point exists' if pe else 'no positive point'))
        if pe and k!='DD-nu0': fails.append((k,s))
    else:
        add((k,'e2<0' if r[0]<0 else 'e2>=0'))
        if r[0]>=0: fails.append((k,s,r))
        if i%50==0:   # independent check of e^2 with the Gram matrix
            G=np.array(gram(s[0],s[1],s[2],s[3]),float); v=np.array(r[1],float); x,res,rk,sv=np.linalg.lstsq(G,v,rcond=1e-9)
            assert np.allclose(G@x,v,atol=1e-7) and abs(x@v-float(r[0]))<1e-6,(s,r)
for k in sorted(stat): print(k,stat[k])
print('fails',len(fails),fails[:5])
