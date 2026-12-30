# read (4.1) and Table 2 directly from the .tex and compare with the typed data in my_finite_facts.py
import re
tex=open('../v1/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.tex').read()
def parse(s):
    s=s.replace('\\,','').replace(' ','').replace('\\qquad','').replace('&','')
    out={}
    for m in re.finditer(r'([+-]?)(\d*)\\unit(?:\{(\d+)\}|(\d))',s):
        sg=-1 if m.group(1)=='-' else 1; c=int(m.group(2)) if m.group(2) else 1; n=int(m.group(3) or m.group(4))
        out[n]=out.get(n,0)+sg*c
    return out
i=tex.index(r'\label{eq:patterns}'); blk=tex[i:tex.index(r'\end{aligned}',i)]
pats={}
for nm in ('bal','bbe','bga','bze'):
    a=blk.index('\\'+nm+'&='); rest=blk[a+len(nm)+3:]; e=re.search(r',&|,\\\\|,\n|\n',rest).start(); pats[nm]=parse(rest[:e])
print(pats)
i=tex.index(r'vector & products with'); blk=tex[i:tex.index(r'\end{tabular}',i)]
rows=[]
for line in blk.split('\n'):
    m=re.match(r'^\$(L\^1|L\^2|L\^3|S\^0|S\^1|k\^A|k\^B|k\^P|k\^M)=(.*?)\$ & \$(.*?)\$ & \$(.*?)\$',line)
    if m:
        pr=[int(x) for x in re.findall(r'-?\d+',(m.group(3)+' , '+m.group(4)).replace('\\,','').replace('\\ ',''))]
        rows.append((m.group(1),parse(m.group(2)),pr))
def tr(d,s): return {n+s:x for n,x in d.items()}
def ip(d,e): return sum(x*e.get(n,0) for n,x in d.items())
P=[pats[q] for q in ('bal','bbe','bga','bze')]; P=P+[tr(p,44) for p in P]
for nm,d,pr in rows:
    ok=sum(abs(x) for x in d.values())==6 and sum(d.values())==0 and sum(n*x for n,x in d.items())==0 and sum(n*n*x for n,x in d.items())==0
    print(nm,d,pr,"sextic:",ok,"products:",[ip(d,p) for p in P]==pr)
import importlib.util,sys
from sympy import isprime; print("2147483629 prime:",isprime(2147483629))
