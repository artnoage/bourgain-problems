# End-to-end test of the heart of Section 8 ((8.3) + Lemma 7.4 (d)) for a case where the natural projection is unbounded,
# but a good projection exists (Proposition C with Stolz zeros):
#   theta = z * prod_{j<=n} b_{lambda_j},  lambda_j = 1-2^{-j};   P h = vt * P_-(h/vt),  vt = theta*omega.
# h in H^inf with h(lambda) = alpha_lambda (|alpha|=1), v = P_-(conj(theta) h) = sum alpha_l/(theta'(l)(zeta-l)).
# P~ z^m = conj(theta) P(theta z^m) = omega * P_-(z^m/omega) = omega(zeta) * sum_{mu} r_mu mu^m/(zeta-mu),  mu = zeros of omega, r_mu = Res 1/omega.
# D U_L^v(xi) = omega(xi) * sum_{l<=L} Delta_l v(xi) * sum_mu r_mu Phi_l(conj(xi) mu)/(xi-mu).
# Expected: |V_L v| grows like n, but |V_L v - D U_L^v| stays bounded.
# Powers z^(2^l) are obtained by successive squaring.
from mpmath import mp, mpf, mpc, exp, fabs
import sys
mp.dps=50
def blist(z,L):
    out=[z]; d2=(1-z)**2; za=z; f=mpf(1)
    for l in range(1,L+1):
        f/=2                       # 2^-l, za = z^(2^(l-1))
        za2=za*za; za4=za2*za2
        out.append(z*f*(2*za-3*za2+za4)/d2)
        za=za2
    return out
def Philist(u,L):
    out=[]; d=1-u; uN=u; f=mpf(1)
    for l in range(0,L+1):         # N = 2^l, uN = u^N ; Phi_l = u^(2N+1) ((1-u^N)/(1-u))^2 / N^2
        s=(1-uN)/d
        out.append(uN*uN*u*s*s*f*f)
        uN=uN*uN; f/=2
    return out
def run(n,eps,extra=8):
    lam=[mpf(0)]+[1-mpf(2)**(-j) for j in range(1,n+1)]
    def thp(k):
        p=mpf(1)
        for i,l in enumerate(lam):
            p*= 1/(1-lam[k]**2) if i==k else (lam[k]-l)/(1-l*lam[k])
        return p
    tp=[thp(k) for k in range(len(lam))]
    alpha=[1 if t>0 else -1 for t in tp]          # extremal signs for v(1)
    c=[alpha[k]/tp[k] for k in range(len(lam))]
    mu=[la+eps*(1-la) for la in lam[1:]]
    r=[]
    for a in range(n):
        p=mpf(1)
        for b in range(n):
            p*=(mu[a]-lam[b+1])
            if b!=a: p/=(mu[a]-mu[b])
        r.append(p)
    L=n+extra
    best=dict(V=0,D=0,v=0,DU=0)
    ts=[mpf(2)**(-mpf(q)/2) for q in range(-3,2*(n+6))]
    for t in ts:
        xi=exp(1j*t); xb=exp(-1j*t)
        om=mpf(1)
        for a in range(n): om*=(xi-mu[a])/(xi-lam[a+1])
        dl=[mpc(0)]*(L+1)
        dl[0]=c[0]*xb
        for k in range(1,len(lam)):
            bl=blist(xb*lam[k],L); q=c[k]/lam[k]
            for l in range(L+1): dl[l]=dl[l]+q*bl[l]
        ps=[mpc(0)]*(L+1)
        for a in range(n):
            Ph=Philist(xb*mu[a],L); q=r[a]/(xi-mu[a])
            for l in range(L+1): ps[l]=ps[l]+q*Ph[l]
        V=sum(dl,mpc(0)); DU=om*sum((dl[l]*ps[l] for l in range(L+1)),mpc(0))
        v=sum((c[k]/(xi-lam[k]) for k in range(len(lam))),mpc(0))
        for key,val in (('V',V),('D',V-DU),('v',v),('DU',DU)):
            best[key]=max(best[key],float(fabs(val)))
    return best
for eps in (mpf(1)/8,mpf(1)/4,mpf(1)/2):
    print('eps',float(eps)); sys.stdout.flush()
    for n in (5,10,20,40,80):
        b=run(n,eps)
        print('  n=%3d   sup|v|=%9.3f   sup|V_L v|=%9.3f   sup|V_L v - D U|=%9.3f   sup|D U|=%9.3f'%(n,b['v'],b['V'],b['D'],b['DU'])); sys.stdout.flush()
