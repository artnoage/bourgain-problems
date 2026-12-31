import re,difflib,sys
def paras(fn):
    t=open(fn,encoding='utf8').read().split('\n')
    out=[]
    for i,l in enumerate(t,1):
        if l.strip(): out.append((i,l.strip()))
    return out
K=paras('NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.audited.md'); L=paras('NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md')
setK={l:i for i,l in K}
same=[(i,setK[l]) for i,l in L if l in setK]
print('paragraphs in L',len(L),'identical to one in K',len(same))
tot=sum(len(l) for i,l in L); sm=sum(len(l) for i,l in L if l in setK)
print('chars',tot,'identical',sm)
# list of identical line ranges
rng=[];
for i,j in same: 
    rng.append((i,j))
print(rng)
