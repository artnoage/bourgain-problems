"""P7 (illustration, NOT proof): full diagonalisation of H on the box |n_i|<=N (Dirichlet), weak interaction.
For every eigenvector: participation number PN=1/sum|psi|^4 and the 'radius' r99 = smallest r such that the squares of
radius r around the (at most 2) main centres carry 99% of the mass. Only eigenvectors with main centre in |n|<=N/2."""
import numpy as np, sys, time
def cf(a):
    x=0.0
    for t in reversed(a): x=1.0/(t+x)
    return x
W={'golden':cf([1]*40),'w2':cf([1,1,8,1,1,1,12,1,1,2]+[1]*30)}
N=int(sys.argv[1]) if len(sys.argv)>1 else 22
n=np.arange(-N,N+1); m=len(n); X,Y=np.meshgrid(n,n,indexing='ij'); x=X.ravel(); y=Y.ravel()
S=np.eye(m,k=1)+np.eye(m,k=-1); LAP=np.kron(S,np.eye(m))+np.kron(np.eye(m),S)
def fib(k):  # Fibonacci-type +-1 sequence (Sturmian), linear complexity
    g=(5**.5-1)/2; return 2*(np.floor((k+1)*g)-np.floor(k*g))-1
UU={'0':0*x,'diag':1.0*(x==y),'range2':1.0*(x==y)-0.7*(abs(x-y)==1)+0.4*(abs(x-y)==2),'stagger':(-1.0)**x,'fib':fib(x)*fib(y)}
def run(l1,l2,th1,th2,w,uname,u):
    V=2*l1*np.cos(2*np.pi*(th1+x*w))+2*l2*np.cos(2*np.pi*(th2+y*w))+u*UU[uname]
    E,P=np.linalg.eigh(LAP+np.diag(V)); P2=P**2
    PN=1/(P2**2).sum(0); c=P2.argmax(0); ok=(abs(x[c])<=N/2)&(abs(y[c])<=N/2)
    out=[]
    for lo,hi in ((0,0.02),(0.02,0.2),(0.2,1.0),(1.0,99)):
        s=ok&(abs(E)>=lo)&(abs(E)<hi)
        out.append((int(s.sum()),PN[s].max() if s.any() else 0,np.median(PN[s]) if s.any() else 0))
    return out
if __name__=='__main__':
    print("N=%d, box %dx%d; columns: |E| in [0,.02) [.02,.2) [.2,1) [1,oo): number, max PN, median PN"%(N,m,m))
    t0=time.time()
    for (l1,l2) in ((1.5,1.5),(2.0,2.0),(1.5,2.0)):
        for wn in W:
            for (a,b,name) in ((0.137,0.411,'generic'),(0.137,0.637,'th2=th1+1/2'),(0.137,0.137,'th2=th1')):
                for un,u in (('0',0.0),('diag',0.05),('range2',0.05),('stagger',0.05),('fib',0.05),('diag',0.3)):
                    o=run(l1,l2,a,b,W[wn],un,u)
                    print("lam=(%.1f,%.1f) %-6s %-12s U=%-7s u=%.2f |"%(l1,l2,wn,name,un,u)," | ".join("%4d %6.1f %5.1f"%t for t in o),flush=True)
    print("time %.0fs"%(time.time()-t0))
