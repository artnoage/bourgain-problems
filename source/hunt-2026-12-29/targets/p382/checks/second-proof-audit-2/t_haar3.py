# leading order sum (9.8) for the same Phi1, Phi2, all words with |c_w|<=1e8, t up to 35; fit of the constant term
import numpy as np
from ps import *
def bump(z):
    z=np.asarray(z,float); out=np.zeros_like(z); m=np.abs(z)<1; out[m]=np.exp(1-1/(1-z[m]**2)); return out
x0,rx,c0,rc,d0,rd=1.9,1.3,0.9,0.5,0.3,0.8
y1,ry,c1,rc1,d1,rd1=-5.6,1.6,-0.2,0.9,-1.0,0.6
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(a+b)+0.5*(b-a)*x,0.5*(b-a)*w
u,w=gl(c1-rc1,c1+rc1,200); b=bump((u-c1)/rc1)*w; a0,bc,bs=b.sum(),(b*np.cos(u)).sum(),(b*np.sin(u)).sum()
u,w=gl(d0-rd,d0+rd,200); b=bump((u-d0)/rd)*w; g0,gc,gs=b.sum(),(b*np.cos(u)).sum(),(b*np.sin(u)).sum()
p=lambda xi: bump((xi-y1)/ry)*(a0+0.3*(bc*np.cos(2*xi)-bs*np.sin(2*xi)))
r=lambda et: bump((et-x0)/rx)*(g0+0.5*(gc*np.sin(3*et)+gs*np.cos(3*et)))
cc,cw=gl(c0-rc,c0+rc,200)
lX=np.linspace(np.log(0.1),np.log(2.5),4001); KX=np.array([(bump((-np.exp(l)/cc-d1)/rd1)*bump((cc-c0)/rc)/cc*cw).sum() for l in lX])
M=np.array([G[i] for i in range(4)]); L=np.arange(4); C=[];V=[]
while len(M):
    m=np.abs(M[:,1,0])<=1e8; M=M[m]; L=L[m]
    c=M[:,1,0]; val=p(M[:,0,0]/c)*r(-M[:,1,1]/c); k=val!=0; C.append(np.abs(c[k])); V.append(val[k])
    MM=[];LL=[]
    for i in range(4):
        k=L!=bar(i); MM.append(M[k]@G[i]); LL.append(np.full(k.sum(),i))
    M=np.concatenate(MM); L=np.concatenate(LL)
C=np.concatenate(C); V=np.concatenate(V); lc=np.log(C)
# mu integrals of p and r by the partition of level 11
M=np.array([G[i] for i in range(4)]); L=np.arange(4)
for _ in range(10):
    MM=[];LL=[]
    for i in range(4):
        k=L!=bar(i); MM.append(M[k]@G[i]); LL.append(np.full(k.sum(),i))
    M=np.concatenate(MM); L=np.concatenate(LL)
c=M[:,1,0]; wi=-M[:,1,1]/c; h=np.zeros(len(c))
for j in range(4):
    m=L==bar(j); mm=lab!=j; h[m]=(np.abs(wi[m][:,None]-X[mm][None,:])**(-2*delta)*mu[mm]).sum(1)
wt=np.abs(c)**(-2*delta)*h; pt=M[:,0,0]/c
u,w=gl(d1-rd1,d1+rd1,200); DD=(bump((u-d1)/rd1)*np.abs(u)**(2*delta-2)*w).sum(); CC=(bump((cc-c0)/rc)*cc**(2*delta-2)*cw).sum()
main=(2/np.pi)**2*(wt*p(pt)).sum()*DD*(wt*r(pt)).sum()*CC/kappa
print("main",main)
ts=np.arange(12,35.01,0.25)
q=np.array([np.exp((1-delta)*t)*2/np.pi**2*(V*np.interp(lc-t/2,lX,KX,left=0,right=0)/(C*np.exp(t/2))).sum()/main for t in ts])
for t,v in zip(ts[::8],q[::8]): print(t,round(v,4))
np.save('haar3.npy',np.array([ts,q]))
from t_fitR import R
for t0 in (12,18):
    s=ts>=t0
    for k in (1,2,3,4,6,8,10):
        A=[np.ones(s.sum())]
        for a,b in R[:k]: A+=[np.exp(a*ts[s])*np.cos(b*ts[s]),np.exp(a*ts[s])*np.sin(b*ts[s])]
        A=np.array(A).T; co=np.linalg.lstsq(A,q[s],rcond=None)[0]
        print("t>=",t0,k,"pairs: constant",round(co[0],5),"max residual",round(np.abs(A@co-q[s]).max(),5))
