import re, glob, ast
his=set()
for l in open('out/out_author_lemmaF_2_3.txt'):
    m=re.search(r"finite: mu \((-?\d+), (-?\d+)\) mb2 (-?\d+) m \(([^)]*)\) J (\(.*\)) facets",l)
    v=re.search(r"VIOLATION \(([^)]*)\) (\(.*?\)\)) ",l) if not m else None
    if m:
        mu1,mu2,mb=int(m[1]),int(m[2]),int(m[3]); mm=[int(x) for x in m[4].split(',')]; J=ast.literal_eval(m[5])
    elif 'VIOLATION' in l:
        a=l.index('('); s=l[l.index('('):]
        # d tuple, then J tuple
        dep=0
        for i,ch in enumerate(s):
            dep+= ch=='('; dep-= ch==')'
            if dep==0: break
        d=ast.literal_eval(s[:i+1]); rest=s[i+1:].strip(); dep=0
        for i,ch in enumerate(rest):
            dep+= ch=='('; dep-= ch==')'
            if dep==0: break
        J=ast.literal_eval(rest[:i+1]); mu1,mu2,mb=d[:3]; mm=list(d[3:])
    else: continue
    k={():'E',(1,):'A',(2,):'B',(1,2):'D'}
    his.add((mu1+mu2,mb,mu1,tuple(sorted(zip([k[j] for j in J],mm)))))
mine=set()
import os
for f in glob.glob('out/out_t05_*.txt'):
    for l in open(f):
        l=l.strip()
        if l.startswith("("):
            t=ast.literal_eval(l[:l.index(' facets')])
            mine.add((t[1],t[2],t[3],tuple(sorted(zip(t[0],t[4])))))
print(len(his),len(mine),"in mine, not in his:",sorted(mine-his),"in his, not in mine:",sorted(his-mine))
for x in sorted(mine-his):
    n=(x[0],-x[1],-x[2],tuple(sorted((a,-b) for a,b in x[3])))
    print(x,"negative in his list:",n in his)
