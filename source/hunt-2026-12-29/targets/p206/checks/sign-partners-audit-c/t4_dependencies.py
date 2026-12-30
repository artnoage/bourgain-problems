# T4: the choices of Proposition 5.3 and of Section 7 as a directed graph (object -> what it is built from), written down
# from the text of 5.4-5.9, 6, 7.  graphlib raises CycleError if there is a circle.  Then two questions are asked:
#  (A) does any design object depend (directly or not) on one of L_1..L_J, L_P, L_G, N_1 ?
#  (B) does R_0, C_2, C_3 or R_* depend on p ?
from graphlib import TopologicalSorter
D={}
def dep(x,*ys): D.setdefault(x,set()).update(ys); [D.setdefault(y,set()) for y in ys]
# absolute objects
dep('q1'); dep('zeta1','q1'); dep('n1','q1'); dep('M1','n1','q1'); dep('C1','n1'); dep('R_*','C1'); dep('C2','C1')
dep('On,c_S,c_S\',rho_S','q1','zeta1','n1','M1')
# one stage: data
for z in ('STATE','R','delta'): dep(z)
dep('R','R_*'); dep('l','R')
dep('e_+','STATE','On,c_S,c_S\',rho_S'); dep('P','e_+'); dep('r0','STATE','e_+'); dep('theta','STATE','r0')
dep('eps2','l','C1'); dep('delta1','l','eps2','C1','STATE'); dep('M0','r0','delta1','STATE'); dep('Nset','M0')
dep('sigma,x0,y0','Nset','delta1','STATE'); dep('Dim','sigma,x0,y0','STATE'); dep('M','M0'); dep('q','M','Dim'); dep('eps','q'); dep('zeta0','eps')
dep('c,c\',rho','On,c_S,c_S\',rho_S','q','zeta0','M','Dim'); dep('cells,sheets','M','eps','Dim')
dep('U,nU','cells,sheets','r0','STATE','sigma,x0,y0'); dep('q0,h0','cells,sheets','sigma,x0,y0')
dep('A,B of 5.6','q0,h0','U,nU','delta1','STATE'); dep('xhat,yhat','A,B of 5.6','q0,h0','STATE'); dep('S_new','q','q1','sigma,x0,y0','STATE')
dep('gadget functions (4.4,4.5)','l'); dep('gadgets,tau','q0,h0','cells,sheets')
dep('vartheta1,2','eps2'); dep('X,X\',Psi','gadget functions (4.4,4.5)','vartheta1,2','c,c\',rho','gadgets,tau')
dep('Gamma_G,A_G,B_G','xhat,yhat','X,X\',Psi','c,c\',rho','eps2','gadgets,tau'); dep('S_gad','gadgets,tau')
dep('F_G,W_G,F^C,W','gadgets,tau','c,c\',rho','eps2','gadget functions (4.4,4.5)','STATE','r0')
dep('theta_C','theta','eps2','On,c_S,c_S\',rho_S'); dep('r1','F_G,W_G,F^C,W','P'); dep('theta_D','F_G,W_G,F^C,W','r1'); dep('F^(i),mu','F_G,W_G,F^C,W','r1')
dep('K_n','gadgets,tau','l','STATE'); dep('C(P)','P'); dep('n_c','P','F^(i),mu'); dep('threshold for |phi_0|','n_c','C(P)','K_n','STATE')
design=['e_+','P','r0','theta','eps2','delta1','M0','Nset','sigma,x0,y0','Dim','M','q','eps','zeta0','c,c\',rho','cells,sheets','U,nU','q0,h0','A,B of 5.6','xhat,yhat','S_new','gadgets,tau','vartheta1,2','X,X\',Psi','Gamma_G,A_G,B_G','S_gad','F_G,W_G,F^C,W','theta_C','r1','theta_D','F^(i),mu','K_n','C(P)','n_c','threshold for |phi_0|']
# parameters chosen at the end, in this order
J=3; prev=[]
for j in range(1,J+1):
    dep('c0(5.5,%d)'%j,'theta','P','STATE',*(['L_%d'%(j-1)] if j>1 else []))
    dep('L_%d'%j,'c0(5.5,%d)'%j,'threshold for |phi_0|','delta',*design,*(['L_%d'%(j-1),'Q_%d,H_%d'%(j-1,j-1)] if j>1 else ['STATE']))
    dep('Q_%d,H_%d'%(j,j),'L_%d'%j,'theta','c0(5.5,%d)'%j,*(['Q_%d,H_%d'%(j-1,j-1)] if j>1 else ['STATE']))
dep('Q^A,H^A','Q_%d,H_%d'%(J,J)); dep('Q^B*,H^B*','Q^A,H^A','c,c\',rho','A,B of 5.6','q0,h0')
dep('c0(5.6(7))','theta','P'); dep('L_P','L_%d'%J,'c0(5.6(7))','Q^B*,H^B*'); dep('Q^B,H^B','L_P','Q^B*,H^B*','S_new','theta')
dep('Q^C*,H^C*','Q^B,H^B','X,X\',Psi','Gamma_G,A_G,B_G'); dep('c0(5.7(6))','theta_C','P'); dep('L_G','L_P','Q^C*,H^C*','c0(5.7(6))')
dep('Q^C,H^C,S^C','L_G','Q^C*,H^C*','theta_C','S_gad'); dep('L','L_G'); dep('c0,N_*(5.8(3))','theta_D','P','L')
dep('N_1','L','c0,N_*(5.8(3))','Q^C,H^C,S^C','threshold for |phi_0|','delta','STATE'); dep('Q^D,H^D,S^D','N_1','Q^C,H^C,S^C','theta_D','c0,N_*(5.8(3))')
dep('phi_0','Q^D,H^D,S^D','K_n'); dep('phi','phi_0','F^(i),mu','N_1'); dep('A_nu,B_nu (5.9)','phi','n_c','C(P)'); dep('NEW STATE','Q^D,H^D,S^D','A_nu,B_nu (5.9)','F_G,W_G,F^C,W')
order=list(TopologicalSorter(D).static_order()); print('one stage: no circle;',len(D),'objects,',sum(map(len,D.values())),'arrows')
def anc(x,seen=None):
    seen=set() if seen is None else seen
    for y in D[x]:
        if y not in seen: seen.add(y); anc(y,seen)
    return seen
late={'L_%d'%j for j in range(1,J+1)}|{'L_P','L_G','L','N_1'}
bad=[(x,sorted(anc(x)&late)) for x in design if anc(x)&late]
print('(A) design objects that depend on L_1,...,N_1:',bad or 'none')
print('    N_1 depends on phi_0, phi or the A_nu, B_nu ?',sorted(anc('N_1')&{'phi_0','phi','A_nu,B_nu (5.9)'}) or 'no')
# Section 7
E={}
def d2(x,*ys): E.setdefault(x,set()).update(ys); [E.setdefault(y,set()) for y in ys]
d2('C1'); d2('R_*','C1'); d2('C2','C1'); d2('R_0','R_*'); d2('R_i,l_i','R_0'); d2('C(3^7)'); d2('C_*','C(3^7)'); d2('C3','C2','R_0'); d2('p','C3','C_*'); d2('alpha_1','p','C_*')
d2('state 1','p','C_*'); d2('delta_i','alpha_1'); d2('states i+1','state 1','R_i,l_i','delta_i'); d2('q,h','states i+1')
print('Section 7: no circle; order:',' -> '.join(TopologicalSorter(E).static_order()))
def anc2(x,seen=None):
    seen=set() if seen is None else seen
    for y in E[x]:
        if y not in seen: seen.add(y); anc2(y,seen)
    return seen
print('(B) constants that depend on p:',[x for x in ('R_*','C2','R_0','R_i,l_i','C_*','C3') if 'p' in anc2(x)] or 'none')
