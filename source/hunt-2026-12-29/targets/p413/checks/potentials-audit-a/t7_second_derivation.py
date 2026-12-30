# Numerical check of the second derivation (trace inequality + truncation) for the classes of Lemma 26.7.
import mpmath as mp
from t4_onesided import v, lam
mp.mp.dps=110
w=(mp.sqrt(5)-1)/2
def test(p,eta,Rr=22):
    phi=mp.mpf(1)/2+eta; t=-(phi+p*w)/2; half=mp.mpf(p)/2
    ns=[n for n in range(-Rr-3+p//2,Rr+4+p//2) if abs(n-half)<=Rr]; N=len(ns)
    A=mp.zeros(N,N)
    for i,n in enumerate(ns):
        A[i,i]=v(t+n*w)
        if i+1<N: A[i,i+1]=A[i+1,i]=1/lam
    E,Q=mp.eigsy(A); r=[abs(n-half) for n in ns]; J=[1 if n>half else 0 for n in ns]
    g=mp.mpf(10)**-5; order=sorted(range(N),key=lambda l:E[l]); cl=[];cur=[order[0]]
    for a,b in zip(order,order[1:]):
        if E[b]-E[a]<g: cur.append(b)
        else: cl.append(cur);cur=[b]
    cl.append(cur)
    out=[]
    for c in cl:
        if len(c)!=2: continue
        f=[[Q[i,l] for i in range(N)] for l in c]
        b=max(range(N),key=lambda i:abs(f[0][i])); rb=r[b]
        Mp=min(6,rb-1)
        W={s:[1 if (s*(ns[i]-half)>0 and abs(r[i]-rb)<=Mp) else 0 for i in range(N)] for s in (1,-1)}
        def comp(m): return mp.matrix([[sum(m[i]*f[a][i]*f[bb][i] for i in range(N)) for bb in (0,1)] for a in (0,1)])
        Ap,Am=comp(W[1]),comp(W[-1])
        tr=Ap[0,0]+Ap[1,1]+Am[0,0]+Am[1,1]
        ep,Sp=mp.eigsy(Ap); em,Sm=mp.eigsy(Am)
        # u_+ : small for A_- ; u_- : small for A_+
        im=0 if em[0]<em[1] else 1; ip=0 if ep[0]<ep[1] else 1
        up=[Sm[0,im]*f[0][i]+Sm[1,im]*f[1][i] for i in range(N)]
        um=[Sp[0,ip]*f[0][i]+Sp[1,ip]*f[1][i] for i in range(N)]
        def proj(x):
            cc=[sum(x[i]*f[a][i] for i in range(N)) for a in (0,1)]
            return [cc[0]*f[0][i]+cc[1]*f[1][i] for i in range(N)]
        nrm=lambda x: mp.sqrt(sum(z*z for z in x))
        # epsilon_C numerically: sup ||(1-P)J u||
        JJ=comp(J); mu,_=mp.eigsy(JJ); eps=mp.sqrt(max(m*(1-m) for m in mu))
        cp=proj([J[i]*up[i] for i in range(N)]); npn=nrm(cp); cp=[z/npn for z in cp]
        cm=proj([(1-J[i])*um[i] for i in range(N)]); nm=nrm(cm); cm=[z/nm for z in cm]
        a1=nrm([(1-J[i])*cp[i] for i in range(N)])/eps; a2=nrm([J[i]*cm[i] for i in range(N)])/eps
        ov=abs(sum(cp[i]*cm[i] for i in range(N)))/eps
        out.append((rb,2-tr,min(em[0],em[1]),min(ep[0],ep[1]),a1,a2,ov))
    out.sort()
    print("p=%d eta=%s"%(p,mp.nstr(eta,3)))
    for z in out: print("   r=%s  2-tr(A_+ + A_-)=%s  small eigenvalues %s %s   ||(1-J)chi_+||/eps=%s  ||J chi_-||/eps=%s  |<chi_+,chi_->|/eps=%s"%tuple(mp.nstr(q,4) for q in z))
    print("   max ratios:",[mp.nstr(max(z[i] for z in out),5) for i in (4,5,6)])
for p,eta in ((0,mp.mpf(0)),(5,mp.mpf(0)),(0,mp.mpf(10)**-16),(5,mp.mpf(10)**-12)): test(p,eta)
