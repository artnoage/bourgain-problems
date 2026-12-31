import re,difflib,sys
def paras(fn):
    t=open(fn,encoding='utf8').read().split('\n')
    return [(i,l.strip()) for i,l in enumerate(t,1) if l.strip()]
K=paras('NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.audited.md'); L=paras('NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md')
def toks(s): return re.findall(r'\\[A-Za-z]+|[A-Za-z]+|\d+(?:\.\d+)?|\s+|.',s)
a,b=int(sys.argv[1]),int(sys.argv[2])   # L line range
ka,kb=int(sys.argv[3]),int(sys.argv[4]) # K line range
Ks=[(i,l,toks(l)) for i,l in K if ka<=i<=kb]
Ls=[(i,l,toks(l)) for i,l in L if a<=i<=b]
used=set()
def best(t):
    bi=None;br=0
    for i,l,tk in Ks:
        sm=difflib.SequenceMatcher(None,t,tk,autojunk=False)
        if sm.real_quick_ratio()<=br or sm.quick_ratio()<=br: continue
        r=sm.ratio()
        if r>br: br=r;bi=(i,l,tk)
    return bi,br
for i,l,t in Ls:
    bi,br=best(t)
    if br>0.999: print(f'L{i} = K{bi[0]}'); used.add(bi[0]); continue
    if br<0.45: print(f'\nL{i} NEW (best K{bi[0] if bi else None} {br:.2f}): {l[:200]}...'); continue
    used.add(bi[0])
    sm=difflib.SequenceMatcher(None,bi[2],t,autojunk=False)
    out=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        o=''.join(bi[2][i1:i2]); n=''.join(t[j1:j2])
        if tag=='equal': out.append(o if len(o)<60 else o[:25]+' ~~ '+o[-25:])
        else: out.append('[-'+o+'-]' if o else ''); out.append('{+'+n+'+}' if n else '')
    print(f'\nL{i} ~ K{bi[0]} ({br:.2f}): '+''.join(out))
print('\nK paragraphs in range not matched:',[i for i,l,t in Ks if i not in used])
