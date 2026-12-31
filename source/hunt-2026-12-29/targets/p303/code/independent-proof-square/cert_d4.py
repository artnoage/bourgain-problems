"""D4 (condition P8') in balls for the six (A)/(B) coins, plus a summary of all conditions for the 8 pair coins."""
from cert_q1 import *
from cert_c0cond import D4, conditions0, C0coin
if __name__=='__main__':
    F=Fr
    for n,c in L6().items():
        r,x=conditions(c,nk=4 if False else 5,show=False); D,_=D4(x['KK'][:4]); keys=('P0','P3','P5','P9','P10','detD0'); ok=all(nz(r[k]) for k in keys) and nz(D)
        print('%-22s'%n,'ALL OK' if ok else 'FAIL','D4',D.str(6),*('%s %s'%(k,acb(r[k]).str(4)) for k in keys))
    for q0 in (10,-10):
        c=C0coin(F(1),F(1,2),F(1),F(7,10),F(q0),F(1,3)); r,x=conditions0(c,show=False); A,Gm,d=geom(c,x['M0']); print('C0 q0=%d'%q0,'ALL OK' if all(nz(v) for v in r.values()) and nz(Gm[0,1]) else 'FAIL','P0',Gm[0,1].str(5),*('%s %s'%(k,acb(v).str(4)) for k,v in r.items()))
