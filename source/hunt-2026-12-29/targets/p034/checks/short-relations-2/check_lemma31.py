"""Lemma 3.1 on explicit sets without balanced relations of length <= 2l: the identity for the blocks, the measure of the level sets, F_A."""
import numpy as np, math, itertools, random
rng=np.random.default_rng(3); random.seed(3)
def wht(v):
    v=v.astype(np.float64).copy(); n=v.size; h=1
    while h<n:
        v=v.reshape(-1,2*h); a=v[:,:h].copy(); b=v[:,h:].copy(); v[:,:h]=a+b; v[:,h:]=a-b; v=v.reshape(-1); h*=2
    return v
def gfmul(a,b,s,poly):
    r=0
    while b:
        if b&1: r^=a
        a<<=1
        if a>>s: a^=poly
        b>>=1
    return r
POLY={5:0b100101,6:0b1000011,7:0b10000011,8:0b100011101,9:0b1000010001,10:0b10000001001}
def bch(s,t):
    p=POLY[s]; out=[]
    for x in range(1,2**s):
        x2=gfmul(x,x,s,p); y=x; v=x
        for i in range(1,t): y=gfmul(y,x2,s,p); v|=y<<(s*i)
        out.append(v)
    return out
def blocks(A,l):
    A=list(A); random.shuffle(A); return [A[i::l] for i in range(l)]
def test(name,A,l,transform,size):
    N=len(A); B=blocks(A,l); assert all(N/(2*l)<=len(b)<=2*N/l for b in B)
    q=[transform(b)/len(b) for b in B]; S=sum(len(b)*x.real for b,x in zip(B,q))
    # identity: integral of prod |q_j|^2 = prod 1/|A_j|
    err=0
    for r in range(1,l+1):
        for J in itertools.combinations(range(l),r):
            v=np.mean(np.prod([np.abs(q[j])**2 for j in J],axis=0)); w=np.prod([1/len(B[j]) for j in J]); err=max(err,abs(v/w-1))
    viol=0; tight=0
    for s in np.linspace(0.05,1,60):
        m=math.ceil(s*l/4); meas=np.mean(S>=s*N-1e-9); bound=math.comb(l,m)*(2/s)**(2*m)*(2*l/N)**m
        if meas>bound*(1+1e-12): viol+=1
        if bound<1: tight=max(tight,meas/bound)
        # number of indices with |q_j|>=s/2 on the level set
        idx=S>=s*N-1e-9
        if idx.any():
            c=np.sum([np.abs(x[idx])>=s/2-1e-12 for x in q],axis=0).min()
            if c<s*l/4-1e-9: viol+=1
    lam=math.log(N/(32*math.e*l)); f=''
    if lam>0:
        tN=l*lam/16; tau=tN/N; F=math.log(np.mean(np.exp(tau*S))); b=math.log(2)+tN*math.exp(-lam/6); viol+=F>b
        for s in np.linspace(math.exp(-lam/6),1,30):
            viol+= np.mean(S>=s*N-1e-9)>math.exp(-s*l*lam/8)
        f=f'lambda={lam:.2f} F_A={F:.4f}<= {b:.4f}'
    print(f'{name}: N={N} l={l} identity rel.err {err:.1e}, violations {viol}, largest measure/bound {tight:.3f} {f}')
def F2(n):
    def tr(b):
        v=np.zeros(2**n); v[list(b)]=1; return wht(v)
    return tr
for s in (6,7,8,9): test(f'BCH t=2 F_2^{2*s}',bch(s,2),2,F2(2*s),2**(2*s))
for s in (5,6,7): test(f'BCH t=3 F_2^{3*s}',bch(s,3),3,F2(3*s),2**(3*s))
test('BCH t=4 F_2^20',bch(5,4),4,F2(20),2**20)
def ZM(M):
    def tr(b):
        v=np.zeros(M); v[np.array(b)%M]=1; return np.conj(np.fft.fft(v))
    return tr
for p in (101,251,499):
    A=[2*p*x+(x*x)%p for x in range(1,p)]; M=8*p*p+1          # Sidon set (Erdos-Turan); no wrap-around for sums of two elements
    test(f'Erdos-Turan p={p} in Z_{M}',A,2,ZM(M),M)
# control: an interval has balanced relations of length 4, the identity must fail
A=list(range(1,200)); B=blocks(A,2); M=2001; q=[ZM(M)(b)/len(b) for b in B]; print('control, interval: integral/product =',round(float(np.mean(np.abs(q[0]*q[1])**2)*len(B[0])*len(B[1])),2),'(must be >1)')
