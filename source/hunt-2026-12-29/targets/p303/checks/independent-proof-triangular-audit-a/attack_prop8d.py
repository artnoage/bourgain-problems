# Attack on Proposition 8 with the corrected integrator rmat2 (branch decided once per interval from the exact real form).
# paths C(t)=C0 exp(itH), |t|<=T. kind AI / AII: outside N in region I / II. N4,N5a,N5b,N3: exactly one wall crossed (controls).
import numpy as np, sys
s=open('attack_prop8.py').read(); exec(s[:s.index("def cheb(")].replace("rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)","rng = np.random.default_rng(int(sys.argv[1]))").replace("want = int(sys.argv[3]) if len(sys.argv) > 3 else 4","want = int(sys.argv[3])"))
import subprocess
def R2(Cs,args=("12","14","46","24")):
    l=""
    for C in Cs:
        t=crit_thetas(C); l+=" ".join("%.17g %.17g"%(x.real,x.imag) for x in C.ravel())+" %d "%len(t)+" ".join("%.17g"%x for x in t)+"\n"
    o=subprocess.run(["./rmat2",*args],input=l,capture_output=True,text=True).stdout.strip().split("\n")
    return np.array([np.array(q.split(),float)[0::2]+1j*np.array(q.split(),float)[1::2] for q in o])
from rtest import crit_thetas
def cheb(P,T,n):
    x=np.cos(np.pi*(np.arange(n)+.5)/n); Rs=R2([P(T*a) for a in x]); j=np.arange(n)[:,None]
    c=2/n*np.cos(np.pi*j*(np.arange(n)+.5)[None]/n)@Rs; return np.max(np.abs(c),axis=1)
Ts={'AI':.12,'AII':.05,'N4':.05,'N5a':.05,'N5b':.05,'N3':.05}
done={k:0 for k in Ts}; tries=0
while tries<60000 and any(v<want for v in done.values()):
    tries+=1
    C0=haar(rng); H=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); H=(H+H.conj().T)/2; H/=np.linalg.norm(H,2); P=path(C0,H)
    f0,lab,reg,o=walls(C0)
    for kind in (('AI',) if reg=='I' else ('AII',))+('N4','N5a','N5b','N3'):
        if done[kind]>=want: continue
        T=Ts[kind]; ch,regs,ords,mind=classify(P,T)
        if len(ords)>1: continue
        lim=(.06,.03,.15) if kind=='AI' else (.03,.03,.05)
        if kind[0]=='A':
            if ch or np.nanmin(mind[:1])<lim[0] or np.nanmin(mind[1:4])<lim[1] or np.nanmin(mind[4:])<lim[2]: continue
        elif ch!=[kind]: continue
        done[kind]+=1; c=cheb(P,T,NP)
        print("%-4s regions %-5s |c_n| n=1..: %s"%(kind,"/".join(sorted(regs))," ".join("%.0e"%c[n] for n in (1,2,4,6,8,10,12,14,16,20,24,NP-1))),flush=True)
        break
