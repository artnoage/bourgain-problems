import sys
from mpmath import mp, mpf
mp.dps=150
from t10_kernel import gk
lam=mpf(sys.argv[1]); K=int(sys.argv[2])
for oms in sys.argv[3:]:
    om=mpf(oms) if '/' not in oms else mpf(oms.split('/')[0])/mpf(oms.split('/')[1])
    g=gk(lam,om,K)
    print('lam',sys.argv[1],'omega',oms); sys.stdout.flush()
    for KK in sorted(set([K//2-1,K//2,3*K//4,3*K//4+1,K-1,K])):
        b=[mpf(0)]*(KK+1); b[KK]=mpf(1)
        for j in range(KK-2,-1,-1):
            s=mpf(0)
            for k in range(j+2,KK+1):
                if j<len(g[k]): s+=b[k]*g[k][j]
            b[j+1]=-s/g[j+1][j]
        M=max(abs(x) for x in b)
        km=max(range(KK+1),key=lambda i:abs(b[i]))
        # residual constant: |b_K/max| * 2^K  (value of lam^{-K} e^{K-1} at e=2 lam, up to factor)
        print(' K',KK,'argmax',km,'log10 resid at e=2lam:',mp.nstr(mp.log10(abs(b[KK])/M)+KK*mp.log10(2),5),'| log10|b_k/max|:',' '.join(f'{k}:{mp.nstr(mp.log10(abs(b[k])/M),4)}' for k in range(1,KK+1) if (KK-k)%2==0 and (k%6<2) and b[k]!=0))
        sys.stdout.flush()
