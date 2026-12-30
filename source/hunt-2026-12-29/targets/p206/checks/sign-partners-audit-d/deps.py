#!/usr/bin/env python3
"""Dependency graph of ALL choices in NOTE-SIGN-PARTNERS.md (version 1), extracted by hand from my own reading.
Checks: (1) no cycle; (2) no design object has one of L_1..L_J, L_P, L_G, N_1 among its ancestors;
(3) each large parameter only depends on a positivity constant c_0 that does not depend on that parameter;
(4) global constants C_1,C_2,C_3,R_*,R_0,C_* do not depend on p; the prime p does not depend on any stage >= 1.
The graph is only as good as my reading of the text; the point is to make every dependence explicit."""
import sys
J=3
G={}
def add(name,*deps,design=None):
    assert name not in G,name
    G[name]=set(deps)
# ---------- absolute ----------
add('q_1,zeta_1'); add('n_1','q_1,zeta_1'); add('M_1','q_1,zeta_1','n_1'); add('C_1','n_1'); add('labels c_S,rho_S,On','q_1,zeta_1','n_1','M_1')
add('R_*','C_1'); add('C_2','C_1'); add('R_0','R_*'); add('C_3','C_2','R_0'); add('C(3^7)'); add('C_*','C(3^7)')
add('p','C_*','C_3'); add('alpha_1','C_*','p'); add('kink','p'); add('L(p)','p','kink')
add('state1','p','kink','L(p)','C(3^7)')
# ---------- one generic stage (given state) ----------
S='state'                      # given state: e,alpha,m,S,L_0,Q_f,H_f,x,y,O,E,K
add(S,'state1'); add('R_i,l_i','R_0'); add('delta_i','alpha_1')
design=[]
def d(name,*deps): add(name,*deps); design.append(name)
d('e_+,P',S,'labels c_S,rho_S,On')
d('r_0',S,'e_+,P'); d('theta',S,'r_0')
d('eps_2','R_i,l_i','C_1'); d('delta_1','R_i,l_i','eps_2',S,'C_1')
d('M_0','r_0',S,'delta_1'); d('net','M_0'); d('sigma,x0,y0',S,'net','delta_1')
d('D',S,'sigma,x0,y0'); d('M','M_0'); d('q','M','D'); d('eps','q'); d('zeta_0','eps'); d('zeta_W','M','D','zeta_0')
d('c_W,c_W\'','q','zeta_W'); d('c,c\',rho','c_W,c_W\'','labels c_S,rho_S,On','zeta_W')
d('cells,sheets','M','eps','D',S,'sigma,x0,y0'); d('x0,y0 on Omega','cells,sheets','net','sigma,x0,y0')
d('U,n_U','cells,sheets',S,'r_0'); d('q_0,h_0','x0,y0 on Omega','sigma,x0,y0')
d('A_nu,B_nu (5.6)','q_0,h_0',S,'x0,y0 on Omega','delta_1','U,n_U'); d('xhat,yhat','A_nu,B_nu (5.6)','q_0,h_0',S)
d('S_new','q','q_1,zeta_1','sigma,x0,y0',S)
d('gadgets','q_0,h_0','cells,sheets'); d('chi~,phi~,f','R_i,l_i'); d('X,X\',Psi','chi~,phi~,f','eps_2','c,c\',rho')
d('Gamma_G,A_G,B_G','X,X\',Psi','xhat,yhat','c,c\',rho','eps_2','gadgets','chi~,phi~,f'); d('S_gad','gadgets','chi~,phi~,f')
d('F_G,W_G,F^C,W','gadgets','c,c\',rho','eps_2','chi~,phi~,f',S,'r_0')
d('theta_C','theta','labels c_S,rho_S,On','eps_2'); d('r_1','F_G,W_G,F^C,W','e_+,P'); d('theta_D','F_G,W_G,F^C,W','r_1')
d('F^(1..4)','F_G,W_G,F^C,W','r_1'); d('mu','F^(1..4)'); d('K_n','gadgets',S); d('n_c,covers','e_+,P','F^(1..4)'); d('C(P)','e_+,P')
# tolerance: how small the final errors have to be; depends on design objects only
d('tol','delta_i',S,'K_n','n_c,covers','C(P)','X,X\',Psi','Gamma_G,A_G,B_G','c,c\',rho')
# ---------- non-design ----------
prev='state'; Lprev=None
for j in range(1,J+1):
    dep=['theta','e_+,P',S]+([f'L_{j-1}'] if j>1 else [])
    add(f'c_0(A,{j})',*dep)
    add(f'L_{j}',f'c_0(A,{j})','theta',prev,'tol')
    add(f'Q_{j},H_{j},S_{j}',f'L_{j}',f'c_0(A,{j})',prev,'theta'); prev=f'Q_{j},H_{j},S_{j}'
add('Q^A,H^A,S^A',prev)
add('new part of Q^B*',S,'c,c\',rho','q_0,h_0','A_nu,B_nu (5.6)')
add('c_0(B)','theta','e_+,P'); add('L_P','c_0(B)','theta','new part of Q^B*','tol',f'L_{J}')
add('Q^B,S^B','Q^A,H^A,S^A','new part of Q^B*','L_P','c_0(B)','S_new')
add('Q^C*','Q^B,S^B','X,X\',Psi','Gamma_G,A_G,B_G','gadgets')
add('c_0(C)','theta_C','e_+,P'); add('L_G','c_0(C)','theta_C','Q^C*','tol')
add('Q^C,S^C','Q^C*','L_G','c_0(C)','S_gad','F_G,W_G,F^C,W')
add('L',f'L_{J}','L_P','L_G')
add('c_0(D),N_*','theta_D','e_+,P','L'); add('N_1','c_0(D),N_*','theta_D','Q^C,S^C','L','tol',S)
add('Q^D,S^D','Q^C,S^C','N_1','c_0(D),N_*','theta_D')
add('phi_0,phi','Q^D,S^D','mu','K_n','N_1'); add('A,B (3.4)','phi_0,phi','n_c,covers','C(P)')
add('state_+','Q^D,S^D','A,B (3.4)','F_G,W_G,F^C,W','e_+,P')

miss={x for v in G.values() for x in v}-set(G)
assert not miss,miss
anc={}
def ancestors(x,stack=()):
    if x in stack: raise SystemExit('CYCLE: '+' -> '.join(stack+(x,)))
    if x in anc: return anc[x]
    r=set()
    for y in G[x]: r|={y}|ancestors(y,stack+(x,))
    anc[x]=r; return r
for x in G: ancestors(x)
print('nodes',len(G),'edges',sum(len(v) for v in G.values()),'- no cycle')
big=[f'L_{j}' for j in range(1,J+1)]+['L_P','L_G','N_1']
bad=[(x,b) for x in design for b in big if b in anc[x]]
print('design objects:',len(design),'; design objects depending on L_j, L_P, L_G, N_1:',bad or 'none')
# order L_1<...<L_J<L_P<L_G<N_1
for i,b in enumerate(big):
    assert not any(c in anc[b] for c in big[i:]),b
print('the big parameters are chosen in the order',' < '.join(big),': consistent')
for c0,b in [(f'c_0(A,{j})',f'L_{j}') for j in range(1,J+1)]+[('c_0(B)','L_P'),('c_0(C)','L_G'),('c_0(D),N_*','N_1')]:
    assert b not in anc[c0] and c0 in anc[b]
    print(f'  {c0:12s} is fixed before {b:4s}; depends on big parameters:',[z for z in big if z in anc[c0]] or '-')
for x in ['C_1','C_2','C_3','R_*','R_0','C_*','C(3^7)']: assert 'p' not in anc[x]
assert not any('state' in z for z in anc['p'])
print('C_1,C_2,C_3,R_*,R_0,C_* independent of p; p independent of all states')
