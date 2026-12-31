from ycal import *
import time, numpy as np
np.set_printoptions(linewidth=200, precision=8)
def herm_part(A): return (A-A.conj().T)
def run(a,T,seed=1,rho='1e-5',ts=('1e-7','-1e-7','2e-7'),**kw):
    C0=coin(a,T)
    rng=np.random.default_rng(seed)
    G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
    H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
    res=[]
    for t in ts:
        C=expiH(C0,H,t)
        Y,F,c,sh=Ycal(C,rho,n=96,ret=True,**kw)
        Yn=tonp(Y*(1/arb(t)**3))
        res.append(Yn)
        print('t',t,'closure %.1e'%F.closure,'nonherm %.1e'%abs(herm_part(Yn)).max(),'norm Y %.3e'%norm(Y),'eig(Y/t^3)',np.linalg.eigvalsh((Yn+Yn.conj().T)/2))
    return C0,H,res
if __name__=='__main__':
    a=arb('0.6'); T=normal_T(-1, arb('0.8'), arb('0.6'), arb('0.7'), arb('0.5'), (arb('0.0'),arb('0.0')), (arb('0.3')*arb('-0.6'),arb('0.3')*arb('0.8')))
    t0=time.time()
    C0,H,res=run(a,T)
    print('time',time.time()-t0)
    print(abs(res[0]-res[1]).max(), abs(res[2]-res[0]).max())
