# Test of (g) for ALL degrees at once: only mode 1 excited (standing wave), frequencies omega_j of the other modes = linearization, high precision.
# Prediction: sum kappa_j omega_j = -(b^2/8) I_1^2 sum kappa_j G_1(j^2) + O(I_1^3 kappa.z) uniformly in the quadruple.
import sys
from mpmath import mp,mpf,matrix
LU_decomp,L_solve,U_solve=mp.LU_decomp,mp.L_solve,mp.U_solve
mp.dps=50
def conv(A,B,L):
    out={}
    for a,x in A.items():
        for b,y in B.items():
            n=a+b
            if abs(n)<=L: out[n]=out.get(n,mpf(0))+x*y
    return out
def pot(s,f,L):
    G=conv(s,s,L); G={n:-x/4 for n,x in G.items()}      # |phi|^2
    F={0:mpf(0)}; fpG={0:mpf(0)}; pw={0:mpf(1)}
    for p,c in enumerate(f,1):
        pw=conv(pw,G,L)
        for n,x in pw.items():
            F[n]=F.get(n,mpf(0))+c*x; fpG[n]=fpG.get(n,mpf(0))+p*c*x
    return G,F,fpG
def standing(t,f,L=26):
    s={1:mpf(t),-1:-mpf(t)}
    for it in range(400):
        G,F,V=pot(s,f,L)
        N=conv(F,s,L)
        Om=1+N[1]/s[1]
        new={1:s[1],-1:s[-1]}; d=mpf(0)
        for n in range(3,L,2):
            x=N.get(n,mpf(0))/(Om-n*n); d=max(d,abs(x-s.get(n,mpf(0)))); new[n]=x; new[-n]=-x
        s=new
        if d<mpf(10)**(-48): break
    G,F,V=pot(s,f,L)
    U={n:F.get(n,mpf(0))+V.get(n,mpf(0)) for n in set(F)|set(V)}
    return G[0],Om,U,V
def nu(j,Om,U,V,K=5):
    js=[n for n in range(j-2*K,j+2*K+1,2) if n>=1]; n=len(js)
    g=lambda T,a,b:T.get(a-b,mpf(0))-T.get(a+b,mpf(0))
    M=matrix(2*n,2*n)
    for a in range(n):
        for b in range(n):
            u=g(U,js[a],js[b]); v=g(V,js[a],js[b])
            if a==b: u+=js[a]**2-Om
            M[a,b]=u; M[a,n+b]=v; M[n+a,b]=-v; M[n+a,n+b]=-u
    sh=j*j-Om+g(U,j,j)*(1+mpf(10)**-9)
    A=M.copy()
    for a in range(2*n): A[a,a]-=sh
    LUm,p=LU_decomp(A)
    x=matrix(2*n,1); x[js.index(j)]=1
    old=None
    for it in range(40):
        y=U_solve(LUm,L_solve(LUm,x,p)); m=max(abs(z) for z in y); x=y/m
        Mx=M*x; num=sum(x[a]*Mx[a] for a in range(n))-sum(x[n+a]*Mx[n+a] for a in range(n)); den=sum(x[a]**2 for a in range(n))-sum(x[n+a]**2 for a in range(n))
        v=num/den
        if old is not None and abs(v-old)<mpf(10)**-45*j*j: break
        old=v
    return v
def G1(j): return mpf(1)/(j-1)**2+mpf(1)/(j+1)**2
quads=[(2,11,5,10),(4,17,7,16),(10,35,13,34),(50,155,53,154),(200,605,203,604),(1000,3005,1003,3004),(200,4*200+0,0,0)][:6]
def longq(a,cmax):
    out=[]
    for c in range(a+1,a+cmax):
        m=c*c-a*a
        for u in range(1,int(m**.5)+1):
            if m%u==0 and (m//u-u)%2==0:
                b=(m//u+u)//2; d=(m//u-u)//2
                if a<c<=d<b: out.append((a,b,c,d))
    return out
quads+=[q for q in longq(300,3)][:3]+longq(1000,2)[:3]
if __name__=="__main__":
    for f in ([mpf(1)],[mpf(-1)],[mpf(1),mpf(1)],[mpf(1),mpf(-2)],[mpf(1)/2,mpf(1),mpf(3)]):
        b=f[0]
        print("f coefficients",[mp.nstr(x,3) for x in f])
        res={}
        for t in ('0.2','0.1','0.05'):
            m,Om,U,V=standing(t,f)
            for q in quads:
                w=[nu(j,Om,U,V) for j in q]
                s=w[0]+w[1]-w[2]-w[3]; kz=sum(mpf(e)/j**2 for e,j in zip((1,1,-1,-1),q))
                main=-(b*b/8)*m**2*sum(e*G1(j) for e,j in zip((1,1,-1,-1),q))
                res.setdefault(q,[]).append((s/(main),(s-main)/(m**3*kz)))
        for q in quads: print("  quadruple",q,": kappa.omega/main term for I_1=t^2/2, t=.2,.1,.05:",[mp.nstr(x,8) for x,_ in res[q]]," (kappa.omega-main)/(I_1^3 kappa.z):",[mp.nstr(y,6) for _,y in res[q]],flush=True)
