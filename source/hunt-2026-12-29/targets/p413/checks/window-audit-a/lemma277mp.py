# Lemma 27.7: text version (angle) and Cramer version in 500-digit arithmetic.
# 'end values/(27.19)' = |X_{n0-K+1}|/(2|Z| ||P||/||PR||) and |X_{n0+K+1}|/(2|Z| ||R||/||PR||); only runs with ||P||+||R||<=||PR||/2 are counted for the text version (its hypothesis).
import mpmath as mp, random
mp.mp.dps=500
gold=(mp.sqrt(5)-1)/2
v=lambda t:mp.cos(2*mp.pi*t); dv=lambda t:-2*mp.pi*mp.sin(2*mp.pi*t)
def inv(M): return mp.matrix([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]])   # det 1
def sv(M):  # largest singular value and the vectors: returns s, contracted unit vector e_min (|M e_min|=1/s), image direction of e_max
    a,b,c,d=M[0,0],M[0,1],M[1,0],M[1,1]
    A=a*a+c*c;B=a*b+c*d;D=b*b+d*d
    lam=((A+D)+mp.sqrt((A-D)**2+4*B*B))/2; s=mp.sqrt(lam)
    # eigenvector of M^T M for lam
    if abs(B)>mp.mpf(10)**-60: w=mp.matrix([B,lam-A])
    else: w=mp.matrix([1,0]) if A>D else mp.matrix([0,1])
    w=w/mp.sqrt(w[0]**2+w[1]**2); emin=mp.matrix([-w[1],w[0]])
    img=M*w; img=img/mp.sqrt(img[0]**2+img[1]**2)
    return s,emin,img
nrm=lambda X:mp.sqrt(X[0]**2+X[1]**2)
def run(f,S,etap,K,reps,seed=1):
    rnd=random.Random(seed); fm,f0,f1=[mp.mpf(str(z)) for z in f]; q=f1+fm-2*f0
    S=mp.mpf(str(S));etap=mp.mpf(str(etap)); C1=None
    stats={'text':[], 'cramer':[]}
    for rep in range(reps):
        t=mp.mpf(rnd.random()); n0=rnd.randint(-K,K); typ=rnd.randint(0,2)
        lo,hi=n0-K-3,n0+K+4
        x={n:t+n*gold for n in range(lo,hi+1)}
        dp={n:v(x[n]+gold)-v(x[n])+f1-f0 for n in x}; dm={n:v(x[n])-v(x[n]+gold)+fm-f0 for n in x}
        p={n:dp[n]*dm[n]/q for n in x}; s={n:S+etap*dv(x[n]) for n in x}
        A={n:mp.matrix([[1+s[n]*p[n],p[n]],[s[n],1]]) for n in x}
        P=mp.eye(2)
        for n in range(n0+1,n0+K+1): P=A[n]*P
        R=mp.eye(2)
        for n in range(n0-K+1,n0+1): R=A[n]*R
        PR=P*R
        F={('d',n):mp.mpf(0) for n in x}; F.update({('p',n):mp.mpf(0) for n in x}); F.update({('q',n):mp.mpf(0) for n in x})
        F[('dpq'[typ],n0)]=mp.mpf(1)
        sg=lambda n:-1 if n%2 else 1
        F1=sg(n0)*F[('d',n0)]; F2=-sg(n0)*(dm[n0]*F[('p',n0)]+dp[n0]*F[('q',n0)])/q
        Z=mp.matrix([p[n0]*F1+F2,F1])
        nP,ep,_=sv(P); nR,_,em=sv(R); nPR,_,_=sv(PR)
        for mode in ('text','cramer'):
            if mode=='text':
                det=lambda a,b:a[0]*b[1]-a[1]*b[0]
                sth=abs(det(ep,em)); assert (nP+nR>nPR/2) or sth>=nPR/(2*nP*nR)*(1-mp.mpf(10)**-20)
                # Z=al ep - be em
                al=det(Z,em)/det(ep,em); be=det(Z,ep)/det(ep,em)*1
                be=-(det(ep,Z)/det(ep,em))*(-1)*(-1)
                be=-det(ep,Z)/det(ep,em)
                X1=al*ep; X0=inv(A[n0])*(be*em)
                assert nrm(al*ep-be*em-Z)<mp.mpf(10)**-50
                assert abs(al)<=nrm(Z)/sth*(1+mp.mpf(10)**-20) and abs(be)<=nrm(Z)/sth*(1+mp.mpf(10)**-20)
            else:
                best=max(((abs(PR[i,j]),i,j) for i in (0,1) for j in (0,1)),key=lambda z:z[0])
                assert best[0]>=nPR/2
                i,j=best[1:]; fb=mp.matrix([0,0]); fb[1-i]=1; e=mp.matrix([0,0]); e[j]=1
                rho=inv(P)*fb; ell=R*e; det=lambda a,b:a[0]*b[1]-a[1]*b[0]
                D=det(rho,ell); assert abs(abs(D)-best[0])<mp.mpf(10)**-40*best[0]
                cR=det(Z,ell)/D; cL=-det(rho,Z)/D
                assert nrm(cR*rho-cL*ell-Z)<mp.mpf(10)**-45
                assert abs(cR)<=2*nrm(Z)*nR/nPR*(1+mp.mpf(10)**-20) and abs(cL)<=2*nrm(Z)*nP/nPR*(1+mp.mpf(10)**-20)
                X1=cR*rho; X0=inv(A[n0])*(cL*ell)
            X={n0+1:X1,n0:X0}
            for n in range(n0+1,n0+K+1): X[n+1]=A[n]*X[n]
            for n in range(n0-1,n0-K,-1): X[n]=inv(A[n])*X[n+1]
            a={n:mp.mpf(0) for n in x};J={n:mp.mpf(0) for n in x}
            for n in range(n0-K+1,n0+K+2): a[n]=X[n][0]; J[n-1]=X[n][1]
            u={}
            for n in x:
                u[('d',n)]=sg(n)*a[n]; u[('p',n)]=(sg(n)*dm[n]*J[n]+F[('p',n)]-F[('q',n)])/q; u[('q',n)]=(sg(n)*dp[n]*J[n]-F[('p',n)]+F[('q',n)])/q
            r={}
            for n in range(lo+1,hi):
                r[('d',n)]=-s[n]*u[('d',n)]+u[('p',n)]+u[('q',n)]+u[('p',n-1)]+u[('q',n-1)]-F[('d',n)]
                r[('p',n)]=dp[n]*u[('p',n)]+u[('d',n)]+u[('d',n+1)]-F[('p',n)]
                r[('q',n)]=dm[n]*u[('q',n)]+u[('d',n)]+u[('d',n+1)]-F[('q',n)]
            mx=max(nrm(X[n]) for n in X)
            supr={k[1] for k in r if abs(r[k])>mp.mpf(10)**-40}; supu={k[1] for k in u if abs(u[k])>mp.mpf(10)**-60}
            assert supr<=({n0-K,n0+K+1}); assert min(supu)>=n0-K and max(supu)<=n0+K+1
            rr=sum(abs(z) for z in r.values()); nu=mp.sqrt(sum(z*z for z in u.values()))
            stats[mode].append((float(mp.log(rr)/K),float(mp.log(nu)/K),float(rr/(max(nP,nR)/nPR)),float(nrm(X[n0-K+1])*nPR/nP/(2*nrm(Z))) if mode=='cramer' or nP+nR<=nPR/2 else 0.,float(nrm(X[n0+K+1])*nPR/nR/(2*nrm(Z))) if mode=='cramer' or nP+nR<=nPR/2 else 0.))
    return stats
if __name__=="__main__":
    from lyap import lyap; import numpy as np
    vv=lambda t:np.cos(2*np.pi*t); dvv=lambda t:-2*np.pi*np.sin(2*np.pi*t)
    for (f,S,etap) in (((1.2,2.5,1.2),6.5,0.),((1.2,2.5,1.2),-8.,0.),((0.3,0.7,-0.5),5.,0.),((0.3,0.7,-0.5),0.,2.5),((1.0,0.7,0.8),2.,1.)):
        L=lyap(vv,dvv,f,S,etap,(np.sqrt(5)-1)/2,N=3000,nph=32)[0]
        for K in (10,20,40,80):
            st=run(f,S,etap,K,30)
            o=[]
            for mode in ('text','cramer'):
                w=np.array(st[mode]); o.append("%s: log|r|/K median %.3f max %.3f; log|u|/K max %.3f; |r|/ratio max %.1f; end values/(27.19) max %.2f %.2f"%(mode,np.median(w[:,0]),w[:,0].max(),w[:,1].max(),w[:,2].max(),w[:,3].max(),w[:,4].max()))
            print("f",f,"s",S,"eta'",etap,"L=%.3f K=%d"%(L,K)," | ".join(o))
