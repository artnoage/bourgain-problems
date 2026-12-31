"""Q1 for both orderings of the two energies, all 8 pair coins"""
from cert_q1 import *
from cert_c0cond import C0coin
def swap(A): return acb_mat([[A[1,1],A[1,0]],[A[0,1],A[0,0]]])
if __name__=='__main__':
    F=Fr; L=L6(); L['C0 pc>0']=C0coin(F(1),F(1,2),F(1),F(7,10),F(10),F(1,3)); L['C0 pc<0']=C0coin(F(1),F(1,2),F(1),F(7,10),F(-10),F(1,3))
    for n,c in L.items():
        c.points(); M0=acb_mat(c.M0()); A,Gm,d=geom(c,M0); v,_=q1(phis(A,Gm,d)); w,_=q1(phis(swap(A),swap(Gm),[d[1],d[0]])); print('%-22s'%n,v.str(6),w.str(6),'OK' if nz(v) and nz(w) else 'FAIL','G12',Gm[0,1].str(5))
