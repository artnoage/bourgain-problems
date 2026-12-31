# minimal norm of an extension from the window [0,N) (numerical, SOCP on a grid of G points; illustration only, not a proof)
import numpy as np, cvxpy as cp, time
def norm(f,G):
    N=len(f); n=np.arange(N)
    # dual: max Re sum f(n) c_n  s.t. |sum c_n e^{2 pi i n j/G}| <= 1
    cr=cp.Variable(N); ci=cp.Variable(N)
    th=2*np.pi*np.outer(np.arange(G),n)/G; C,S=np.cos(th),np.sin(th)
    re=C@cr-S@ci; im=S@cr+C@ci
    pr=cp.Problem(cp.Maximize(f@cr),[cp.norm(cp.vstack([re,im]),2,axis=0)<=1])
    pr.solve(solver=cp.CLARABEL); return pr.value
print("   N   even(coset)  even|odd   half-interval   2Z | {0,1 mod 4} (density 1/2 on both sides)")
for N in (8,16,32,64,128):
    n=np.arange(N); G=6*N
    f0=(n%2==0)*1.0
    f1=np.where(n<N//2,n%2==0,n%2==1)*1.0
    f2=(n<N//2)*1.0
    f3=np.where(n<N//2,n%2==0,n%4<2)*1.0
    t=time.time(); print(f"{N:4d}   {norm(f0,G):8.3f}   {norm(f1,G):8.3f}   {norm(f2,G):8.3f}   {norm(f3,G):8.3f}    {time.time()-t:.1f}s",flush=True)
