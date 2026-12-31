from model4 import *
def rel(a,b): return norm(a-b)/max(norm(b),1e-300)
def bl(D): return D[:2,:2],D[:2,2:],D[2:,:2],D[2:,2:]
for seed,kind in [(1,'saddle'),(2,'ext'),(3,'max')]:
    m=Model4(seed,1,kind)
    d1,d2=m.d
    gam=m.GW[0,1]/(3j*np.conj(d1)*d2)
    Phi3=np.array([[0,gam],[np.conj(gam),0]])
    D0i=inv(m.D0); a1,a2=m.al; F=m.F0; W=m.W
    g=np.vstack([0.5j*np.conj(W[:,0])@F@D0i@a2/np.conj(d1),0.5j*np.conj(W[:,1])@F@D0i@a1/np.conj(d2)])
    X1=D0i@a1; X2=D0i@a2; K1=(H(X1)@X2-H(X2)@X1)/(6j)
    print('Case I',kind,'eig Re D0',np.linalg.eigvalsh((m.D0+H(m.D0))/2))
    for L in [-1e2*(1+0j),-1e3*(1+0.3j),-1e4*(1+0.7j),-1e5*(1-2j)]:
        dl=m.delta(L,3)
        xx1,xf1,fx1,ff1=bl(dl[1]); xx2,xf2,fx2,ff2=bl(dl[2]); xx3,xf3,fx3,ff3=bl(dl[3])
        print('  L=',L,' Phi3:%.2e'%rel(xx1*L**4/(-6j*np.pi),Phi3),' other blocks of delta1: %.1e %.1e'%(norm(xf1),norm(ff1)),
              ' g:%.2e'%rel(xf2*L**2/(-2j*np.pi),g),' |d2xx L^3|=%.2e'%norm(xx2*L**3),' d2ff %.1e'%norm(ff2),' K1:%.2e'%rel(ff3/(2j*np.pi),K1))
    Hh=inv(m.D0@H(m.D0)); print('  trace(H K1)=%.2e'%abs(np.trace(Hh@K1)),' eig K1',np.linalg.eigvalsh(K1),' herm defect %.1e'%norm(K1-H(K1)))
