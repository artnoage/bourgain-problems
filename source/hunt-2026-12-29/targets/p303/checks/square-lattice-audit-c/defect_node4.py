"""Fourth coin of defect_node.py (seed 3): list of the vectors v with v^2 = -1 and smallest |(x_-,v)|."""
from defect_node import *
rng=np.random.default_rng(3); want=12; k=0
while k<4:
    C0,d=nodecoin(rng); H=randherm(rng); ok=True
    for dl in (1e-3,3e-4,1e-4,3e-5,1e-5):
        C=C0@expi(H,dl); s=struct(C)
        if s is None or s['n']!=want or slots(s) is None: ok=False; break
        if k<3 and dl<1e-3: continue
        val=periods(s); sl=slots(s); cl,b=integers(s,val,sl)
        if not b or b[0][0]>1e-3: ok=False; break
        if k<3: continue
        _,mu,m,nu=b[0]; Gq,Bq=geom(mu,m,nu); Gi=Gq.inv(); G=np.array(Gq.tolist(),float); x=xvec(val,sl); V=Qf(x); x=x/np.sqrt(V); c=np.linalg.lstsq(np.array(Bq.T.tolist(),float),x,rcond=None)[0]
        S=sp.Matrix([list((Gi*Bq[:,i]).T) for i in range(8)]); L=lattice_basis(S)
        for nm,Lz in (("L/2",L/2),("L/4",L/4)):
            sh=[t for t in short(Lz,G,c,1.25) if abs(t[1]+1)<1e-6 and t[0]>=0]; sh.sort(key=lambda t:abs(t[0])); print("delta %.0e"%dl,nm,[("%.5f"%t[0],"ratio %.4f"%(t[0]/dl**.5),[float(a) for a in t[2]]) for t in sh[:3]],flush=True)
    if ok: k+=1
