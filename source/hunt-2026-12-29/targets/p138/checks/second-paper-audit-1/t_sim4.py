# third illustration: theta=1/2 (total mass converges quickly), larger N, short time (not a proof)
import time
src=open('t_sim.py').read().split("for coef,name in")[0]
exec(src)
for lam0 in (2.0,2.5,3.0):
    for N,dt in ((8,1.6e-3),(16,6e-4),(32,2e-4),(64,6e-5)):
        t=time.time(); r=run(N,lam0,0.5,(1.0,1.0),4.0,dt,ns=24,seed=11)
        print(f'theta=0.5 lam0={lam0} N={N:2d} T=4: median max|dI_n|/a_n = {r[0]:.4f}  max = {r[1]:.4f}; median sup|dE| = {r[2]:.4f} max = {r[3]:.4f}; mass err {r[4]:.0e} ({time.time()-t:.0f}s)',flush=True)
