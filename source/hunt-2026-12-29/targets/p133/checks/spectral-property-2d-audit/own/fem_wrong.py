"""FEM (non-rigorous): what happens with wrong or missing conditions (test of the signs in Lemma 6)."""
exec(open('fem_check.py').read().split("print('--- L1 (k=3) ---')")[0])
print('L2 l=0 (w,Q1)=0            ',best(0,1,[{'Q1':1}]),'   J1>0: must be negative')
print('L2 l=0 (w,Q2)=0            ',best(0,1,[{'Q2':1}]),'   J2>0: must be negative')
for c in (0.1,0.2,0.3,0.35,0.4,0.5,0.7,1.0):
    print('L2 l=0 (w,Q1+%.2f Q2)=0  '%c,best(0,1,[{'Q1':1,'Q2':c}])[0],'   J1+2cJ3+c^2J2 = %.4f'%(1.00576-2*c*4.4705+c*c*12.7804))
print('L1 l=0 (w,Q1)=0            ',best(0,3,[{'Q1':1}]))
print('L1 l=1 (w,dQ)=0            ',best(1,3,[{'dQ':1}]))
print('L2 l=1 with V1 (k=3)       ',best(1,3,[]))
