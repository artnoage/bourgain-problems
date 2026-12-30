# Remark 3 after Prop KZ, exact arithmetic in Z[sqrt2]: elements a+b*sqrt2 as (a,b)
from math import isqrt
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def floor_sqrt2_mult(b):  # floor(b*sqrt2) for b>=0
    return isqrt(2*b*b)
def sign_val(x):  # sign of a+b*sqrt2
    a,b=x
    if a>=0 and b>=0: return 1 if (a or b) else 0
    if a<=0 and b<=0: return -1
    # opposite signs
    if a>0: # b<0
        return 1 if a*a>2*b*b else -1
    return 1 if 2*b*b>a*a else -1
for k in range(2,7):
    for N in (10**4,10**6):
        visits=0; jmax=0; bad=0
        j2=1
        while True:
            # s = j2*(sqrt2-1) - l in [0,1): l = floor(j2*sqrt2) - j2
            l=floor_sqrt2_mult(j2)-j2
            s=(-j2-l, j2)
            # check 0<=s<1
            assert sign_val(s)>=0 and sign_val((s[0]-1,s[1]))<0
            pw=(1,0)
            for _ in range(k): pw=mul(pw,s)
            p,q=pw
            j1=abs(q)
            if j1>N or j2>N: 
                if j2>N: break
                if j1>N and j2>10*int(N**(1.0/k))+10: break
            else:
                visits+=1; jmax=j2
                # (-1)^{k+1} s^k = (p+q) + q*omega, omega=sqrt2-1 -> == |q| omega mod 1 (sign)
                sg=(-1)**(k+1)
                # sg*s^k - |q|*(sqrt2-1) must be an integer
                a=sg*p + abs(q); b=sg*q-abs(q)
                if b!=0: bad+=1
            j2+=1
        print("k=%d N=%d: visits (j1<=N) = %d, largest j2=%d, N^(1/k)=%.1f, non-integer defects=%d"%(k,N,visits,jmax,N**(1.0/k),bad))
