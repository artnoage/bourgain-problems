# (N3) for all j <= 30000 (floating point, margin printed)
from math import log2
be=[];s=[0]
for j in range(30002):
    e=0
    while 4**(e+1)<=j+1: e+=1
    b=2**(max(5,e)+1); be.append(b); s.append(s[-1]+2*b+1)
w=0; jp=0
for j in range(1,30001):
    th=1/(4*log2(j+1)); cut=(1-th)*s[j]
    while s[jp+1]<=cut: jp+=1      # smallest j' with s_{j'+1} > cut
    q=(log2(j+1)**2-log2(jp+1)**2)/8 if jp<j else 0
    w=max(w,q)
print("max log2(rho_j'/rho_j) =",w,"(must be <= 1; proof gives 5/8)")
