from t7_flatmax import *
lam=3.0; c={1:lam,2:-0.25*lam}; v=Pot(c); rng=np.random.default_rng(1)
E=np.sort(np.concatenate([box_eigs(v,GOLD,rng.random(),0,399) for _ in range(3)]))
L0=Ly(c,GOLD,0.0,E); L1=Ly(c,GOLD,0.004,E); s=(L1-L0)/(2*np.pi*0.004)
print('fraction L<2e-3: %.3f ; among them slope<0.1: %.3f ; energies %.2f..%.2f'%(np.mean(L0<2e-3),np.mean(s[L0<2e-3]<0.1),E[L0<2e-3].min(),E[L0<2e-3].max()),' max slope %.2f'%s.max())
