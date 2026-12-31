import re
L=open('v1.md',encoding='utf-8').read().split('\n')
sec=[(i,re.match(r'^#{2,3} ([0-9.]+)',l).group(1).rstrip('.')) for i,l in enumerate(L,1) if re.match(r'^#{2,3} [0-9]',l)]
def section(i):
    s='head'
    for j,x in sec:
        if j<=i: s=x
    return s
pats={
 's=1/10 (exponent)':r'\bs=\\frac1\{10\}|\bc_s\b|\^\{?-?s[ )}]|\^s\b|\^\{-?\d*s',
 'q':r'(?<![A-Za-z\\{])q(?![A-Za-z])','p=4q':r'4q|W\^p|W\^\{p',
 'M':r'(?<![A-Za-z\\])M(?!_\*|\'|[a-z])','mu':r'\\mu\b(?!_n)','g':r'2g|\+g\)|\bgm_|=10\^\{-4\}|g=10',
 'g_1':r'g_1\b','kappa=1/25':r'A\^\\kappa|A\^\{\\kappa|\\kappa=','m_0':r'm_0\b','m_n':r'm_n\b|m_\{n','Delta_n':r'\\Delta_n','chi_n':r'\\chi_','K_n':r'K_n|K_\{n','Y_n':r'(?<!\()Y_n|Y_\{n|Y_l|Y_0',
 'delta_n':r'\\delta_n\b|\\delta_\{n','sigma_n':r'\\sigma_n|\\sigma_\{n','Q_n':r'Q_n|Q_\{n','Upsilon_n':r'Upsilon','w_n (first non-active)':r'\\mathsf w_n','eta_n':r'\\eta_n','psi_l':r'\\psi_l',
 'u_n^-':r'\\mathfrak u_?[nl]?\^-|\\mathfrak u\^-|mathfrak u_\{?n\'?\}?\^-','u_{n,*}':r'\\mathfrak u_\{n,\*\}|\\mathfrak u_\*','p_{n,i}':r'p_\{n','epsilon=1e-5 (Sect.13)':r'\\epsilon','n_iota':r'n_\\iota','tau_n':r'\\tau_',
}
for k,p in pats.items():
    S={}
    for i,l in enumerate(L,1):
        c=len(re.findall(p,l))
        if c: S[section(i)]=S.get(section(i),0)+c
    first=next((i for i,l in enumerate(L,1) if re.search(p,l) and i>103),None)
    print(f"{k:26s} first after Sect.1: line {first}; "+' '.join(f'{a}({b})' for a,b in S.items()))
