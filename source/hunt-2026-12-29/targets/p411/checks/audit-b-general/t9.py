from fl2 import *
lam=1.7
P={'cos+.01cos2':Pot({1:lam,2:0.01*lam}),'cos+.03cos2':Pot({1:lam,2:0.03*lam}),'sin+.1sin2 (odd)':Pot({1:-1j*lam,2:-0.1j*lam}),
   'odd harmonics: cos+.1cos3+.05sin3':Pot({1:lam,3:lam*(0.1-0.05j)})}
for nm,v in P.items():
    m=M2(v,GOLD,0.10 if '3' not in nm.split('+')[1] else 0.07,n=1000000,ns=1500,seed=5)
    for E in (0.0,0.4):
        print(nm,'v1=v2, E=%.1f'%E,[(eps,round(b[0],4),'mu=%.3f'%b[1],b[3],b[4]) for eps,b in zip((1e-2,1e-3,1e-4),flat2(m,m,E,[1e-2,1e-3,1e-4]))],'int v^3=%.4f'%np.mean(v.real(np.arange(4096)/4096)**3),flush=True)
