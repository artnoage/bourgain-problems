import numpy as np, sys
from t12_svd import curve
def pot(c,z):   # c: dict j->coefficient of 2cos(2 pi j z)
    return sum(2*a*np.cos(2*np.pi*j*z) for j,a in c.items())
def Tmat(c,om,h,e,K,dy=0.02,Nx=512,nit=60):
    x=np.arange(Nx)/Nx; y=h+dy; z=x+1j*y; ks=np.arange(1,K+1); rows=[]
    V=[pot(c,z+j*om) for j in range(-nit,nit+1)]
    for ce in np.array_split(e,max(1,len(e)//100)):
        E=ce[:,None]
        mp=E-V[2*nit][None,:]; mm=E-V[0][None,:]
        for j in range(nit-1,0,-1):
            mp=E-V[nit+j][None,:]-1/mp; mm=E-V[nit-j][None,:]-1/mm
        G=1/(E-V[nit][None,:]-1/mp-1/mm)
        g=np.fft.fft(G,axis=1)/Nx
        gp=g[:,1:K+1]*np.exp(2*np.pi*ks*dy)[None,:]; gm=g[:,Nx-ks]*np.exp(-2*np.pi*ks*(2*h+dy))[None,:]
        rows.append(gp-gm)
    M=np.concatenate(rows); return np.concatenate([M.real,M.imag])/np.sqrt(len(e))
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); K=int(sys.argv[3]); om=float(sys.argv[4]); j3=int(sys.argv[5])
    N=2*K; nit=int(40/(np.log(lam)+2*np.pi*h))+30
    e=curve(lam,om,h,N,nit); ks=np.arange(1,K+1)
    print('lam',lam,'h',h,'om',om,'harmonic',j3)
    for d in [float(s) for s in sys.argv[6:]]:
        A=Tmat({1:lam,j3:d},om,h,e,K); out=[]
        if j3%2==1:
            for par in (1,0):
                sv=np.linalg.svd(A[:,ks%2==par],compute_uv=False)*lam; out.append(' '.join(f'{s:.3e}' for s in sv[-3:]))
        else:
            sv=np.linalg.svd(A,compute_uv=False)*lam; out.append(' '.join(f'{s:.3e}' for s in sv[-4:]))
        print(f'd={d:+.4f}: '+' | '.join(out)); sys.stdout.flush()
