# ratio of the values for different h in lemma34.txt (uniformity in h)
import re
L=open('lemma34.txt',encoding='utf-8').read().splitlines()
sec=None; D={}
for l in L:
    if ' Lemma ' in l and 'max over' in l: sec=l.split(':')[0]; continue
    m=re.match(r'\s*(.+?)\s+h=([\d.]+)\s+((?:[\d.]+ )+)\s*slope',l)
    if m and sec: D.setdefault((sec,m.group(1)),{})[float(m.group(2))]=[float(x) for x in m.group(3).split()]
for s in sorted({k[0] for k in D}):
    worst=[]
    for (ss,n),v in D.items():
        if ss!=s: continue
        hs=sorted(v,reverse=True); 
        for h in hs[1:]:
            for j,(a,b) in enumerate(zip(v[hs[0]],v[h])):
                worst.append((b/a,n,h,j))
    print(s,'largest value(h)/value(1):',max(worst),' smallest:',min(worst))
