# second illustration: dependence on N and lambda_0 for smaller theta; and long times for small N (not a proof)
import sys, time, re
src=open('t_sim.py').read().split("for coef,name in")[0]
exec(src)
mode=sys.argv[1]
if mode=='N':
    for theta in (0.25,0.1):
        for lam0 in (1.5,2.0,2.5,3.0):
            for N,dt in ((8,1.6e-3),(16,6e-4),(32,2e-4)):
                t=time.time(); r=run(N,lam0,theta,(1.0,1.0),20.0,dt,ns=16,seed=3)
                print(f'theta={theta} lam0={lam0} N={N:2d} T=20: median max|dI_n|/a_n = {r[0]:.4f}  max = {r[1]:.4f}; median sup|dE| = {r[2]:.4f} max = {r[3]:.4f}; mass err {r[4]:.0e} ({time.time()-t:.0f}s)',flush=True)
else:
    for coef,name in (((1.0,1.0),'y+y^2'),((-1.0,1.0),'-y+y^2'),((1.0,),'y')):
        for lam0 in (1.0,1.5,2.0):
            for T in (50.,500.,5000.):
                N=3; t=time.time(); r=run(N,lam0,0.3,coef,T,8e-3,ns=48,seed=5)
                print(f'f={name:7s} lam0={lam0} N=3 T={T:6.0f}: median max|dI_n|/a_n = {r[0]:.4f}  max = {r[1]:.4f}; median sup|dE| = {r[2]:.4f} max = {r[3]:.4f}; mass err {r[4]:.0e} ({time.time()-t:.0f}s)',flush=True)
