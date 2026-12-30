# (26.24): mu([u-eta,u+eta]) <= C_u eta^{1/2} (log(2+1/eta))^2, spectral measure of delta_x, box |n_i|<=L.
import numpy as np, time
from t2_prop11 import measure, evolve
rng=np.random.default_rng(11)
L=30; lam=3.0; th1=0.1234
etas=[2.0**(-i) for i in range(0,13)]
print("eta = 2^-i, i=0..12;  table: mu([u-eta,u+eta]) / eta^0.5   (L=%d, lambda=%g)"%(L,lam))
us=[0.0]+[round(float(x),4) for x in rng.uniform(-8,8,size=7)]
for u in us:
    e,c=measure(L,lam,th1,0,{0:u},'cos')
    row=[np.sum(c[abs(e-u)<=h])/h**.5 for h in etas]
    print("u=%8.4f  "%u+" ".join("%6.3f"%r for r in row),flush=True)
print("long time, u=0.7372, L=130")
t0=time.time()
for (t,a,m,ed,tr) in evolve(130,lam,th1,0,{0:0.7372},'cos',2048.0):
    lg=np.log(t)
    print("  T=%6.0f |Abar|^2*T^.5=%.3f  M_2=%.3f  M_2/T^.5=%.3f  M_2/(T^.5/log^2)=%.2f edge=%.1e pairing=%.6f"%(t,a*t**.5,m,m/t**.5,m/(t**.5/lg**2),ed,tr))
print("time",round(time.time()-t0))
