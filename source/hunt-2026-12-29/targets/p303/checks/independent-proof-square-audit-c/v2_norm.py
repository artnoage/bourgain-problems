# Version 2, 8.5 "Normalisation in the table": are the stated vectors u_2 those with which my own table (table85.py) reproduces F_1,F_2,F_4,F_6 ?
from table85 import *
q=lambda a,b=1: mpf(a)/b
def G(re,im): return mpc_(re,im)
stated={}
for nm,g in (('SS+',q(13,8)),('SS-',q(29,8)),('EE+',-q(24,25)),('EE-',q(8,5))):
    stated[nm]=[g*z for z in (G(1,-3),G(1,3),G(-q(14,9),2),G(-q(14,9),-2))]
for nm,g in (('B>',q(718,245)),('B<',-q(18,5))):
    stated[nm]=[g*z for z in (G(1,3),G(1,-3),G(q(9,5),-q(12,5)),G(-3,0))]
for nm in ('C+','C-'): stated[nm]=[G(q(5,4),0),G(-q(3,4),-1),G(q(1,3),1),G(q(1,3),-1)]
for nm in COINS:
    K,X0,v0=COINS[nm]; C=coin_from_K(1,1,K); case2=nm in('C+','C-')
    ks=[(mpf(0),mpf(0)),((mpf(0) if case2 else 2*mp.acot(X0)),2*mp.acot(v0))]
    if case2:
        f,_,_,_=fbasis(1,1); bb=mp.matrix([0,0,1,-1]); Kb=f*K*H(f)*bb; u2=J*bb+Kb+(v0-Kb[2])*mp.matrix([1,1,1,1])
    else:
        g3=mp.matrix([[1,0,1],[-1,0,1],[0,1,-1],[0,-1,-1]]); n3=[r2,r2,mpf(2)]; Km=mp.matrix(3,3)
        for a in range(3):
            for b in range(3): Km[a,b]=K[a,b]*n3[a]*n3[b]
        Km[0,2]-=2*X0; Km[2,0]-=2*X0; Km[1,2]+=2*v0; Km[2,1]+=2*v0; adj=mp.matrix(3,3)
        for i in range(3):
            for j in range(3):
                rr=[a for a in range(3) if a!=j]; cc=[a for a in range(3) if a!=i]; adj[i,j]=(Km[rr[0],cc[0]]*Km[rr[1],cc[1]]-Km[rr[0],cc[1]]*Km[rr[1],cc[0]])*(-1)**(i+j)
        b=adj[:,0]; kt=[X0,-X0,v0,-v0]; gb=g3*b; u2=mp.matrix([(kt[i]+J)*gb[i] for i in range(4)])
    st=mp.matrix(stated[nm]); rat=[st[i]/u2[i] for i in range(4)]
    print('%-4s |Dk C u_2-u_2|/|u_2| for the stated vector %s ; stated/own = %s ; spread %s'%(nm,mp.nstr(mp.norm(Dk(*ks[1])*C*st-st)/mp.norm(st),2),mp.nstr(rat[0],12),mp.nstr(max(abs(r-rat[0]) for r in rat),2)))
