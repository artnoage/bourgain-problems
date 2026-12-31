# Lambda = squares: p = sum_i D(x-x_i), D = (1/N) sum_{N<n<=2N} e(n^2 x), nu = (1/M) sum delta_{x_i}, M = ceil(sqrt N)
import numpy as np
rng=np.random.default_rng(7)
for N in (64,128,256,512,1024):
    L=4*N*N; M=int(np.ceil(np.sqrt(N))); K=2**int(np.ceil(np.log2(8*L)))
    n=np.arange(N+1,2*N+1,dtype=np.int64); best=[]
    for rep in range(3):
        x=rng.random(M)
        nh=np.exp(-2j*np.pi*np.outer((n*n).astype(float),x)%(2j*np.pi) if False else -2j*np.pi*np.mod(np.outer((n*n).astype(float),x),1.0)).mean(1)   # nu^(n^2)
        c=np.zeros(K,complex); c[n*n]=(M/N)*nh
        p=np.fft.ifft(c)*K; sup=np.abs(p).max()
        val=((M/N)*np.abs(nh)**2).sum()
        k=np.arange(1,min(2**20,2*L)); big=0.0
        for ch in np.array_split(k,64):
            big=max(big,np.abs(np.exp(-2j*np.pi*np.mod(np.outer(ch.astype(float),x),1.0)).mean(1)).max())
        best.append((sup,val,big))
    s=np.array(best).mean(0)
    print(f"N={N:5d} M={M:3d} L={L:8d}  ||p||_inf={s[0]:.3f}  int p dnu={s[1]:.3f}  ratio={s[1]/s[0]:.3f}  max|nu^(k)|, k<2^20: {s[2]:.3f}  sqrt(log(L^2)/M)={np.sqrt(np.log(float(L)**2)/M):.3f}")
