from pde4b import *
for N,Lh in [(80,14.),(110,14.),(130,15.)]:
    M,chk,gm,gM,c1,c2,nr=solve(32,32,N=N,Lh=Lh)
    print("N=%d Lh=%.0f: M-c m1m2-c'(t+1/t)=%.6f, P/3M-1=%.2e step %.1e"%(N,Lh,M-c*32*32-2*cp,chk,nr),flush=True)
print("--- equal and fixed quotients: diff should be O(1/(m1 m2))")
for (m1,m2) in [(12,12),(16,16),(24,24),(32,32),(48,48),(12,24),(24,48),(12,36),(24,72)]:
    M,chk,gm,gM,c1,c2,nr=solve(m1,m2,N=120,Lh=14.)
    t=m1/m2; d=M-c*m1*m2-cp*(t+1/t)
    print("m=(%d,%d) M-c m1 m2=%.6f  c'(t+1/t)=%.6f  diff=%.6f  diff*m1*m2=%.2f | %.1e %.1e"%(m1,m2,M-c*m1*m2,cp*(t+1/t),d,d*m1*m2,chk,nr),flush=True)
print("--- Remark A.9: m1 fixed, m2 -> oo : M-c m1m2-c'(t+1/t) versus kappa*m2/m1^3")
for m1 in [12,16,24]:
    for m2 in [100,1000,10000,100000]:
        M,chk,gm,gM,c1,c2,nr=solve(m1,m2,N=120,Lh=14.)
        t=m1/m2; d=M-c*m1*m2-cp*(t+1/t)
        print("m=(%d,%d) diff=%.6f  diff*m1^3/m2=%.4f | relative size of discretisation error %.1e -> abs %.1e, step %.1e"%(m1,m2,d,d*m1**3/m2,chk,abs(chk)*M,nr),flush=True)
