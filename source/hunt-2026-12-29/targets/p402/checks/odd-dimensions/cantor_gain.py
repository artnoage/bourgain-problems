# discrete FUP for Cantor sets with digits 0..K-1 in base M, K ~ M^delta: gain = beta - (1/2-delta)
import numpy as np, math
def norm(M,K,k):
    X=np.array([0])
    for _ in range(k): X=(X[:,None]*M+np.arange(K)[None,:]).ravel()
    N=M**k
    ph=(X[:,None].astype(object)*X[None,:]%N).astype(float) if N>2**31 else (X[:,None].astype(np.int64)*X[None,:].astype(np.int64)%N).astype(float)
    A=np.exp(-2j*np.pi*ph/N)/math.sqrt(N)
    return np.linalg.norm(A,2)
for M,K,k in [(4,2,8),(9,3,5),(16,4,4),(25,5,4),(64,8,3),(256,16,2),(1024,32,2),(16,3,5),(64,5,4),(256,9,3),(1024,17,2)]:
    d=math.log(K)/math.log(M); n=norm(M,K,k); beta=-math.log(n)/(k*math.log(M))
    print(f"M={M:5d} K={K:3d} k={k} delta={d:.3f} beta={beta:.4f} gain={beta-(0.5-d):.4f} gain*logM={(beta-(0.5-d))*math.log(M):.3f}")
