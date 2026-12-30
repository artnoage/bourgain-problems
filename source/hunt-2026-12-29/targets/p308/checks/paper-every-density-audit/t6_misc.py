# Lemma 14, Lemma 30, (10.2), (10.4), (10.6)/(10.7), lazy walk, (A.3), counts of Section 9
import numpy as np, itertools, math
rng=np.random.default_rng(8)
# Lemma 14
bad=0;longest=0
for t in range(4000):
    n=rng.integers(6,14); D=np.zeros((n,n))
    # sparse symmetric with at most 4 off-diagonal neighbours, entries <=5
    deg=np.zeros(n,int)
    for _ in range(3*n):
        i,j=rng.integers(n,size=2)
        if i!=j and D[i,j]==0 and deg[i]<4 and deg[j]<4: D[i,j]=D[j,i]=rng.choice([1.0,rng.uniform(-5,5)]); deg[i]+=1;deg[j]+=1
    D+=np.diag(rng.uniform(-5,5,n))
    if abs(np.linalg.det(D))<1e-9: continue
    G=np.linalg.inv(D); ones=[(y,j) for y in range(n) for j in range(y) if D[y,j]==1.0]
    for y,j in ones:
        Y=set(np.nonzero(D[y])[0])|{y}; J=set(np.nonzero(D[j])[0])|{j}; P=Y|J
        # component of j in graph of large entries within P
        dist={j:0}; fr=[j]
        while fr:
            nf=[]
            for a in fr:
                for b in P:
                    if b not in dist and abs(G[a,b])>=1/625: dist[b]=dist[a]+1; nf.append(b)
            fr=nf
        if y not in dist: bad+=1
        else: longest=max(longest,dist[y])
print('Lemma 14: violations',bad,'longest shortest chain',longest)
# Lemma 30: exact probability for x!=y with uniform potentials (density r=1/(2w)); worst ratio P(|G|>t) t/(8 r)
worst=0
for t in range(400):
    w=10**rng.uniform(-1,1); r=1/(2*w); m=rng.normal(size=3)*10**rng.uniform(-1.5,1.5); T=10**rng.uniform(-2,3)*r
    N=200000; u=rng.uniform(-w,w,N)-m[0]; v=rng.uniform(-w,w,N)-m[1]; al=abs(m[2])
    P=np.mean(al/np.abs(u*v-al*al)>T); worst=max(worst,P*T/(8*r))
print('Lemma 30: max of P*t/(8 rho) over random examples',worst)
for d in (0.05,0.3,0.7,0.99):
    x=np.linspace(-1,1,4001); X,Y=np.meshgrid(x,x); print('  area',(X*Y>1-d).mean()*4,'formula',2*(d+(1-d)*np.log(1-d)),'bound',2*d*d)
# (10.2)
W=6
def rs(n): M=rng.normal(size=(n,n)); return M+M.T
Gm=rs(2*W)*3; Gh=np.linalg.solve(np.eye(2*W)-1j*Gm,Gm); a,b=slice(0,W),slice(W,2*W); I=np.eye(W)
R=(I-1j*Gm[a,a]+Gm[a,b]@np.linalg.solve(I-1j*Gm[b,b],Gm[b,a]))@Gh[a,b]@(I-1j*Gm[b,b]); print('(10.2) error',np.abs(R-Gm[a,b]).max())
# (10.4),(10.6)
W=5; J=np.zeros((W,W)); 
for i in range(W): J[i,(i+1)%W]=J[(i+1)%W,i]=1
def Hs(vs):
    n=len(vs); M=np.zeros((n*W,n*W))
    for k,v in enumerate(vs):
        M[k*W:(k+1)*W,k*W:(k+1)*W]=J+np.diag(v)
        if k+1<n: M[k*W:(k+1)*W,(k+1)*W:(k+2)*W]=M[(k+1)*W:(k+2)*W,k*W:(k+1)*W]=np.eye(W)
    return M
E=0.37; m,n=4,5; vs=rng.normal(size=(m+n,W))*2; blk=lambda G,i,j:G[(i-1)*W:i*W,(j-1)*W:j*W]
G=np.linalg.inv(Hs(vs)-E*np.eye((m+n)*W)); G1=np.linalg.inv(Hs(vs[:m])-E*np.eye(m*W)); G2=np.linalg.inv(Hs(vs[m:])-E*np.eye(n*W))
rhs=-blk(G1,1,m)@(np.eye(W)+blk(G,m+1,m+1)@blk(G1,m,m))@blk(G2,1,n); print('(10.4) error',np.abs(rhs-blk(G,1,m+n)).max())
A=np.eye(2*W)
for v in vs: A=np.block([[E*np.eye(W)-np.diag(v)-J,-np.eye(W)],[np.eye(W),np.zeros((W,W))]])@A
a=A[:W,:W]; print('(10.6) error',np.abs(np.linalg.inv(a)+blk(G,1,m+n)).max(),' (10.7):',np.linalg.svd(A)[1][W-1],'>=',1/np.linalg.norm(blk(G,1,m+n),2))
# lazy walk: exact mean of #{k: R_k=m}
for mm in (1,2,3,7):
    Q=np.zeros((mm,mm))
    for i in range(mm):
        Q[i,i]=.5
        if i>0: Q[i,i-1]=.25
        if i<mm-1: Q[i,i+1]=.25
    print('  m',mm,'mean time in interval from an end point',np.linalg.solve(np.eye(mm)-Q,np.ones(mm))[0],end=';')
print()
# counts of Section 9: number of boxes z+B_{3l} that contain a site, including the seam; number of excluded coarse points; candidate roots near a point
l=7
for W in range(9*l,9*l+2*l+1):
    ks=[k*l for k in range((W-1)//l+1)]; cyc=lambda a,b:min((a-b)%W,(b-a)%W)
    mult=max(sum(cyc(x,k)<=3*l for k in ks) for x in range(W)); B=len(ks)
    far=min((cyc(ks[i],ks[j]) for i in range(B) for j in range(B) if min((i-j)%B,(j-i)%B)>=9),default=None)
    if W in (9*l,9*l+1,9*l+6,10*l,11*l): print('W',W,'seam multiplicity',mult,'(<=8); min distance for index distance>=9:',far,'(>=8l=%d)'%(8*l))
for W in (200,201,207,213):
    ks=[k*l for k in range((W-1)//l+1)]; B=len(ks); cyc=lambda a,b:min((a-b)%W,(b-a)%W)
    print('W',W,'min distance for index distance>=9:',min(cyc(ks[i],ks[j]) for i in range(B) for j in range(B) if min((i-j)%B,(j-i)%B)>=9),'>=',8*l,' index distance>=8 only:',min(cyc(ks[i],ks[j]) for i in range(B) for j in range(B) if min((i-j)%B,(j-i)%B)>=8))
# (A.3): ||h_delta^* - h^*||_2 <= pi^2 alpha^{1/2}
def gstar(x,ints): # 1/2 int_F dy/(y-x-i0)
    re=0.5*sum(np.log(np.abs((b-x)/(a-x))) for a,b in ints); im=np.pi/2*sum(((x>a)&(x<b)) for a,b in ints); return re+1j*im
for t in range(5):
    k=rng.integers(1,6); p=np.sort(rng.uniform(-3,3,2*k)); F=[(p[2*i],p[2*i+1]) for i in range(k)]
    d=10**rng.uniform(-3,-0.7); G_=[]
    for a,b in F:
        for c,e in F:
            lo,hi=max(a,c-d),min(b,e-d)
            if lo<hi: G_.append((lo,hi))
    al=sum(b-a for a,b in F)-sum(b-a for a,b in G_)
    x=np.linspace(-60,60,4000001)+1e-9*np.pi; h=lambda I: np.pi*np.tanh(gstar(x,I)/2)
    print('  (A.3) lhs',np.sqrt(np.sum(np.abs(h(F)-h(G_))**2)*(x[1]-x[0])),'rhs',np.pi**2*np.sqrt(al))
