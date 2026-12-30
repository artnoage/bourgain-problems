# Test of Lemma 26.7 (one-sided functions) in high precision.
# h = Delta/lam + v(t*+n w) on r(n)=|n-p/2| <= Rr ; v odd, v(x+1/2)=-v(x); 2t*+phi+p w = 0 mod 1; phi = 1/2+eta.
import mpmath as mp, sys, time
mp.mp.dps=130
lam=mp.mpf(8)
def v(x):
    tp=2*mp.pi
    return (mp.sin(tp*x)+mp.mpf('0.4')*mp.sin(3*tp*x)-mp.mpf('0.25')*mp.sin(5*tp*x))/mp.mpf('1.65')
def run(p,eta,Rr,w,verbose=True):
    phi=mp.mpf(1)/2+eta
    t=-(phi+p*w)/2
    ns=[n for n in range(-Rr-3+p//2,Rr+4+p//2) if abs(mp.mpf(n)-mp.mpf(p)/2)<=Rr]
    N=len(ns); half=mp.mpf(p)/2
    A=mp.zeros(N,N)
    for i,n in enumerate(ns):
        A[i,i]=v(t+n*w)
        if i+1<N: A[i,i+1]=A[i+1,i]=1/lam
    sym=max(abs(A[i,i]-A[N-1-i,N-1-i]) for i in range(N))
    E,Q=mp.eigsy(A)
    E=[E[i] for i in range(N)]
    psi=[[Q[i,l] for i in range(N)] for l in range(N)]
    r=[abs(n-half) for n in ns]
    J=[1 if n>half else 0 for n in ns]
    # classes: neighbouring eigenvalues with gap < g
    g=mp.mpf(10)**(-5)
    order=sorted(range(N),key=lambda l:E[l])
    classes=[];cur=[order[0]]
    for a,b in zip(order,order[1:]):
        if E[b]-E[a]<g: cur.append(b)
        else: classes.append(cur);cur=[b]
    classes.append(cur)
    sizes=[len(c) for c in classes]
    print("p=%d eta=%s N=%d  max|V-V_refl|=%s  class sizes max=%d  singles=%d doubles=%d"%(p,mp.nstr(eta,3),N,mp.nstr(sym,3),max(sizes),sizes.count(1),sizes.count(2)))
    res=[]
    for c in classes:
        if len(c)==1:
            l=c[0]; f=psi[l]
            b=max(range(N),key=lambda i:abs(f[i])); 
            left=mp.sqrt(sum(f[i]**2 for i in range(N) if J[i]==0)); right=mp.sqrt(sum(f[i]**2 for i in range(N) if J[i]==1))
            res.append((r[b],1,ns[b],E[l],min(left,right),None,None,None,None)); continue
        if len(c)>2: print("   !!! class of size",len(c),[mp.nstr(E[l],15) for l in c]); continue
        l1,l2=c; f1,f2=psi[l1],psi[l2]
        a11=sum(J[i]*f1[i]**2 for i in range(N)); a22=sum(J[i]*f2[i]**2 for i in range(N)); a12=sum(J[i]*f1[i]*f2[i] for i in range(N))
        M=mp.matrix([[a11,a12],[a12,a22]]); mu,S=mp.eigsy(M)
        chi=[[S[0,s]*f1[i]+S[1,s]*f2[i] for i in range(N)] for s in (0,1)]   # chi[0] left, chi[1] right
        cl,cr=chi
        el=sum(S[k,0]**2*E[c[k]] for k in (0,1)); er=sum(S[k,1]**2*E[c[k]] for k in (0,1))
        kap=sum(S[k,0]*S[k,1]*E[c[k]] for k in (0,1))
        wl=mp.sqrt(sum(cl[i]**2 for i in range(N) if J[i]==1)); wr=mp.sqrt(sum(cr[i]**2 for i in range(N) if J[i]==0))
        bl=max(range(N),key=lambda i:abs(cl[i])); br=max(range(N),key=lambda i:abs(cr[i]))
        # commutator quantity || (1-P_C) J u || max over u  = sqrt(max mu(1-mu))
        eps=mp.sqrt(max(m*(1-m) for m in mu))
        # mixing: is psi_l itself one-sided?
        mix=min(a11,1-a11)
        res.append((r[br],2,(ns[bl],ns[br]),(el,er),(wl,wr),kap,abs(E[l1]-E[l2]),mix,eps))
    res.sort(key=lambda z:z[0])
    if verbose:
        for z in res:
            if z[1]==1: print("   r=%5s single  centre %4d  E=%s   other side weight %s"%(mp.nstr(z[0],4),z[2],mp.nstr(z[3],8),mp.nstr(z[4],3)))
            else:
                rr=z[0]
                rate=lambda q: mp.nstr(-mp.log(q)/rr,4) if (q>0 and rr>0) else '-'
                print("   r=%5s double  centres %4d,%4d (sum-p=%d) E_l-E_r=%9s kappa=%9s gap=%9s | outside: %9s %9s | -log(kappa)/r=%s -log(out)/r=%s -log eps/r=%s | mixing of psi=%s"%(mp.nstr(rr,4),z[2][0],z[2][1],z[2][0]+z[2][1]-p,mp.nstr(z[3][0]-z[3][1],3),mp.nstr(z[5],3),mp.nstr(z[6],3),mp.nstr(z[4][0],3),mp.nstr(z[4][1],3),rate(abs(z[5])),rate(z[4][1]),rate(z[8]),mp.nstr(z[7],3)))
    sys.stdout.flush()
    return res
if __name__=="__main__":
    w=(mp.sqrt(5)-1)/2
    for p,eta in ((0,mp.mpf(0)),(5,mp.mpf(0)),(0,mp.mpf(10)**-20),(5,mp.mpf(10)**-20),(7,mp.mpf(10)**-3)):
        t0=time.time(); run(p,eta,26,w); print("   time",round(time.time()-t0,1))
