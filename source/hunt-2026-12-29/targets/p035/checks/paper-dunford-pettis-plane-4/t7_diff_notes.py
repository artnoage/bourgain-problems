"""Independent comparison of parts of the .tex with the public notes (words and formulas as tokens). Prints every difference."""
import re,sys,difflib
S='notes/'
UNI={'ℝ':r'\mathbb R','ℤ':r'\mathbb Z','ℕ':r'\mathbb N','𝕋':r'\mathbb T','𝔼':r'\mathbb E','ℙ':r'\mathbb P','ℚ':r'\mathbb Q','𝟏':r'\mathbf 1','𝟙':r'\mathbf 1'}
import unicodedata
for c in range(0x1D400,0x1D800):
    ch=chr(c); n=unicodedata.name(ch,''); b=unicodedata.normalize('NFKC',ch)
    if n.startswith('MATHEMATICAL SCRIPT') or n.startswith('MATHEMATICAL BOLD SCRIPT'): UNI.setdefault(ch,r'\mathcal '+b)
    elif 'SANS-SERIF' in n: UNI.setdefault(ch,r'\mathsf '+b)
    elif 'DOUBLE-STRUCK' in n: UNI.setdefault(ch,r'\mathbb '+b)
for ch,b in {'ℐ':'I','ℋ':'H','ℰ':'E','ℱ':'F','ℒ':'L','ℳ':'M','ℛ':'R','ℬ':'B'}.items(): UNI[ch]=r'\mathcal '+b
UNI['𝜼']=r'\boldsymbol\eta'; UNI['⁺']='^+'
def notes(*f): return '\n'.join(open(S+x,encoding='utf-8').read() for x in f)
tex=open('paper.tex',encoding='utf-8').read()
def between(a,b): i=tex.index(a); return tex[i+len(a):tex.index(b,i)]
def norm(t,istex):
    if istex:
        t=re.sub(r'\\begin\{longtable\}.*?\\endfoot',' ',t,flags=re.S)
        t=re.sub(r'\\(begin|end)\{(itemize|enumerate|longtable|quotation|center)\}',' ',t); t=re.sub(r'\\hline',' ',t)
        for _ in range(4):
            t=re.sub(r'\\tgt\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}',r'\1',t); t=re.sub(r'\\tgt\{[^{}]*\}','',t)
            t=re.sub(r'\\lk\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}',r'\1',t)
        t=re.sub(r'\\S\{\}','§',t); t=re.sub(r'\\(Sec|Sub|Part|Group)(\[[^\]]*\])?',' ',t)
        t=re.sub(r'\\item(\[[^\]]*\])?',' ',t); t=re.sub(r'\\(new|run|stm|prf|itm|clearpage)\b',' ',t)
        t=t.replace(r'\mathbf I',r'\mathsf I').replace('{}[','[')
        t=re.sub(r'\\begin\{gathered\}|\\end\{gathered\}|\\\\','',t)
    t=t.replace('`','')
    for u,v in UNI.items(): t=t.replace(u,' '+v+' ')
    t=re.sub(r'\\(textbf|emph|textit)\b','',t); t=re.sub(r'\\(mathbb|mathcal|mathsf|mathbf) (\w)(?=[_\w])',r'\\\1 \2 ',t); t=re.sub(r'^ *```(math)?','',t,flags=re.M); t=re.sub(r'^math$','',t,flags=re.M); t=t.replace('**','').replace('*','')
    t=t.replace('``','"').replace("''",'"').replace('“','"').replace('”','"').replace('--','–').replace('~',' ').replace('′',"'").replace('$','')
    t=re.sub(r'\\tag\{((?:[^{}]|\{[^{}]*\})*)\}',r'(\1)',t); t=re.sub(r'\\qquad|\\quad|\\,|\\;|\\!|\\ ',' ',t); t=re.sub(r'\\\(|\\\)|\\\[|\\\]',' ',t)
    t=re.sub(r'\\tfrac','\\\\frac',t); t=re.sub(r'\\bigl|\\bigr|\\Bigl|\\Bigr','',t); t=re.sub(r'^#+ ','',t,flags=re.M); t=re.sub(r'^- |^\* ','',t,flags=re.M)
    t=re.sub(r'[{}|]',' ',t); t=re.sub(r'\\',' \\\\',t); t=re.sub(r'([^\w\\\s])',r' \1 ',t); return t.split()
def show(name,a,b,ctx=6,minlen=1):
    A,B=norm(a,False),norm(b,True); sm=difflib.SequenceMatcher(None,A,B,autojunk=False); n=0
    print('=====',name,len(A),'tokens of the note,',len(B),'tokens of the paper')
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': continue
        x,y=' '.join(A[i1:i2]),' '.join(B[j1:j2]); n+=1
        cut=lambda z:z if len(z)<700 else z[:330]+' [...] '+z[-330:]
        print(f'{n}. ... {" ".join(A[max(0,i1-ctx):i1])} >>>\n   NOTE : {cut(x)}\n   PAPER: {cut(y)}')
if __name__=='__main__':
    w=sys.argv[1]
    if w=='R':
        t=notes('NOTE-REDUCTION-TO-ARCS.md'); i=t.index('## 2.'); j=t.index('## 4.'); show('R',t[i:j],between('%%BEGIN R','%%END R'))
    if w=='P':
        t=notes('NOTE-PLANE-UNIFORM-MODULI.md','NOTE-PLANE-UNIFORM-MODULI-2.md'); print([m.group(0) for m in re.finditer(r'^#+ .*$',t,flags=re.M)])
        i=t.index('## 2.'); j=t.index('## 7.') if '## 7.' in t else len(t); show('P',t[i:j],between('%%BEGIN P','%%END P'))
    if w=='Q':
        t=notes('NOTE-DUNFORD-PETTIS-PLANE.md','NOTE-DUNFORD-PETTIS-PLANE-2.md','NOTE-DUNFORD-PETTIS-PLANE-3.md'); print([m.group(0) for m in re.finditer(r'^#+ .*$',t,flags=re.M)])
        i=t.index('## 0.'); show('Q',t[i:],between('%%BEGIN Q','%%END Q'))
