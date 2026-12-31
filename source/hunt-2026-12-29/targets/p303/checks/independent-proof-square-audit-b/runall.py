"""R-integral over the window for 36 values of eps=|c1 tau|^{1/4} (geometric in [0.001,0.03]) and both signs"""
import sys, json, time
from multiprocessing import Pool
import mpmath as mp
def job(a):
    sg,i,n=a
    import integ
    lo,hi=mp.mpf('0.001'),mp.mpf('0.03')
    mp.mp.dps=95 if sg<0 else 140
    lo,hi=mp.mpf('0.001'),mp.mpf('0.03'); q=(hi/lo)**(mp.mpf(1)/(n-1)); eps=lo*q**i
    c1=integ.c1; tau=sg*eps**4/c1; t0=time.time()
    if sg<0: c,S=integ.integral(tau,300,60,56,0.05,60)
    else: c,S=integ.integral(tau,440,60,56,0.03,62)
    return dict(sg=sg,i=i,n=n,tau=mp.nstr(tau,90),t=mp.nstr(c['t'],90),om=mp.nstr(c['om'],90),time=time.time()-t0,S=[[mp.nstr(S[r,k].real,80),mp.nstr(S[r,k].imag,80)] for r in range(4) for k in range(4)])
if __name__=="__main__":
    n=36; jobs=[(sg,i,n) for i in range(n) for sg in (-1,1)]
    with Pool(8) as p, open("results.jsonl","a") as f:
        for r in p.imap_unordered(job,jobs): f.write(json.dumps(r)+"\n"); f.flush(); print(r['sg'],r['i'],round(r['time']),flush=True)
