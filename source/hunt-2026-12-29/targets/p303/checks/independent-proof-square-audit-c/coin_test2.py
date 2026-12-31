# t=0 : fit M(s;C_0) = sum s^k R_k + log s * sum s^k S_k on the upper half disc; compare S_0 with sum d_j u_j u_j^*, F^* S_1 F with alpha_1+alpha_2,
# S_0 F = 0 (6.2), Re F^*R_0F >= 1/2
from coin_test1 import *
from multiprocessing import Pool
import sys, time
def job(a): 
    nm,sr,si,N=a; M=M_of_s(cases[nm][0],mp.mpc(mpf(sr),mpf(si)),N); return [[(mp.nstr(mp.re(M[i,j]),65),mp.nstr(mp.im(M[i,j]),65)) for j in range(4)] for i in range(4)]
def run(nm,rad,KR,N,pool):
    pts=[]
    for r in (rad,rad*mpf('0.8'),rad*mpf('0.62'),rad*mpf('0.45')):
        for th in mp.linspace(mpf(25),mpf(155),12): pts.append(r*mp.expj(th*mp.pi/180))
    raw=pool.map(job,[(nm,mp.nstr(mp.re(s),65),mp.nstr(mp.im(s),65),N) for s in pts],chunksize=1); Ms=[mp.matrix([[mp.mpc(mpf(x),mpf(y)) for (x,y) in row] for row in M]) for M in raw]
    A=mp.matrix(len(pts),2*KR)
    for i,s in enumerate(pts):
        l=mp.log(s)
        for k in range(KR): A[i,k]=(s/rad)**k; A[i,KR+k]=(s/rad)**k*l
    # least squares via normal equations at high precision
    AH=A.transpose_conj(); G=AH*A; 
    Y=mp.matrix(len(pts),16)
    for i,M in enumerate(Ms):
        for p in range(4):
            for q in range(4): Y[i,4*p+q]=M[p,q]
    rhs=AH*Y; X=mp.matrix(2*KR,16)
    LU=G**-1; X=LU*rhs
    res=max(abs(z) for z in (A*X-Y))
    get=lambda row,k: mp.matrix([[X[row,4*p+q]/rad**k for q in range(4)] for p in range(4)])
    return get(0,0),get(KR,0),get(KR+1,1),res
if __name__=="__main__":
    with Pool(8) as pool:
        for nm in (sys.argv[1:] or list(cases)):
            C,ks=cases[nm]; dat,V,F,ds,als,S0p=predicted(C,ks); t0=time.time()
            R0,S0,S1,res=run(nm,mpf('0.03'),9,7000,pool)
            D0=H(F)*R0*F; reD=(D0+H(D0))/2; ev=mp.eigsy(mp.matrix([[mp.re(reD[0,0]),0],[0,mp.re(reD[1,1])]]),eigvals_only=True) if False else None
            tr=mp.re(reD[0,0]+reD[1,1]); dt=mp.re(reD[0,0]*reD[1,1]-reD[0,1]*reD[1,0]); lam=(tr-mp.sqrt(tr*tr-4*dt))/2
            a12=als[0]+als[1]
            print(nm,' fit residual %s  |S0-sum d u u^*|=%s (size %s)  |S0 F|=%s  |F^*S1F-(al1+al2)|=%s (size %s)  min eig Re D0=%s   [%.0fs]'%(mp.nstr(res,2),mp.nstr(mp.mnorm(S0-S0p,'f'),3),mp.nstr(mp.mnorm(S0p,'f'),4),
               mp.nstr(mp.mnorm(S0*F,'f'),2),mp.nstr(mp.mnorm(H(F)*S1*F-a12,'f'),3),mp.nstr(mp.mnorm(a12,'f'),4),mp.nstr(lam,8),time.time()-t0)); sys.stdout.flush()
