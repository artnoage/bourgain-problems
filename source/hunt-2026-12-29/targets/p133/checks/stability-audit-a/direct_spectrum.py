# Direct matrix check of (S3): eigenvalues E=-nu^2 of L_+L_- on [-L,L], Fourier collocation; expected: E=0 (perturbed root cluster) and E>=1.
import numpy as np, scipy.linalg as sl
def run(L,n):
    x=-L+2*L*np.arange(n)/n; k=np.pi/L*np.fft.fftfreq(n,1/n)
    I=np.eye(n); D2=np.real(np.fft.ifft(-(k**2)[:,None]*np.fft.fft(I,axis=0),axis=0)); D2=(D2+D2.T)/2
    w=1/np.cosh(2*x)**2; Lp=-D2+np.diag(1-15*w); Lm=-D2+np.diag(1-3*w)
    J=np.arange(n); refl=(-J)%n; out={}
    for s,name in ((1,'even'),(-1,'odd')):
        P=(I+s*I[refl])/2; U,S,_=np.linalg.svd(P); B=U[:,S>0.5]
        E=np.linalg.eigvals(B.T@Lp@B@B.T@Lm@B)
        E=E[np.argsort(abs(E))]
        out[name]=(E[:6], np.max(abs(E.imag[abs(E)>0.5])), np.min(E.real[abs(E)>0.5]))
    return out
for L,n in ((15,400),(20,600),(30,900)):
    r=run(L,n)
    for name in r: print('L=%d n=%d'%(L,n),name,'smallest |E|:',np.array2string(r[name][0],precision=5),' max|Im E| of the others: %.1e'%r[name][1],' min Re E of the others: %.5f'%r[name][2], ' (1+(pi/L)^2..: %.5f)'%((1+(np.pi/L)**2)**2))
