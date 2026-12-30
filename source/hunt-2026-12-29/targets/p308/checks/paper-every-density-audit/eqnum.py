import re
src=open('p308-lyapunov-exponents-strip-every-bounded-density.tex').read().split('\n')
sec=0; app=False; n=0; names={}
i=0
env=None; buf=[]; start=None
for ln,line in enumerate(src,1):
    if line.startswith('\\appendix'): app=True; sec=0
    m=re.match(r'\\section\{',line)
    if m: sec+=1; n=0
    s=chr(64+sec) if app else str(sec)
    if env is None:
        m=re.search(r'\\begin\{(equation|gather|align|multline|alignat)\}',line)
        if m:
            env=m.group(1); buf=[]; start=ln
    if env:
        buf.append((ln,line))
        if '\\end{'+env+'}' in line:
            txt='\n'.join(l for _,l in buf)
            if env in('equation','multline'):
                n+=1
                for lab in re.findall(r'\\label\{([^}]*)\}',txt): names[lab]=(f'({s}.{n})',start)
                if not re.findall(r'\\label\{([^}]*)\}',txt): print('unlabelled numbered',s,n,start)
            else:
                # rows, ignoring inner environments
                depth=0; rows=['']; j=0
                body=txt
                body=re.sub(r'^.*?\\begin\{'+env+r'\}','',body,flags=re.S)
                body=body[:body.rfind('\\end{'+env+'}')]
                k=0
                while k<len(body):
                    if body.startswith('\\begin{',k): depth+=1; rows[-1]+=body[k]; k+=1; continue
                    if body.startswith('\\end{',k): depth-=1; rows[-1]+=body[k]; k+=1; continue
                    if body.startswith('\\\\',k) and depth==0: rows.append(''); k+=2; continue
                    rows[-1]+=body[k]; k+=1
                for r in rows:
                    if '\\notag' in r or '\\nonumber' in r: continue
                    if r.strip()=='' : continue
                    n+=1
                    for lab in re.findall(r'\\label\{([^}]*)\}',r): names[lab]=(f'({s}.{n})',start)
            env=None
for k,v in names.items(): print(v[0],k,'line',v[1])
