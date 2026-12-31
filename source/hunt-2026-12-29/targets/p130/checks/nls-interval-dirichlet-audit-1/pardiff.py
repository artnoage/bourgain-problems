# word diff between paragraphs of [K] sections 2,3 and of the new text sections 2, 3.1-3.5
import re,difflib,sys
L=open('NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md',encoding='utf8').read().split('\n')
K=open('NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.audited.md',encoding='utf8').read().split('\n')
def sec(T,start,end):
    s=[i for i,l in enumerate(T) if l.startswith(start)][0]
    e=[i for i,l in enumerate(T) if l.startswith(end)][0]
    return [l for l in T[s:e] if l.strip()], s
l,ls=sec(L,'## 2.','### 3.6')
k,ks=sec(K,'## 2.','## 4.')
tok=lambda s: re.findall(r'\\[A-Za-z]+|[A-Za-z]+|\d+|\s+|.',s)
for x in l:
    best=max(k,key=lambda y: difflib.SequenceMatcher(None,x,y,autojunk=False).quick_ratio()*0.3+difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()*0.7 if abs(len(x)-len(y))<0.7*max(len(x),len(y)) else 0)
    r=difflib.SequenceMatcher(None,x,best,autojunk=False).ratio()
    if x==best: print('=== SAME:',x[:90]); continue
    if r<0.55: print('+++ NEW :',x[:200]); continue
    print('~~~ CHANGED (%.2f): %s'%(r,x[:90]))
    a,b=tok(best),tok(x)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op!='equal':
            print('      [K] <<',''.join(a[max(0,i1-3):i2+2]),'>>   [L] <<',''.join(b[max(0,j1-3):j2+2]),'>>')
