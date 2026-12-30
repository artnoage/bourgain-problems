"""final statistics of the tests of Section 10: a later run (more nodes) replaces an earlier run of the same half box"""
import re,glob
def parse(files):
    D={}
    for f in files:
        name=None
        for line in open(f):
            m=re.match(r"== (.*?) K=(\d+) q=(\d+)",line)
            if m: name=(m.group(1),m.group(2),m.group(3)); continue
            m=re.match(r"\s+([LR]) p=(\d+) p1=(\d+) h=(\S+) sig=(-?\d+) dcount=(-?\d+) (\S+) conv=(\S+) qerr=(\S+) smallest=(\S+) next=(\S+) C20>=(\S+)",line)
            if m and name:
                D[(name,m.group(1))]=dict(p=int(m.group(2)),p1=int(m.group(3)),sig=int(m.group(5)),dc=int(m.group(6)),conv=m.group(8)=='True',small=float(m.group(10)),next=float(m.group(11)),c20=None if m.group(12)=='-' else float(m.group(12)))
    return D
def report(tag,D):
    n=len(D); conv=[v for v in D.values() if v['conv']]
    print(tag,'half boxes',n,'converged',len(conv),'agree (all)',sum(v['sig']==v['dc'] for v in D.values()),'agree (converged)',sum(v['sig']==v['dc'] for v in conv),'signature nonzero',sum(v['sig']!=0 for v in D.values()),'max p',max(v['p'] for v in D.values()),
      'max next/smallest',max(v['next']/v['small'] for v in conv if v['p']>0),'max C20',max(v['c20'] for v in D.values() if v['c20'] is not None),'p<P nonconv',[k for k,v in D.items() if not v['conv']])
report('random test:',parse(sorted(glob.glob('c10b_*.out'))+sorted(glob.glob('c10c_*.out'))+sorted(glob.glob('c10d_*.out'))))
report('acceleration two:',parse(sorted(glob.glob('acc2_*.out'))))
