# Lemma 17Z: combinatorics (exact) and remark 11.1 item 1 (free Laplacian on [0,D), even and odd D)
import itertools, numpy as np
bad=0; cnt=0; mxr=0
for N in range(4,15):
    for L in list(range(N+1,N+12))+[3*N+1]:
        h=N//2; out=0; mult={}
        for m1 in range(L):
            for m2 in range(L):
                w=(m1-h,m2-h)
                if w[0]<0 or w[1]<0 or w[0]+N>L or w[1]+N>L: out+=1; continue
                pairs=[]
                for u in range(N):
                    for (q,qq) in (((w[0],w[1]+u),(w[0]-1,w[1]+u)),((w[0]+N-1,w[1]+u),(w[0]+N,w[1]+u)),((w[0]+u,w[1]),(w[0]+u,w[1]-1)),((w[0]+u,w[1]+N-1),(w[0]+u,w[1]+N))):
                        if 0<=qq[0]<L and 0<=qq[1]<L:
                            pairs.append((q,qq)); mult[qq]=mult.get(qq,0)+1
                            d=max(abs(m1-q[0]),abs(m2-q[1]))
                            if d<N/2-1: bad+=1
                if len(pairs)>4*N: bad+=1
        if out>2*(N-1)*L: bad+=1; print("out",N,L,out)
        if mult and max(mult.values())>4*N: bad+=1
        mxr=max(mxr,out/(2*N*L)); cnt+=1
print("Lemma 17Z combinatorics: (N,L) pairs",cnt,"violations",bad,"max #{Q_m not inside}/(2NL)",mxr)
# item 1 of 11.1: row n_2=0.. of resonant sites (v=e there), other rows lambda*|v-e|~lambda
rng=np.random.default_rng(1)
for D in (6,7,8,9,10,11):
    for lam in (1e2,1e4,1e6):
        n=D*D; A=np.zeros((n,n)); ix=lambda i,j:i*D+j
        row=D//2
        for i in range(D):
            for j in range(D):
                A[ix(i,j),ix(i,j)]=0 if j==row else lam*rng.choice([-1,1])*rng.uniform(0.5,2)
                if i+1<D: A[ix(i,j),ix(i+1,j)]=A[ix(i+1,j),ix(i,j)]=1
                if j+1<D: A[ix(i,j),ix(i,j+1)]=A[ix(i,j+1),ix(i,j)]=1
        G=np.linalg.inv(A); s=[ix(i,row) for i in range(D)]
        far=max(abs(G[s[i],s[k]]) for i in range(D) for k in range(D) if abs(i-k)>=D-2)
        print("D=%d lambda=%.0e  ||G||=%.3g  max|G(m,n)| on the row, |m-n|>=D-2: %.3g   lambda^(-|D-2|/4)=%.2g"%(D,lam,np.linalg.norm(G,2),far,lam**(-(D-2)/4)))
