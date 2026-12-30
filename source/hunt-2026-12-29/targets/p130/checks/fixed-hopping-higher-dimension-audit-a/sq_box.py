# Unit square inside an n x n box; V equal at opposite corners. f = r_+ + r_- - e_1 - e_2 and its gradient, scaling in W.
import numpy as np, itertools, sys
rng=np.random.default_rng(12345)
def lap(n):
    N=n*n; T=np.zeros((N,N))
    for i in range(n):
        for j in range(n):
            if i+1<n: T[i*n+j,(i+1)*n+j]=T[(i+1)*n+j,i*n+j]=1
            if j+1<n: T[i*n+j,i*n+j+1]=T[i*n+j+1,i*n+j]=1
    return T
def four(v,T,sq):
    E,Q=np.linalg.eigh(np.diag(v)+T)
    w=(Q[sq,:]**2).sum(axis=0)
    k=np.argsort(-w)[:4]
    if w[k].min()<0.6: return None
    # symmetric weight
    s=((Q[sq[0],k]+Q[sq[2],k])**2+(Q[sq[1],k]+Q[sq[3],k])**2)/2
    o=np.argsort(s); anti=k[o[:2]]; sym=k[o[2:]]
    val=E[sym].sum()-E[anti].sum()
    g=(Q[:,sym]**2).sum(axis=1)-(Q[:,anti]**2).sum(axis=1)
    return val,g,E,Q,sym,anti
def main():
  for n in (5,7,9):
      T=lap(n); c=(n-1)//2
      sq=[c*n+c,c*n+c+1,(c+1)*n+c+1,(c+1)*n+c]
      print("box %dx%d"%(n,n))
      for W in (10,20,40,80,150,300,600,1200):
          F=[];G=[];cnt=0
          while len(F)<400 and cnt<4000:
              cnt+=1
              v=rng.uniform(0,W,n*n)
              v[sq[2]]=v[sq[0]]; v[sq[3]]=v[sq[1]]
              r=four(v,T,sq)
              if r is None: continue
              F.append(abs(r[0])); G.append(np.abs(r[1]).max())
          F=np.array(F);G=np.array(G)
          print("  W=%5d  accepted %d/%d  median|f|=%.3e (x W: %.3f, x W^2: %.2f)  median max|grad f|=%.3e (x W^2: %.2f, xW^3: %.1f)  10%%-quantile grad %.2e, max grad %.2e"%(W,len(F),cnt,np.median(F),np.median(F)*W,np.median(F)*W*W,np.median(G),np.median(G)*W*W,np.median(G)*W**3,np.quantile(G,0.1),G.max()))

if __name__=='__main__': main()
