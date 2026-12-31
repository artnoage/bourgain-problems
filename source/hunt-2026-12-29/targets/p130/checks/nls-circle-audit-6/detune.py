# Does the action of LOW modes detune a resonant index which contains only HIGH modes?  Order six, part b^2 of the integrable terms.
# omega_n = d Z / d I_n ;  Z_6 = b^2 sum c(i,j,n) I_i I_j I_n + ...   (exact rational numbers from sextic.py)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from sextic import z6_b2
from fractions import Fraction as Fr
def c(i,j,n): return z6_b2(tuple(sorted((i,j,n))),tuple(sorted((i,j,n))))
print('periodic: coefficient of I_i I_j I_n in Z_6 (b=1), times n^2')
for (i,j) in ((0,1),(1,-1),(1,1),(0,0),(1,2)):
    print('  (i,j) =',(i,j),[float(c(i,j,n)*n*n) for n in (10,20,40,80,160)])
def shift(k,low):                       # contribution of the low actions to k.omega , low = dict mode->action
    tot=Fr(0); L=sorted(low)
    for n,kn in k.items():
        for x in range(len(L)):
            for y in range(x,len(L)):
                tot+=kn*c(L[x],L[y],n)*low[L[x]]*low[L[y]]
    return tot
print('six high letters  k = 2e_l+e_(l+3)-2e_(l+2)-e_(l-1) , low actions I_0=1, I_1=1/2, I_-1=3/4 :  l^4 * (k.omega)_low')
for l in (10,20,40,80,160):
    k={l:2,l+3:1,l+2:-2,l-1:-1}; assert sum(k.values())==0 and sum(a*b for a,b in k.items())==0 and sum(a*a*b for a,b in k.items())==0
    s=shift(k,{0:Fr(1),1:Fr(1,2),-1:Fr(3,4)}); print('  l = %4d   %.6e   times l^4: %.4f   times l^5: %.4f'%(l,float(s),float(s*l**4),float(s*l**5)))
print('check: c(j,j,n) = -1/(2 (n-j)^2):',all(c(j,j,n)==Fr(-1,2*(n-j)**2) for j in range(-3,4) for n in range(5,30)), '; c(i,j,n)=0 for i,j,n different:',all(c(i,j,n)==0 for i in range(-3,4) for j in range(i+1,4) for n in range(5,30)))
print('four high letters on odd functions, k = e_(3l+5)+e_l-e_(3l+4)-e_(l+3):  l^3 * sum k_h/h^2 (tends to 6)')
for l in (10,100,1000,10000):
    s=Fr(1,(3*l+5)**2)+Fr(1,l*l)-Fr(1,(3*l+4)**2)-Fr(1,(l+3)**2); print('  l = %6d  %.4f'%(l,float(s*l**3)))
print('six high letters k = 2e_l+e_(l+3)-2e_(l+2)-e_(l-1):  l^5 * sum k_h/h^2 (tends to -48)')
for l in (10,100,1000,10000):
    s=Fr(2,l*l)+Fr(1,(l+3)**2)-Fr(2,(l+2)**2)-Fr(1,(l-1)**2); print('  l = %6d  %.4f'%(l,float(s*l**5)))
