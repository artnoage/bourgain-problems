# floating point illustration only: I_p(N) = int_0^1 ( int_0^1 |sum_{n<N} e(nx+n^2 t)|^p dx )^2 dt / N^p
# = mean |F|^p / N^p for the full N x N lattice of caps with constant coefficients.
# Prediction for p<4: A - B N^{-(4-p)}; for p=4: A + B log N.
import numpy as np, sys
ps=[3.0,3.5,3.8,4.0]
res={p:[] for p in ps}; Ns=[8,16,32,64,128,256]
for N in Ns:
    mx=8*N; mt=16*N*N if N<=128 else 8*N*N
    n=np.arange(N); acc={p:0. for p in ps}
    # symmetry t -> 1-t (complex conjugation and x -> -x)
    ts=np.arange(0,mt//2+1); w=np.ones(len(ts)); w[1:-1]=2.; w/=mt
    B=max(1,2**22//mx)
    for s in range(0,len(ts),B):
        t=ts[s:s+B]
        ph=np.exp(2j*np.pi*((np.outer(t,(n*n)))%mt)/mt)
        F=np.abs(np.fft.fft(ph,n=mx,axis=1))
        for p in ps: acc[p]+=(w[s:s+B]*((F**p).mean(1))**2).sum()
    for p in ps: res[p].append(acc[p]/N**p)
    print(N,{p:round(res[p][-1],4) for p in ps},flush=True)
for p in ps:
    y=np.array(res[p]); x=np.array(Ns,float)
    d=np.diff(y); print('p',p,'ratio^(1/p):',np.round(y**(1/p),4),' increments',np.round(d,4),' quotient of increments',np.round(d[1:]/d[:-1],3),' predicted 2^{-(4-p)} =',round(2**(-(4-p)),3))
