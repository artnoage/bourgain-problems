# Lemma 27.6 numerically: N u_N - N L_N : maximum over x, and quantiles from below ; also L_N(y) convex and <= L_N + C|y|
import numpy as np
gold=(np.sqrt(5)-1)/2
v=lambda z:np.cos(2*np.pi*z); dv=lambda z:-2*np.pi*np.sin(2*np.pi*z)
def logn(f,S,e,z,Ns,om=gold):
    fm,f0,f1=f; q=f1+fm-2*f0
    A=np.array([[np.ones_like(z),np.zeros_like(z)],[np.zeros_like(z),np.ones_like(z)]],dtype=z.dtype); L=np.zeros(z.shape); out={}
    for n in range(max(Ns)):
        y=z+n*om; dp=v(y+om)-v(y)+f1-f0; dm=v(y)-v(y+om)+fm-f0; p=dp*dm/q; s=S+e*dv(y)
        B=np.array([[(1+s*p)*A[0,0]+p*A[1,0],(1+s*p)*A[0,1]+p*A[1,1]],[s*A[0,0]+A[1,0],s*A[0,1]+A[1,1]]])
        # spectral norm of 2x2
        a=(abs(B)**2).sum((0,1)); d=abs(B[0,0]*B[1,1]-B[0,1]*B[1,0])
        nn=np.sqrt((a+np.sqrt(np.maximum(a*a-4*d*d,0)))/2)
        A=B/nn; L=L+np.log(nn)
        if n+1 in Ns: 
            a=(abs(A)**2).sum((0,1)); out[n+1]=L.copy()
    return out
x=(np.arange(200000)+.5)/200000
for f,S,e in (((1.2,2.5,1.2),6.5,0.),((0.3,0.7,-0.5),0.,2.5),((1.2,2.5,1.2),0.6,0.),((1.0,0.7,0.8),2.,1.)):
    Ns=[50,200,800]; o=logn(f,S,e,x,Ns)
    for N in Ns:
        L=o[N].mean(); d=o[N]-L
        print("f",f,"s",S,"eta'",e,"N",N,"L_N=%.4f"%(L/N)," max(log||A_N||-N L_N)=%.2f (N^0.9=%.0f);  quantile 1e-2: %.2f, 1e-4: %.2f, min: %.2f (N^0.95=%.0f)"%(d.max(),N**.9,np.quantile(d,1e-2),np.quantile(d,1e-4),d.min(),N**.95))
# convexity of y-> L_N(y)
xx=(np.arange(4000)+.5)/4000
for f,S,e in (((1.2,2.5,1.2),0.6,0.),((0.3,0.7,-0.5),0.,2.5)):
    ys=np.linspace(-.1,.1,11); Ls=[logn(f,S,e,xx+1j*y,[200])[200].mean()/200 for y in ys]
    print("L_200(y), y=-0.1..0.1:",np.round(Ls,4)," second differences >=0:",bool((np.diff(Ls,2)>-1e-9).all()))
