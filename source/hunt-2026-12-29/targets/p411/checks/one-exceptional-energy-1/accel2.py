"""Slopes of L(e,.)/(2 pi) for v = 6cos(4 pi x)+0.5cos(2 pi x+1) at the energies of dos_direct.log, compared with the number of classes of phases (Auditor 1). Not a proof."""
import subprocess,re,math
def run(n,x,y,c,zr,zi):
    a=["./mfun",str(n),repr(x),repr(y),str(len(c))]
    for ck,sk in c: a+=[repr(ck),repr(sk)]
    return [float(t) for t in subprocess.run(a+[repr(zr),repr(zi)],capture_output=True,text=True).stdout.split()]
c=[(0.5*math.cos(1),-0.5*math.sin(1)),(6.0,0.0)]
on=False; ys=[0.0005,0.001,0.002,0.004,0.008,0.016,0.032]
for l in open("dos_direct.log"):
    if l.startswith("acceleration two"): on=True; print(l.strip(),"  slopes between",ys); continue
    if on and l.startswith("  e="):
        e=float(re.search(r"e=([+-][0-9.]+)",l).group(1)); k=l.count("(x49)")
        L=[run(10000000,0.137,y,c,e,0.0)[2] for y in ys]
        print("  e=%+.6f classes %d slopes "%(e,k)+" ".join("%.4f"%((L[j+1]-L[j])/(2*math.pi*(ys[j+1]-ys[j]))) for j in range(len(ys)-1)),flush=True)
