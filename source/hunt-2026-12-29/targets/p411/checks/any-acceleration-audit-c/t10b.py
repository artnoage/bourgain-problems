import mpmath as mp, numpy as np
mp.mp.dps=70
lam=mp.mpf('1.6'); om=(mp.sqrt(5)-1)/2
def v(z): return 2*lam*mp.cos(2*mp.pi*z)
def P(a,b,z,e):
    if b==a-1: return mp.mpc(1)
    if b==a-2: return mp.mpc(0)
    p0=mp.mpc(1); p1=e-v(z+a*om)
    for j in range(a+1,b+1): p0,p1=p1,(e-v(z+j*om))*p1-p0
    return p1
def run(K,q,x0,c,rp,slope,e0,n=1500):
    th=[mp.expjpi(2*(mp.mpf(k)+mp.mpf(1)/2)/n) for k in range(n)]
    Q=[];N=[];B=[];Y=[];X=[]
    for w in th:
        t=c+rp*w; e=e0+slope*(t-c); z=x0+t
        Q.append(P(-K,-1,z,e));N.append(P(-K,-2,z,e));B.append(P(-q,-1,z,e));Y.append(P(-q,-2,z,e));X.append(P(-K,-q-2,z,e))
    err=max(abs(N[i]*B[i]-Q[i]*Y[i]-X[i])/abs(X[i]) for i in range(n))
    def wind(f):
        s=mp.mpf(0)
        for i in range(n): s+=mp.arg(f[(i+1)%n]/f[i])
        return int(mp.nint(s/(2*mp.pi)))
    p=wind(Q);p1=wind(X)
    PP=p+2
    mom=[]
    for k in range(2*PP-1):
        s=mp.mpc(0)
        for i in range(n): s+=th[i]**(k+1)*N[i]/Q[i]
        mom.append((s/n).real)
    H=mp.matrix(PP,PP)
    for i in range(PP):
        for j in range(PP): H[i,j]=mom[i+j]
    w=mp.eigsy(H,eigvals_only=True)
    w=[w[i] for i in range(PP)]
    def cnt(a,b,t):
        m=b-a+1; h=np.diag([float(v(x0+t+om*k)) for k in range(a,b+1)])+np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1)
        return int(np.sum(np.linalg.eigvalsh(h)<float(e0+slope*(t-c))))
    top=sorted(w,key=lambda x:-abs(x))[:p]; sg=sum(1 if x>0 else -1 for x in top)
    L=mp.log(lam)
    print("K,q",K,q,"id10.6 err",mp.nstr(err,3),"p,p1",p,p1,"sig",sg,"count",cnt(-K,-1,c+rp)-cnt(-K,-1,c-rp))
    print("  log|eig| (sorted):",[mp.nstr(mp.log(abs(x)),5) if x!=0 else None for x in sorted(w,key=lambda y:-abs(y))]," -(2q+1)L=",mp.nstr(-(2*q+1)*L,5))
run(40,20,mp.mpf('0.123'),mp.mpf('0.2'),mp.mpf('0.03'),mp.mpf(3),mp.mpf('0.4'))
run(40,30,mp.mpf('0.123'),mp.mpf('0.2'),mp.mpf('0.03'),mp.mpf(3),mp.mpf('0.4'))
run(40,30,mp.mpf('0.323'),mp.mpf('0.1'),mp.mpf('0.06'),mp.mpf(-2),mp.mpf('-0.7'))
run(40,36,mp.mpf('0.323'),mp.mpf('0.1'),mp.mpf('0.08'),mp.mpf(1),mp.mpf('0.7'))
