from flow_test import *
# smooth profile vanishing to order 9 at k=0 (N=8: conditions j=1,3,5,7)
def prof(amp,which='smooth'):
    if which=='smooth': hp=k**9*np.exp(-k**2)*(1+0.5j); hm=k**9*np.exp(-1.2*k**2)*(0.7-1j)*np.exp(0.3j*k*0)
    if which=='rough': hp=k**7.6*np.exp(-k**2)*(1+0.5j); hm=k**7.6*np.exp(-1.2*k**2)*(0.7-1j)
    h=np.array([hp,hm]); return amp*h/np.max(np.abs(h))
if __name__=='__main__':
    h=prof(1.0); f=G(h)
    print('||f||=',nrm(f),'P0 f coefficients',np.max(np.abs(P0c(f))),'|F f-h|',np.max(np.abs(F(f)-h)))
    for tau in (1.0,3.0,8.0):
        a=lin(f,tau,2e-3); b=G(np.exp(-1j*tau*(1+k**2))*h)
        print('tau',tau,'max|e^{tau A}f-G[e^{-i tau(1+k^2)}h]| = %.2e'%np.max(np.abs(a-b)),' max|b|=%.3f'%np.max(np.abs(b)),flush=True)
