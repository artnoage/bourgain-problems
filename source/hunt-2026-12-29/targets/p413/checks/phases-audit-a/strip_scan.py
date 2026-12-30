import numpy as np
from strip_lyap import lyap
from multiprocessing import Pool
lam=20.;th1=0.1234
def job(a):
    u,d,W=a; return lyap(u+d,lam,{0:u},W,.5,th1,ncell=12000)
if __name__=="__main__":
    with Pool(8) as p:
        for u,ds in ((14.,-np.linspace(0.0007,0.079,48)),(50.,np.linspace(0.0011,0.27,48))):
            R={W:np.array(p.map(job,[(u,d,W) for d in ds])) for W in (1,3,5)}
            sel=R[1]<2e-3
            print('u=%g: energies where W=1 gives L<0.002: %d of %d'%(u,sel.sum(),len(ds)))
            for W in (1,3,5): print('   W=%d: median L there %.5f, min %.5f, max %.5f'%(W,np.median(R[W][sel]),R[W][sel].min(),R[W][sel].max()))
            print('   d:',np.round(ds[sel],4)); print('   L(W=3):',np.round(R[3][sel],4)); print('   L(W=5):',np.round(R[5][sel],4))
