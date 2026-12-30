"""which words (i,j,i',j') occur for random coins?  auditor's code"""
from flow2 import *
from collections import Counter
from multiprocessing import Pool
def pat(ph):
    """(i,j,i',j') from the phase types: number of D-phases in each of the four strings"""
    n=len(ph); k0=ph.index('N'); p=ph[k0:]+ph[:k0]; out=[]; c=None
    for x in p[1:]+['N']:
        if c is None: c=0
        if x[0]=='D': c+=1
        if x in('N','G'): out.append(c); c=0
    return tuple(out)
def job(seed):
    rng=np.random.default_rng(99000+seed); st=Counter()
    for _ in range(60):
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr): st['bad']+=1; continue
        W=word(cr); L=[l for _,l in W]; r=len(L)
        if r<8 or r%2: st['bad']+=1; continue
        phs=parse(L)
        if not phs: st['noparse']+=1; continue
        ps={min(min(q,(q[2],q[3],q[0],q[1])),min((q[1],q[0],q[3],q[2]),(q[3],q[2],q[1],q[0]))) for q in (pat(list(ph)) for ph in phs)}
        st[(r,tuple(sorted(ps)))]+=1
    return st
if __name__=='__main__':
    tot=Counter()
    with Pool(2) as p:
        for s in p.imap_unordered(job,range(int(sys.argv[1]))): tot+=s
    for k,v in sorted(tot.items(),key=lambda x:str(x)): print(k,v)
