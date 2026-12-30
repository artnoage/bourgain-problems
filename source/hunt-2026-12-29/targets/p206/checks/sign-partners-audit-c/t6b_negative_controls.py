# Negative controls for T6: the test must FAIL when an ingredient is removed.
import re,subprocess,sys
src=open('t6_steps_BC.py').read()
mods={
 'no gadget carriers (A_G B_G dropped)':("tot=((xs*ys).sum(1)+AG*BG).mean()","tot=((xs*ys).sum(1)).mean()"),
 "chi' replaced by chi":("Cp=chp*h1","Cp=ch*h1"),
 'carriers A_tau,B_tau dropped':("A.append(ext(lam*al*one)); B.append(ext(-one*(r-rt)/(lam*al*nU)))","A.append(0*ext(lam*al*one)); B.append(0*ext(-one*(r-rt)/(lam*al*nU)))"),
 'type 1 and type 2 exchanged in S_new for nu=1':("if nu==1: return 1 if kQ else -1","if nu==1: return -1 if kQ else 1"),
}
for name,(a,b) in mods.items():
    assert a in src
    open('_tmp.py','w').write(src.replace(a,b))
    out=subprocess.run([sys.executable,'_tmp.py','1'],capture_output=True,text=True)
    print(name,'->',out.stdout.strip().splitlines()[-1] if out.stdout else out.stderr[-300:])
