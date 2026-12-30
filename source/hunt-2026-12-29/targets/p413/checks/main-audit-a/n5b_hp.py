# N5b: Lemma 5.1 at M=80 in 70-digit arithmetic, near-resonant energy |S-E| ~ e^{-M^b/2}
import mpmath as mp, numpy as np, scipy.linalg as sl
mp.mp.dps=70
rng=np.random.default_rng(8)
w=(mp.sqrt(5)-1)/2; g3=1/20; b=.95
def refine(x,lam,box,idx,e0,u0):
    n=range(-box,box+1); V=[mp.cos(2*mp.pi*(x+k*w)) for k in n]; h=mp.mpf(1)/lam; out=[];N=len(V)
    for i in idx:
        e=mp.mpf(float(e0[i])); u=[mp.mpf(float(t)) for t in u0[:,i]]
        for it in range(4):
            sft=e+mp.mpf(10)**(-60 if it==3 else -40)
            # solve (T-sft)v=u (Thomas; pivots do not vanish generically)
            c=[0]*N; dd=[0]*N; p=V[0]-sft; c[0]=h/p; dd[0]=u[0]/p
            for k in range(1,N):
                p=V[k]-sft-h*c[k-1]; c[k]=h/p; dd[k]=(u[k]-h*dd[k-1])/p
            v=[0]*N; v[-1]=dd[-1]
            for k in range(N-2,-1,-1): v[k]=dd[k]-c[k]*v[k+1]
            nr=mp.sqrt(sum(t*t for t in v)); u=[t/nr for t in v]
            e=sum(V[k]*u[k]**2 for k in range(N))+2*h*sum(u[k]*u[k+1] for k in range(N-1))
        out.append((e,u))
    return V,out
import time
M=80; box=M+30
for lam in (400,):
  for rep in range(3):
    t0=time.time()
    x=mp.mpf(rng.uniform()); y=mp.mpf(rng.uniform()); nf=np.arange(-box,box+1)
    R=[]
    for z in (x,y):
        e0,u0=sl.eigh_tridiagonal(np.cos(2*np.pi*(float(z)+nf*float(w))),np.full(2*box,1/lam)); p=abs(u0[box]); idx=np.argsort(-p)[:41]
        R.append(refine(z,lam,box,idx,e0,u0))
    (V1,m1),(V2,m2)=R
    i0,j0=max(((i,j) for i in range(41) for j in range(41)),key=lambda t:abs(m1[t[0]][1][box]*m2[t[1]][1][box]))
    E=m1[i0][0]+m2[j0][0]+mp.exp(-mp.mpf(M)**b/2)*mp.mpf('1.01')
    G=np.array([[m1[i][1][box]*m2[j][1][box]/(m1[i][0]+m2[j][0]-E) for j in range(41)] for i in range(41)],dtype=object)
    chi=[1 if abs(k)<=M else 0 for k in nf]
    A=np.array([[m1[i][1][k]*chi[k] for i in range(41)] for k in range(2*box+1)],dtype=object); B=np.array([[m2[j][1][k]*chi[k] for j in range(41)] for k in range(2*box+1)],dtype=object)
    gg=A.dot(G).dot(B.T)
    r=np.array([[ (V1[a]+V2[c]-E)*gg[a,c] for c in range(2*box+1)] for a in range(2*box+1)],dtype=object)
    h=mp.mpf(1)/lam; r[1:]+=h*gg[:-1]; r[:-1]+=h*gg[1:]; r[:,1:]+=h*gg[:,:-1]; r[:,:-1]+=h*gg[:,1:]; r[box,box]-=1
    nr=mp.log(mp.sqrt(sum(t*t for t in r.ravel()))); ng=mp.log(mp.sqrt(sum(t*t for t in gg.ravel())))
    print('lam',lam,'log residual',mp.nstr(nr,6),'(needed <= %.1f)'%(-4*g3*M),'log|g|',mp.nstr(ng,6),'(allowed %.2f)'%(M**b/2),'time %.0f'%(time.time()-t0),flush=True)
