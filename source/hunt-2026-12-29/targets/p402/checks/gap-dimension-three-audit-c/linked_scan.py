import sys, numpy as np
from multiprocessing import Pool
from linked import *
D=float(sys.argv[1]); N=int(sys.argv[2]); n=int(sys.argv[3]); kmax=int(sys.argv[4]); per=int(sys.argv[5]); seed=int(sys.argv[6]) if len(sys.argv)>6 else 1
op=setup(D,N,n,seed); d=op.delta(); h=1e-4
lyap=-(np.log(op.rad(d+h))-np.log(op.rad(d-h)))/(2*h); l0=np.log(np.cosh(D))
def gain(T): return T,-np.log(op.rad(d+1j*T,1e-4))/lyap
if __name__=="__main__":
    print(f"D={D} N={N} cells={op.N} delta={d:.4f} lyap={lyap:.3f} cellscale~{np.exp(-n*lyap):.1e}")
    with Pool(8) as p:
        for k in range(0,kmax):
            lo,hi=2.**k,2.**(k+1)
            # generic T and resonant T_k = 2 pi j / log cosh D
            js=np.unique(np.linspace(np.ceil(lo*l0/2/np.pi),np.floor(hi*l0/2/np.pi),per).astype(int)); js=js[js>0]
            Tres=2*np.pi*js/l0
            Tgen=np.random.default_rng(k).uniform(lo,hi,per)
            a=p.map(gain,Tres,chunksize=4) if len(Tres) else []; b=p.map(gain,Tgen,chunksize=4)
            ga=min(a,key=lambda x:x[1]) if a else (0,np.nan); gb=min(b,key=lambda x:x[1])
            print(f"T in [2^{k},2^{k+1}]: resonant T: min gain {ga[1]:.3f} at T={ga[0]:.3f} (mean {np.mean([x[1] for x in a]) if a else np.nan:.3f});  generic T: min gain {gb[1]:.3f} at {gb[0]:.3f} (mean {np.mean([x[1] for x in b]):.3f})",flush=True)
