import numpy as np
delta=0.32060444439383506; kap=0.8369058707931495
g=np.array([[2,3,1,2],[6,35,1,6],[2,-3,-1,2],[6,-35,-1,6]],dtype=object)
G=g.astype(float); T=1e8
M=G.copy(); last=np.arange(4); C=[]
while len(M):
    ok=abs(M[:,2])<=T; M=M[ok]; last=last[ok]; C.append(abs(M[:,2]))
    if not len(M): break
    N=[];L=[]
    for i in range(4):
        s=last!=(i+2)%4; A=M[s]; B=G[i]
        N.append(np.stack([A[:,0]*B[0]+A[:,1]*B[2],A[:,0]*B[1]+A[:,1]*B[3],A[:,2]*B[0]+A[:,3]*B[2],A[:,2]*B[1]+A[:,3]*B[3]],1)); L.append(np.full(s.sum(),i))
    M=np.concatenate(N); last=np.concatenate(L)
C=np.concatenate(C)
for t in (1e5,1e6,1e7,1e8): print("T=%.0e words %d ratio %.4f"%(t,(C<=t).sum(),(C<=t).sum()*delta*kap/t**(2*delta)))
