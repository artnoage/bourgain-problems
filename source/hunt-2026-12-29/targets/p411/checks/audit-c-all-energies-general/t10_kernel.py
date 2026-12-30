# Linearised hidden case near v0 = 2 lam cos(2 pi x): G0(z;e) = sum_{k>=1} g_k(e) w^k, g_k real polynomial of degree k-1.
# Kernel test: b^(K) with b_K=1 and sum_{k<=K} b_k g_k(e) = -lam^{-K} e^{K-1}. Does b^(K)/norm converge with exponential decay?
import sys
from mpmath import mp, mpf, cos, sin, pi, matrix, besselj, findroot
mp.dps=60
def gk(lam,om,K):
    # power series in w with coefficients polynomials in e (lists)
    # A(w) := -w*(T - tau) /lam ... do directly: tau(z+om)=1/(e - lam/w - lam w - tau(z)) = -(w/lam)/(1 - (e/lam) w + w^2 + (w/lam) tau(z))
    # tau = sum_{k>=1} t_k(e) w^k ; tau(z+om) has coefficients t_k * q^k, q=exp(2 pi i om)
    q=[mp.expjpi(2*om*k) for k in range(K+2)]
    t=[None]*(K+1)   # t[k]: list of coefficients in e, complex
    # Let D = 1 - (e/lam) w + w^2 + (w/lam) tau ; R=1/D ; tau(z+om) = -(w/lam) R
    R=[[mpf(1)]]     # R_0
    D=[[mpf(1)]]     # D_0
    def add(a,b,s=1):
        n=max(len(a),len(b)); r=[mpf(0)]*n
        for i,x in enumerate(a): r[i]+=x
        for i,x in enumerate(b): r[i]+=s*x
        return r
    def mul(a,b):
        r=[mpf(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x==0: continue
            for j,y in enumerate(b): r[i+j]+=x*y
        return r
    for k in range(1,K+1):
        # t_k from R_{k-1}
        t[k]=[-(c/lam)/q[k] for c in R[k-1]]
        # D_k
        d=[mpf(0)]
        if k==1: d=add(d,[mpf(0),-1/mpf(lam)])
        if k==2: d=add(d,[mpf(1)])
        if k>=2: d=add(d,[c/lam for c in t[k-1]])
        D.append(d)
        # R_k = - sum_{i=1}^k D_i R_{k-i}
        r=[mpf(0)]
        for i in range(1,k+1): r=add(r,mul(D[i],R[k-i]),-1)
        R.append(r)
    # sigma(z+om)... other direction: sigma(z-om)=1/(T(z)-sigma(z)) -> s_k = conj-type: replace q by 1/q
    # G0 = 1/(T - tau(z) - sig(z)), where tau(z)=sum t_k w^k and sig(z)=sum conj(t_k) w^k (q->1/q)
    # G0 = -(w/lam)/(1-(e/lam)w+w^2+(w/lam)(tau+sig))
    D=[[mpf(1)]]; R=[[mpf(1)]]; g=[None]
    for k in range(1,K+1):
        d=[mpf(0)]
        if k==1: d=add(d,[mpf(0),-1/mpf(lam)])
        if k==2: d=add(d,[mpf(1)])
        if k>=2: d=add(d,[2*mp.re(c)/lam for c in t[k-1]])
        D.append(d)
        r=[mpf(0)]
        for i in range(1,k+1): r=add(r,mul(D[i],R[k-i]),-1)
        R.append(r)
        g.append([-(mp.re(c))/lam for c in R[k-1]])
    return g
if __name__=='__main__':
    lam=mpf(sys.argv[1]); K=int(sys.argv[2])
    for oms in sys.argv[3:]:
        om=mpf(oms); g=gk(lam,om,K)
        print('omega',oms,'deg check',[len(g[k])-1 for k in (1,2,3,5,8)],'lead',mp.nstr(g[5][-1]*lam**5,8))
        for KK in (K-9,K-1,K):
            b=[mpf(0)]*(KK+1); b[KK]=mpf(1)
            for j in range(KK-2,-1,-1):   # c_j=0 -> b_{j+1}
                s=mpf(0)
                for k in range(j+2,KK+1):
                    if j<len(g[k]): s+=b[k]*g[k][j]
                b[j+1]=-s/g[j+1][j]
            # normalise by max |b_k| 
            M=max(abs(x) for x in b)
            print(' K',KK,'log10|b_k/max|:',' '.join(f'{k}:{mp.nstr(mp.log10(abs(b[k])/M),4) if b[k]!=0 else "-"}' for k in range(1,KK+1) if (KK-k)%2==0)[:900])
