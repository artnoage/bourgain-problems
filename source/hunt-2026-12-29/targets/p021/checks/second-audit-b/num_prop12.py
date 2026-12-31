# Proposition 12 (b),(c): the inductive choice carried out explicitly in 500-digit arithmetic for a small example (illustration, NOT a proof)
import mpmath as mp, random
mp.mp.dps=500
random.seed(3)
one=mp.mpf(1)
# E_j = span{1..z^{d_j-1}} cut down: P_j = partial sum operator with n_j terms; ||P_j z^l||=1, so (8) with M_j = sum_{l<n_j} 2^l
n=[2,1,3,2,3]
M=[mp.mpf(sum(2**l for l in range(k))) for k in n]; M=[max(one,m) for m in M]
eps=[1/(4*m) for m in M]
J=len(n)
h=lambda w,z:(z-w)/(1-mp.conj(w)*z)
kap=lambda w,z:(z+w)/(1+mp.conj(w)*z)
circ=[mp.expjpi(mp.mpf(2*k)/32) for k in range(32)]
class F_:
    def __init__(s,zeta,N): s.zeta=zeta; s.N=N
    def __call__(s,z): return (1-z)/(1-s.zeta)*mp.exp(s.N*mp.log((1+mp.conj(s.zeta)*z)/2)) if z!=-s.zeta else mp.mpf(0)
zeta=[];rad=[];F=[];zj=[]
ang=mp.mpf('0.9')
for j in range(J):
    # zeta_j so near to 1 that |F_i| <= 2^{-i-1} eps_j on O_j = {|z-zeta_j|<rad_j}; |F_i(z)|<=|1-z|/|1-zeta_i|
    a=min(ang,mp.mpf('0.9')/(j+1))
    for i in range(j):
        a=min(a, mp.mpf(2)**(-(i+1)-1)*eps[j]*abs(1-zeta[i])/2)
        a=min(a, (1-abs(zj[i]))/20)          # O_j disjoint from Q_i: 1-|z|>= (1-|z_i|)/4 or so on Q_i
    ze=mp.expj(a); R=abs(1-ze)/4
    # choice of N: |(1+conj(ze) z)/2|^2 <= 1-|z-ze|^2/4 in the closed disc (parallelogram law), so sup outside O_j <= 2/|1-ze| (1-R^2/4)^{N/2}
    target=mp.mpf(2)**(-(j+1)-1)*min([one]+eps[:j])
    N=mp.ceil(2*mp.log(2/(abs(1-ze)*target))/(-mp.log(1-R*R/4)))
    f=F_(ze,N)
    # r_j: Q_j inside O_j, |F_j-1|<=eps_j on Q_j, n_j(1-r)<=2^{-j}
    r=one-mp.mpf(2)**(-(j+1))/n[j]
    while True:
        w=r*ze; q=[kap(w,c/2) for c in circ]
        if max(abs(x-ze) for x in q)<R and max(abs(f(x)-1) for x in q)<=eps[j]*mp.mpf('0.999'): break
        r=1-(1-r)/2
    zeta.append(ze);rad.append(R);F.append(f);zj.append(r*ze)
    print(f"j={j+1}: n_j={n[j]}, M_j={mp.nstr(M[j],4)}, |1-zeta_j|={mp.nstr(abs(1-ze),4)}, N_j={mp.nstr(N,4)}, 1-|z_j|={mp.nstr(1-r,4)}")
# (9)
pts=[]
for j in range(J):
    pts+= [zeta[j]*mp.expj(mp.mpf(random.uniform(-3,3))*rad[j]) for _ in range(60)]
    pts+= [zeta[j]*mp.expj(mp.mpf(s)*mp.mpf(10)**(-mp.mpf(random.uniform(0,3)))*rad[j]) for s in (-1,1) for _ in range(40)]
pts+= [mp.expjpi(2*mp.mpf(random.random())) for _ in range(300)]
print("(9) max over T-samples of sum |F_j| =",mp.nstr(max(sum(abs(f(z)) for f in F) for z in pts),6)," (<= 3);  max |F_j| on T-samples:",[mp.nstr(max(abs(f(z)) for z in pts),5) for f in F])
for j in range(J):
    q=[kap(zj[j],c/2) for c in circ]
    a=max(abs(F[j](x)-1) for x in q); b=max(sum(abs(F[i](x)) for i in range(J) if i!=j) for x in q)
    print(f"(9) j={j+1}: max|F_j-1|/eps_j={mp.nstr(a/eps[j],4)}, max sum_(i!=j)|F_i|/eps_j={mp.nstr(b/eps[j],4)} (both <= 1)")
# matrix of RJ on coordinates x_j = polynomial coefficients; P_j(f)= Taylor coefficients 0..n_j-1 of f o kappa_{z_j}; Taylor coefficients by Cauchy on |z|=1/2
K=32
def coeffs(g,m):
    v=[g(c/2) for c in circ]; return [sum(v[k]*mp.conj(circ[(k*l)%K]) for k in range(K))/K*mp.mpf(2)**l for l in range(m)]
worst=0
rows=[]
for trial in range(6):
    x=[]
    for j in range(J):
        c=[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(n[j])]
        s=max(abs(mp.polyval(c[::-1],u)) for u in circ); x.append([t/s for t in c])
    def Jx(z): return sum(F[i](z)*mp.polyval(x[i][::-1],h(zj[i],z)) for i in range(J))
    dev=0
    for j in range(J):
        c=coeffs(lambda z:Jx(kap(zj[j],z)),n[j]); d=[c[l]-x[j][l] for l in range(n[j])]
        dev=max(dev,max(abs(mp.polyval(d[::-1],u)) for u in circ))
    worst=max(worst,dev)
print("||RJx-x||/||x||, max over 6 random x:",mp.nstr(worst,5)," (<= 1/2)")
print("sum n_j(1-|z_j|) =",mp.nstr(sum(n[j]*(1-abs(zj[j])) for j in range(J)),5)," (<= 1)")
# R(Bf)=0
def B(z):
    p=mp.mpf(1)
    for j in range(J): p*=h(zj[j],z)**n[j]
    return p
print("max |coordinates of R(B f)|, f=exp:",mp.nstr(max(max(abs(t) for t in coeffs(lambda z:B(kap(zj[j],z))*mp.exp(kap(zj[j],z)),n[j])) for j in range(J)),5))
