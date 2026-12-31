# Haar form for q=1: direct evaluation of e^{(1-d)t} sum_{gamma in Gamma} int Phi1(gamma g a_t) Phi2(g) dg
# Phi1, Phi2 bump functions on SL2(R) which are neither even nor odd; k = gamma g a_t computed as a matrix product.
import numpy as np
from ps import *
def bump(z):
    out=np.zeros_like(z); m=np.abs(z)<1; out[m]=np.exp(1-1/(1-z[m]**2)); return out
# Phi2 in the chart (x,c,d), Phi1 in the chart (y,c,d)
x0,rx,c0,rc,d0,rd=1.9,1.3,0.9,0.5,0.3,0.8
y1,ry,c1,rc1,d1,rd1=-5.6,1.6,-0.2,0.9,-1.0,0.6
Phi2=lambda x,c,d: bump((x-x0)/rx)*bump((c-c0)/rc)*bump((d-d0)/rd)*(1+0.5*np.sin(3*x+d))
Phi1=lambda y,c,d: bump((y-y1)/ry)*bump((c-c1)/rc1)*bump((d-d1)/rd1)*(1+0.3*np.cos(y*2+c))
# measure mu by the partition into Lambda_w, |w|=N: mu(Lambda_w)=|c_w|^{-2 delta} h0(w^{-1}infty), point w(p)
def enum(T):            # all reduced words with |c_w|<=T (|c| grows along words by at least a fixed factor; prune with margin)
    lev=[(G[i],i) for i in range(4)]; out=[]
    M=np.array([G[i] for i in range(4)]); L=np.arange(4)
    while len(M):
        out.append(M[np.abs(M[:,1,0])<=T])
        MM=[];LL=[]
        for i in range(4):
            m=L!=bar(i); X2=M[m]@G[i]; keep=np.abs(X2[:,1,0])<=T*1.0
            MM.append(X2[keep]); LL.append(np.full(keep.sum(),i))
        M=np.concatenate(MM); L=np.concatenate(LL)
    return np.concatenate(out)
def level(N):
    M=np.array([G[i] for i in range(4)]); L=np.arange(4)
    for _ in range(N-1):
        MM=[];LL=[]
        for i in range(4):
            m=L!=bar(i); MM.append(M[m]@G[i]); LL.append(np.full(m.sum(),i))
        M=np.concatenate(MM); L=np.concatenate(LL)
    return M,L
M,L=level(10)
c=M[:,1,0]; winv=-M[:,1,1]/c
h0v=np.zeros(len(c))
for j in range(4):
    m=L==bar(j)          # w^{-1}infty in I_{bar last}
    xs=winv[m]; mm=lab!=j
    h0v[m]=(np.abs(xs[:,None]-X[mm][None,:])**(-2*delta)*mu[mm]).sum(1)
wt=np.abs(c)**(-2*delta)*h0v; pt=M[:,0,0]/c
print("total mass of the partition", wt.sum())
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(a+b)+0.5*(b-a)*x,0.5*(b-a)*w
cg,cw=gl(c1-rc1,c1+rc1,40); dg,dw=gl(d1-rd1,d1+rd1,40)
sel=np.abs(pt-y1)<ry
BR=2/np.pi*sum(wt[sel][i]*((Phi1(pt[sel][i],cg[:,None],dg[None,:])*np.abs(dg)[None,:]**(2*delta-2))*cw[:,None]*dw[None,:]).sum() for i in range(0,sel.sum()))
cg2,cw2=gl(c0-rc,c0+rc,40); dg2,dw2=gl(d0-rd,d0+rd,40)
sel=np.abs(pt-x0)<rx
BRs=2/np.pi*sum(wt[sel][i]*((Phi2(pt[sel][i],cg2[:,None],dg2[None,:])*np.abs(cg2)[:,None]**(2*delta-2))*cw2[:,None]*dw2[None,:]).sum() for i in range(0,sel.sum()))
main=BR*BRs/kappa
print("BR",BR,"BR*",BRs,"main",main)
ug,uw=gl(c1-rc1,c1+rc1,28); cg2,cw2=gl(c0-rc,c0+rc,28); dg2,dw2=gl(d0-rd,d0+rd,28)
U,C,D=np.meshgrid(ug,cg2,dg2,indexing='ij'); Wt=uw[:,None,None]*cw2[None,:,None]*dw2[None,None,:]
for t in [6,8,10,12,14,16,18,20,22,24]:
    tot=0; cnt=0
    W=enum(4*np.exp(t/2));
    ci=W[:,1,0]; sel=(np.abs(ci)>=0.02*np.exp(t/2))&(np.abs(-W[:,1,1]/ci-x0)<rx+0.5)&(np.abs(W[:,0,0]/ci-y1)<ry+0.5)
    for M0 in W[sel]:
        if abs(M0[1,0])<0.02*np.exp(t/2): continue
        for sg in (1,-1):
            m=sg*M0; cc,dd=m[1,0],m[1,1]
            x=-dd/cc+U/(cc*C*np.exp(t/2))
            # g=(xc, xd-1/c; c,d)
            a11=x*C; a12=x*D-1/C
            k12=(m[0,0]*a12+m[0,1]*D)*np.exp(-t/2); k21=(cc*a11+dd*C)*np.exp(t/2); k22=(cc*a12+dd*D)*np.exp(-t/2)
            val=(Phi1(k12/k22,k21,k22)*Phi2(x,C,D)/(abs(cc)*np.abs(C)*np.exp(t/2))*Wt).sum()*2/np.pi**2
            if val!=0: cnt+=1; tot+=val
    print(t,cnt,"quotient",np.exp((1-delta)*t)*tot/main,flush=True)
