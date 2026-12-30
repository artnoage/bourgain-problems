"""table for Section 7.1 of the report from the outputs of flow3.py (a repeated coin replaces the first run of the same coin)"""
import re,sys,glob,os,collections
R=os.path.dirname(os.path.abspath(__file__))+'/runs/'
runs=collections.OrderedDict()
for f in sorted(glob.glob(R+'flow3_r*.out'),key=lambda s:(s.endswith('b.out'),s)):
    for co in re.split(r'(?m)^coin ',open(f).read())[1:]:
        h=co.split('\n')[0].split(); key=(int(h[3]),int(h[0]),int(h[1])); st=[]
        for l in co.split('\n')[1:]:
            m=re.search(r'J=\(([^)]*)\) mu=\(([^)]*)\).* (\w{4}) flow (\w+) .*h_j\^2 on V_J \[(.*?)\] -> (\S+) at rho\+([\d.]+) \((\d+) steps\) crossings (\[.*?\]) min flat ([\d.]+) .*M1,M2 ([\d.]+) ([\d.]+)',l)
            if m: st.append((m.group(1).strip(', '),m.group(6),float(m.group(10)),m.group(9),[float(a) for a in re.findall(r'float64\(([-\d.]+)\)',m.group(5))],float(m.group(7)),min(float(m.group(11)),float(m.group(12)))))
            elif l.strip(): st.append(('?',l.strip()[:80],9,'[]',[],0,9))
        runs[key]=st
tab=collections.OrderedDict()
for key in sorted(runs):
    r=key[0]; st=runs[key]; t=tab.setdefault(r,dict(n=0,fin=collections.Counter(),where=collections.Counter(),flat=9.,cr=0,h=set(),bad=[],rho=0.,m=9.)); t['n']+=1
    t['fin'][st[-1][1]]+=1; t['where'][st[-1][0]]+=1; t['flat']=min([t['flat']]+[s[2] for s in st]); t['cr']+=sum(s[3]!='[]' for s in st); t['h']|={abs(round(a,3)) for s in st for a in s[4]}; t['rho']=max(t['rho'],sum(s[5] for s in st)); t['m']=min([t['m']]+[s[6] for s in st])
    if not st[-1][1].startswith('FOLD'): t['bad'].append((key,st[-1][1]))
for r,t in tab.items(): print(r,t)
stage=collections.Counter()
for key,st in runs.items():
    for s in st: stage[(key[0],{'':'U','1':'W_i','2':'W_i','1, 2':'W_12'}.get(s[0],s[0]),s[1])]+=1
print('events per stage'); [print('  ',k,v) for k,v in sorted(stage.items())]
tot=collections.Counter()
for (r,a,e),v in stage.items(): tot[(a,e)]+=v
print('all r',sorted(tot.items())); print('starts',sum(t['n'] for t in tab.values()))
print('coins with a crossing',[(k,[(s[0],s[3]) for s in st if s[3]!='[]']) for k,st in runs.items() if any(s[3]!='[]' for s in st)])
print('total rho: max %.3f'%max(sum(s[5] for s in st) for st in runs.values()))
