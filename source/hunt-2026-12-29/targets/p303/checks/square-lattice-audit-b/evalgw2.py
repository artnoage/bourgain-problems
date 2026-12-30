import re,glob
from collections import Counter
n=0;o=[];bad=[];c=Counter();dist=[]
for f in sorted(glob.glob('out/gramwall2*.txt')):
    for l in open(f):
        if not l.startswith('type'): continue
        t=l.split(); c[(t[1],int(t[3]))]+=1
        for p in l.split(' fam ')[1].split(None,1)[1].split('||'):
            n+=1; m=re.search(r'\|w_p\|-1 (\S+): d\(omega\^2\) (\S+) pred (\S+) err\(I\) (\S+)',p)
            if not m: bad.append((f,l[:16],p.strip()[:120])); continue
            w,d,pr,e=map(float,m.groups()[:4]); o.append((max(d,pr),d,pr,e,w,l[:16])); dist.append(abs(w))
o.sort(); print('coins',sum(c.values()),'tests',n,'evaluated',len(o),'median %.1e'%o[len(o)//2][0],'max %.1e'%o[-1][0]); print('better than 1e-9',sum(x[0]<1e-9 for x in o)); print('distance %.1e .. %.1e'%(min(dist),max(dist))); print(c); print(bad)
for x in o:
    if x[0]>1e-9: print(x)
