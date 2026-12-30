import numpy as np, pickle, sys
from numpy.lib.stride_tricks import sliding_window_view
d=pickle.load(open(sys.argv[1],'rb')); A=d['A']; prof=d['prof']; R=d['R']; N=d['N']; n=2*N+1; K=len(R)
def wmax(p,r): q=np.pad(p,r,constant_values=0); return sliding_window_view(q,2*r+1).max(1)
print(d['kind'],'W',d['W'],'n',n,'realisations (V,z)',K,' profile min %.2e'%prof.min())
for it in range(len(R[0]['res'])):
    T=R[0]['res'][it]['T']; print('T = %g'%T)
    print('   A       P(1.7)  P(max rel<1/2)  median/90%% of max_j rel.change | sup_t|q_x|^2/max_{|y-x|<=r}a_y: r=0 (med,90%%) r=10 (med,90%%) r=20 (med,90%%) | min lower ratio r=10 | (1.8): sites tested, P(all ok), max err/a^{9/8}, median err/a^2')
    for l,a in enumerate(A):
        aj=a*prof; f=[];mx=[];rq=[];lo=[];ok8=[];er=[];er2=[];ns=[]
        for r in R:
            s=r['res'][it]; J0=r['J0']
            rel=np.maximum(s['Jmax'][:,l]-J0,J0-s['Jmin'][:,l])/J0
            f.append(np.all(rel<=np.minimum(aj,1)**0.2)); mx.append(rel.max())
            rq.append([np.max(s['Q'][:,l]/wmax(prof,k)) for k in (0,10,20)]); lo.append(np.min(s['W'][:,l]/np.abs(r['u0'])**2))
            tst=(aj**(9/8)*T>=50)&(aj<=0.1)
            if a<=0.1 and tst.any():
                e=np.abs(s['om'][:,l]-a*r['B1'])[tst]; ok8.append(np.all(e<=aj[tst]**(9/8))); er.append(np.max(e/aj[tst]**(9/8))); er2.append(np.median(e/aj[tst]**2)); ns.append(tst.sum())
        rq=np.array(rq); mx=np.array(mx)
        t='-' if not ok8 else '%3d, %.3f, %.2g, %.2g'%(ns[0],np.mean(ok8),np.max(er),np.median(er2))
        print('  %7.0e  %.3f   %.3f   %9.3g %9.3g | %7.3g %7.3g   %7.3g %7.3g   %7.3g %7.3g | %.3g | %s'%(a,np.mean(f),np.mean(mx<.5),np.median(mx),np.quantile(mx,.9),np.median(rq[:,0]),np.quantile(rq[:,0],.9),np.median(rq[:,1]),np.quantile(rq[:,1],.9),np.median(rq[:,2]),np.quantile(rq[:,2],.9),min(lo),t))
