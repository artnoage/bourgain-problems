# smallest eigenvalue of Re D_0 relative to F^*F for the eight coins (must be >= 1/2)
from table85 import *
if __name__=="__main__":
    with Pool(8) as pool:
        for nm in COINS:
            K,X0,v0=COINS[nm]; C=coin_from_K(1,1,K); case2=nm in('C+','C-')
            ks=[(mpf(0),mpf(0)),((mpf(0) if case2 else 2*mp.acot(X0)),2*mp.acot(v0))]; dat=[crit_data(C,k) for k in ks]
            rad,N=(mpf('0.004'),52000) if nm=='EE-' else (mpf('0.008'),26000)
            M0,S0=fitM0(nm,rad,9,N,pool); V=mp.matrix(4,2)
            for i in range(4): V[i,0]=dat[0][0][i]; V[i,1]=dat[1][0][i]
            P=mp.eye(4)-V*(H(V)*V)**-1*H(V); cols=[]
            for j in range(4):
                v=P[:,j]
                for c in cols: v=v-c*(H(c)*v)[0]
                if mp.norm(v)>0.1 and len(cols)<2: cols.append(v/mp.norm(v))
            F=mp.matrix(4,2)
            for i in range(4): F[i,0]=cols[0][i]; F[i,1]=cols[1][i]
            D0=H(F)*M0*F; R=(D0+H(D0))/2; T_=mp.re(R[0,0]+R[1,1]); d_=mp.re(R[0,0]*R[1,1]-R[0,1]*R[1,0]); ds=mp.sqrt(abs(T_*T_-4*d_))
            print(nm,' eigenvalues of Re D_0 - 1/2 :',mp.nstr((T_-ds)/2-mpf(1)/2,6),mp.nstr((T_+ds)/2-mpf(1)/2,6),flush=True)
