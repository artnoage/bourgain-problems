import re
L=open('NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md',encoding='utf-8').read().split('\n')
sec=[(i,re.match(r'^#{2,3} ([0-9.]+)',l).group(1).rstrip('.')) for i,l in enumerate(L,1) if re.match(r'^#{2,3} [0-9]',l)]
def section(i):
    s='head'
    for j,x in sec:
        if j<=i: s=x
    return s
pats={
 'M_0=10^15':r'M_0\b|10\^\{15\}','q=10^8':r'(?<![A-Za-z\\{_|])q(?![A-Za-z_(])','s=1/10':r's=\\frac1\{10\}|\bc_s\b|\^s\b|\^\{-?\d*s','mu=10^-3':r'\\mu\b(?!_n)','g=10^-4':r'2g|\+g\)|\bgm_|g=10',
 'gamma=1/25':r'\\gamma\b','m_0':r'm_0\b','m_*(f,M)':r'm_\*','A_*':r'A_\*','m_n':r'm_n\b|m_\{n','Delta_n':r'\\Delta_n','chi_n':r'\\chi_','K_n':r'(?<!\\mathcal )K_n|(?<!\\mathcal )K_\{n','Y_n':r'(?<!\()Y_n|Y_\{n|Y_l|Y_0',
 'delta_n':r'\\delta_n\b|\\delta_\{n','sigma_n':r'\\sigma_n|\\sigma_\{n','Q_n':r'Q_n|Q_\{n','Upsilon_n':r'Upsilon','n_2':r'n_2\b','S_*,S_V,S_E':r'S_\*|S_V|S_E','D_n':r'D_n\b','eta_n':r'\\eta_n','psi_n':r'\\psi_n|\\psi_\{n','zeta(l)':r'\\zeta=2','n^circ':r'n\^\\circ',
 'u_n^-':r'\\mathfrak u_?[nl]?\^-|\\mathfrak u\^-|mathfrak u_\{?n\'?\}?\^-','u_{n,*}':r'\\mathfrak u_\{n,\*\}|\\mathfrak u_\*','p_{n,i}':r'p_\{n','K_N (quadruples)':r'\\mathcal K_N','n_iota':r'n_\\iota','tau_n':r'\\tau_n','n_N':r'n_N\b','C_1(f,M)':r'C_1\b','C_0(f)':r'C_0\b','Theta_L':r'\\Theta_L',
}
for k,p in pats.items():
    S={}
    for i,l in enumerate(L,1):
        c=len(re.findall(p,l))
        if c: S[section(i)]=S.get(section(i),0)+c
    first=next((i for i,l in enumerate(L,1) if re.search(p,l) and i>111),None)
    print(f"{k:20s} first after Sect.1: line {first}; "+' '.join(f'{a}({b})' for a,b in S.items()))
