"""Coins in M^0 with vanishing diagonal entries (allowed in the text): order of Disc at 0, number of critical points on C^*, words, Gram matrix of Lemma 7.2 (omega_-^2 = omega_+^2, predicted pairings)."""
from i4 import BASIS
from gramcheck import *
from scipy.linalg import expm
import robustW
def zcoin(rng,idx):
    C=haar(rng)
    for _ in range(60):
        f=np.array([g for i in idx for g in (C[i,i].real,C[i,i].imag)])
        if abs(f).max()<1e-16: break
        J=np.array([[g for i in idx for g in ((C@(1j*H))[i,i].real,(C@(1j*H))[i,i].imag)] for H in BASIS]).T
        s=np.linalg.lstsq(J,-f,rcond=None)[0]; C=C@expm(1j*sum(a*H for a,H in zip(s,BASIS)))
        U,_,V=np.linalg.svd(C); C=U@V
    for i in idx: assert abs(C[i,i])<1e-14
    return C
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
    for idx in ((0,),(0,1),(0,2),(0,1,2)):
        cnt=Counter() if False else {}
        worst=0; wv=0; n=0; fails=0; mind=9
        for t in range(N):
            C=zcoin(rng,idx); K=Coin2(C); P=disc_poly(K.q)
            lo=max(abs(P[:4])); hi=max(abs(P[21:])) if len(P)>21 else 0; mind=min(mind,abs(P[4]),abs(P[20]))
            ok,f,L=check(K); r=len(K.real_crit())
            cnt[(r,ok,len(K.cp),'types '+str(sum(1 for x in L if x[1]=='N')))]=cnt.get((r,ok,len(K.cp),'types '+str(sum(1 for x in L if x[1]=='N'))),0)+1
            assert lo<1e-10 and hi<1e-10
            if t<4:
                try:
                    om,e1,Pn,_=periods(K); op,e2,_,_,_=periods_plus(K)
                    nm,pm_,sm,bm=norm2(om,Pn); np_,pp,sp,bp=norm2(op,Pn)
                    if nm is None or np_ is None: fails+=1; continue
                    d=max([abs(a-b)/(1+abs(b)) for a,b in list(pm_.values())+list(pp.values())])
                    print('  c_ii=0 for i in',idx,'r',r,'omega_-^2 %.10f omega_+^2 %.10f'%(nm,np_),'signatures',sm,sp,'max dev of predicted pairings %.1e (%d)'%(d,len(pm_)+len(pp)),flush=True)
                except Exception as ex: fails+=1; print('  fail',repr(ex))
        print('zero diagonal',idx,'N',N,'(r, word ok, #critical points on C^*, #N phases):',cnt,'min |leading coefficients of Disc/w^4| %.1e'%mind,'period failures',fails,flush=True)
