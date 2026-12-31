import re
L=open('NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md',encoding='utf-8').read().split('\n')
# position of each statement and each numbered formula
defs={}
for i,l in enumerate(L,1):
    for m in re.finditer(r'\*\*(Lemma|Proposition|Theorem) ([0-9]+(?:\.[0-9]+)?)',l): defs.setdefault((m.group(1),m.group(2)),i)
    m=re.match(r'^\*\*Corollary',l)
    if m: defs[('Corollary','')]=i
tags={}
for i,l in enumerate(L,1):
    for m in re.finditer(r'\\tag\{([0-9]+\.[0-9]+)\}',l): tags[m.group(1)]=i
sec=[(i,l) for i,l in enumerate(L,1) if re.match(r'^#{2,3} ',l)]
def section(i):
    s=''
    for j,l in sec:
        if j<=i: s=l.strip('# ').split(' ')[0].rstrip('.')
    return s
uses={}
for i,l in enumerate(L,1):
    # expand "Lemmas 5.1, 5.2 and 6.2(a)"
    for m in re.finditer(r'(Lemma|Proposition|Theorem)s? ((?:[0-9]+(?:\.[0-9]+)?(?:\([a-z′]\))?(?:, | and |–)?)+)',l):
        for x in re.finditer(r'([0-9]+(?:\.[0-9]+)?)(\([a-z′]\))?',m.group(2)):
            uses.setdefault((m.group(1),x.group(1)),[]).append((i,x.group(2) or ''))
tuse={}
for i,l in enumerate(L,1):
    ll=re.sub(r'\\tag\{[0-9.]+\}','',l)
    for m in re.finditer(r'\(([0-9]+\.[0-9]+)\)',ll): tuse.setdefault(m.group(1),[]).append(i)
print('STATEMENTS: definition line, uses (line:section)')
for k in sorted(defs,key=lambda k:defs[k]):
    u=[x for x in uses.get(k,[]) if x[0]!=defs[k]]
    fw=[x for x in u if x[0]<defs[k]]
    print(f"{k[0]} {k[1]} @{defs[k]} ({section(defs[k])}): "+', '.join(f"{a}{b}[{section(a)}]" for a,b in u)+('   FORWARD: '+', '.join(f'{a}[{section(a)}]' for a,b in fw) if fw else ''))
print('\nFORMULAS with uses before their definition:')
for t in sorted(tags,key=lambda t:tags[t]):
    fw=[i for i in tuse.get(t,[]) if i<tags[t]]
    if fw: print(t,'@',tags[t],section(tags[t]),' used before at ',[f'{i}[{section(i)}]' for i in fw])
print('\nFORMULAS never used again:',[t for t in tags if not [i for i in tuse.get(t,[]) if i!=tags[t]]])
print('references to formulas that do not exist:',[t for t in tuse if t not in tags])
print('references to statements that do not exist:',[k for k in uses if k not in defs])
