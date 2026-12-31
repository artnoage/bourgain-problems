"""Test of Lemma 3.1 (b), Lemma 9.1 and of the density formula with the Poisson kernel (Auditor 1). Not a proof.
At typical e in the spectrum (energies of dos_direct.log), acceleration one:
  L(e) = L(e,y1)-2 pi y1;  Re m(e+i eps) -> d/de [L(e,y1)-2 pi y1];  -Im m(e+i eps)/pi -> sum 1/|a|."""
import subprocess,re,math
def run(n,x,y,c,zr,zi):
    a=["./mfun",str(n),repr(x),repr(y),str(len(c))]
    for ck,sk in c: a+=[repr(ck),repr(sk)]
    return [float(t) for t in subprocess.run(a+[repr(zr),repr(zi)],capture_output=True,text=True).stdout.split()]
pots={"AMO 4cos(2pi x)":[(4.0,0.0)],
 "non-even: 5cos(2pi x)+0.75 sin(4pi x)":[(5.0,0.0),(0.0,0.75)],
 "non-even: 6cos(2pi x)+0.8 cos(4pi x)+0.9 sin(4pi x)+0.3 sin(6pi x)":[(6.0,0.0),(0.8,0.9),(0.0,0.3)]}
cur=None; y1=0.03; n=10000000
for l in open("dos_direct.log"):
    l=l.rstrip()
    if not l.startswith("  e="):
        cur=l if l in pots else None
        if cur: print(cur,"  y1 =",y1,flush=True)
        continue
    if cur is None: continue
    e=float(re.search(r"e=([+-][0-9.]+)",l).group(1)); D=float(re.search(r"sum 1/\|a\| = ([0-9.]+)",l).group(1))
    A=run(n,0.137,y1,pots[cur],e,0.0); A2=run(n,0.137,2*y1,pots[cur],e,0.0); slope=(A2[2]-A[2])/(2*math.pi*y1)
    s="  e=%+.6f slope %.6f  L(e,y1)-2pi y1=%.6f  l'(e)=%+.5f  sum 1/|a|=%.5f |"%(e,slope,A[2]-2*math.pi*y1,A[0],D)
    for eps in (1e-3,1e-4):
        B=run(n,0.137,0.0,pots[cur],e,eps); s+="  eps=%g: L=%.6f Re m=%+.5f -Im m/pi=%.5f"%(eps,B[2],B[0],-B[1]/math.pi)
    print(s,flush=True)
