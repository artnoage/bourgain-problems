# End-to-end check of the algebra of Sections 5.1/5.2 for a genuine truncated cubic equation (N=2, Xi=id):
# potential V=V1-2 sum v_i cos 2ix, Dirichlet eigenfunctions, P=mu/2 int |u|^4, variables (5.2), H_0=(5.3), iteration of 4.5,
# torus q'=(5.9). Checked in the ORIGINAL complex coordinates: i qdot_j=dH/dqbar_j along theta+t omega, and the actions (Prop. 5.2(e)).
import numpy as np
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
mp.mp.dps=110
src=open('t7_kam_toy.py').read()
# --- eigenfunctions by Galerkin with 60 sines (double precision is enough: any symmetric quartic form is admissible, H is then taken as exact)
n=60
v=[0.011,-0.007]; V1=lambda x:0.02*np.sign(x-1.0)
xg,wg=np.polynomial.legendre.leggauss(400)
def quad(f): 
    s1=0
    for lo,hi in ((0,1.0),(1.0,np.pi)):
        x=(hi-lo)/2*xg+(hi+lo)/2; s1=s1+(hi-lo)/2*np.tensordot(wg,f(x),axes=(0,0))
    return s1
phi=lambda x: np.sqrt(2/np.pi)*np.sin(np.outer(x,np.arange(1,n+1)))
V=lambda x: V1(x)-2*(v[0]*np.cos(2*x)+v[1]*np.cos(4*x))
Mx=quad(lambda x: phi(x)[:,:,None]*phi(x)[:,None,:]*V(x)[:,None,None])+np.diag(np.arange(1,n+1)**2.)
ev_,U=np.linalg.eigh(Mx); U=U*np.sign(np.diag(U))
psi=lambda x: phi(x)@U[:,:2]
c4={}
for a in range(5):       # int psi1^a psi2^(4-a)
    c4[a]=mp.mpf(float(quad(lambda x: psi(x)[:,0]**a*psi(x)[:,1]**(4-a))))
print("eigenvalues",ev_[:2],"quartic coefficients",[float(c4[a]) for a in range(5)])
N=2; I=[mp.mpf('0.8'),mp.mpf(2)**-8]; vs=mp.mpf(2)**-12; mu=mp.mpf(2)**-75
lam=[mp.mpf(float(ev_[0])),mp.mpf(float(ev_[1]))]
# P as polynomial in q,qbar: mu/2 (sum q_i psi_i)^2 (sum qb_i psi_i)^2
PN={}
for i1 in range(2):
    for i2 in range(2):
        for i3 in range(2):
            for i4 in range(2):
                al=(int(i1==0)+int(i2==0),int(i1==1)+int(i2==1)); be=(int(i3==0)+int(i4==0),int(i3==1)+int(i4==1))
                PN[(al,be)]=PN.get((al,be),mp.mpf(0))+mu/2*c4[al[0]+be[0]]
DEGY=4
def binser(d):   # (1+vs y)^{d/2} up to DEGY
    return [mp.binomial(mp.mpf(d)/2,k)*vs**k for k in range(DEGY+1)]
H1={}
for (al,be),co in PN.items():
    l=tuple(be[j]-al[j] for j in range(2)); d=[al[j]+be[j] for j in range(2)]
    f=co*mp.fprod([I[j]**(mp.mpf(d[j])/2) for j in range(2)])/vs
    b0,b1=binser(d[0]),binser(d[1])
    for k0 in range(DEGY+1):
        for k1 in range(DEGY+1-k0):
            x=f*b0[k0]*b1[k1]
            if x!=0: H1[(l,(k0,k1))]=H1.get((l,(k0,k1)),mp.mpf(0))+x
z=(0,0)
H1={k:mp.mpc(x) for k,x in H1.items() if k!=(z,z)}
R0={k:x for k,x in H1.items() if sum(k[1])<=1}; Q0={k:x for k,x in H1.items() if sum(k[1])>=2}
# --- run the iteration
pre=src[src.index("CUT="):src.index("m0=12; ms=[m0]")].replace("DEG=5","DEG=4").replace("CUT=mp.mpf(2)**(-330)","CUT=mp.mpf(2)**(-300)")
exec(pre)
S=Sys(N,I,[mp.mpf(1)]*N,[mp.mpf(1)]*N)
m0=12; ms=[m0]
for k in range(12): ms.append(-((-5*ms[-1])//4))
om=list(lam); e=max(abs(x) for x in R0.values())
body=src[src.index("z2=(0,0)"):src.index("# torus")]
body=body.replace("range(6)","range(5)")
exec(body)
A0=[{k:v_ for k,v_ in A[j].items() if sum(k[1])==0} for j in range(N)]; B0=[{k:v_ for k,v_ in B[j].items() if sum(k[1])==0} for j in range(N)]
def evs(G,th): return mp.fsum([v_*mp.e**(mp.mpc(0,sum(l[j]*th[j] for j in range(N)))) for (l,m),v_ in G.items()])
def qmap(th):
    return [mp.sqrt(I[j]*(1+vs*mp.re(evs(B0[j],th))))*mp.e**(mp.mpc(0,-(th[j]+mp.re(evs(A0[j],th))))) for j in range(N)]
def grad(G,th): return [evs({(l,m):v_*mp.mpc(0,l[i]) for (l,m),v_ in G.items()},th) for i in range(N)]
def dq(th):       # matrix d q_j/d theta_i
    out=[]
    for j in range(N):
        b=mp.re(evs(B0[j],th)); gb=[mp.re(x) for x in grad(B0[j],th)]; ga=[mp.re(x) for x in grad(A0[j],th)]
        qj=mp.sqrt(I[j]*(1+vs*b))*mp.e**(mp.mpc(0,-(th[j]+mp.re(evs(A0[j],th)))))
        out.append([qj*(vs*gb[i]/(2*(1+vs*b))-mp.mpc(0,(1 if i==j else 0)+ga[i])) for i in range(N)])
    return out
def dHdqb(q):
    qb=[mp.conj(x) for x in q]; r=[lam[j]*q[j] for j in range(N)]
    for (al,be),co in PN.items():
        for j in range(N):
            if be[j]:
                b2=list(be); b2[j]-=1
                r[j]+=co*be[j]*mp.fprod([q[i]**al[i]*qb[i]**b2[i] for i in range(N)])
    return r
worst=mp.mpf(0)
for t in range(4):
    th=[mp.mpf(random.uniform(0,6.28)) for _ in range(N)]
    q=qmap(th); D=dq(th); r=dHdqb(q)
    for j in range(N): worst=max(worst,abs(mp.mpc(0,1)*sum(w[i]*D[j][i] for i in range(N))-r[j]))
print("log2 mu:",mp.nstr(mp.log(mu,2),5)," residual of i qdot=dH/dqbar on q'(theta+t omega), log2:",mp.nstr(mp.log(worst,2),6))
print("omega-lambda, log2:",[mp.nstr(mp.log(abs(w[j]-lam[j]),2),6) for j in range(N)])
MQ=32
for j in range(N):
    oth=mp.mpf(random.uniform(0,6.28)); acc=mp.mpf(0)
    for k in range(MQ):
        th=[oth]*N; th[j]=2*mp.pi*k/MQ
        q=qmap(th); D=dq(th)
        acc+=mp.im(mp.fsum([mp.conj(q[i])*D[i][j] for i in range(N)]))
    acc=-acc/MQ
    print("action",j+1,": |action/I_j - 1|, log2:",mp.nstr(mp.log(abs(acc/I[j]-1)+mp.mpf(2)**-400,2),6),
          "  variation of |q_j|^2/I_j over the torus, log2:",mp.nstr(mp.log(vs*max(abs(x) for x in B0[j].values()),2),6))
