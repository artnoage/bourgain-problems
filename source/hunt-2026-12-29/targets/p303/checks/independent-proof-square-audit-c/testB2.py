from model4 import *
def rel(a,b): return norm(a-b)/max(norm(b),1e-300)
def bl(D): return D[:2,:2],D[:2,2:],D[2:,:2],D[2:,2:]
gl_x,gl_w=np.polynomial.legendre.leggauss(40); gl_x=(gl_x+1)/2; gl_w=gl_w/2
def polymulmat(P,Q,K):
    return [sum((P[i]@Q[k-i] for i in range(k+1) if i<len(P) and k-i<len(Q)),np.zeros((P[0].shape[0],Q[0].shape[1]),complex)) for k in range(K+1)]
# ---------- Case I: full K'(lambda), coefficients
print('--- Case I, (6.16): Taylor coefficients of K prime')
for seed,kind in [(1,'saddle'),(2,'ext')]:
    m=Model4(seed,1,kind,deg=6)
    a1,a2=m.al; D0=m.D0; D0i=inv(D0)
    # K'(lam)= (1/i) int xi(1-xi) [X1^# X2 - X2^# X1],   X_j = Dc a_j Dc D0,  series in lam
    Kp=4
    ser=[np.zeros((2,2),complex) for _ in range(Kp+1)]
    for xi,w in zip(gl_x,gl_w):
        B=xi*a1-(1-xi)*a2
        Dc=[D0i]
        for k in range(Kp): Dc.append(-D0i@B@Dc[-1])
        X1=polymulmat(polymulmat(Dc,[a1],Kp),polymulmat(Dc,[D0],Kp),Kp); X2=polymulmat(polymulmat(Dc,[a2],Kp),polymulmat(Dc,[D0],Kp),Kp)
        X1s=[H(x) for x in X1]; X2s=[H(x) for x in X2]
        A=polymulmat(X1s,X2,Kp); B2=polymulmat(X2s,X1,Kp)
        for k in range(Kp+1): ser[k]+=w*xi*(1-xi)*(A[k]-B2[k])/1j
    for L in [-1e3*(1+0.3j),-1e4*(1+0.7j),-1e5*(1-2j)]:
        dl=m.delta(L,Kp+2)
        print('  ',kind,'L=',L,' rel.err of delta_{3+k}^ff/(2 pi i L^k) vs coefficient k of K prime:',['%.1e'%rel(bl(dl[3+k])[3]/(2j*np.pi*L**k),ser[k]) for k in range(Kp+1)])
# ---------- Case II
print('--- Case II')
for seed,kind in [(11,'saddle'),(12,'saddle')]:
    m=Model4(seed,2,kind,deg=7)
    d1,d2=m.d; D0=m.D0; D0i=inv(D0)
    Vd=m.Vd; cc=[H(Vd)@m.c[0],H(Vd)@m.c[1]]      # c_j = V [c_j^(1);c_j^(2)] : coefficients in the basis V
    assert norm(m.V0@cc[0]-m.c[0])<1e-12 and norm(m.al[0])<1e-12 and norm(m.al[1])<1e-12
    BB=np.vstack([cc[1][0],cc[0][1]])
    b2=0.25j*np.diag(1/np.conj(m.d))@m.GW@np.diag(1/m.d)@BB
    # alpha_j^(2)(xi): t^2 coefficient of F^#(t) a_j(t xi,t) F(t)
    def al2(j,xi):
        S=np.zeros((2,2),complex)
        for i in range(3):
            for k in range(3-i):
                l=2-i-k
                for p in range(k+1):
                    q=k-p
                    if (p,q) in m.a[j]: S+=xi**p*H(m.Ft[i])@m.a[j][(p,q)]@m.Ft[l]
        return S
    # ctilde: F^# a_1 = s ct_1 ; columns ct^(i) = ct Vd e_i
    ct=[H(m.F0)@m.X1[(0,0)]@Vd, H(m.F0)@m.X2[(0,0)]@Vd]
    print('  ctilde = c^*  :',norm(ct[0]-H(cc[0])),norm(ct[1]-H(cc[1])))
    def Gam(l,xi):
        l1,l2=l; S=l1*al2(0,xi)+l2*al2(1,xi)
        for i in range(2):
            S=S-np.outer(l1*xi*ct[0][:,i]+l2*(xi-1)*ct[1][:,i], l1*xi*cc[0][i]+l2*(xi-1)*cc[1][i])/(m.d[i]*[l1,l2][i])
        return S
    def beta(xi):   # exact derivative of Gamma at l=(1,1)
        b1=al2(0,xi); b2_=al2(1,xi)
        for i in range(2):
            col=xi*ct[0][:,i]+(xi-1)*ct[1][:,i]; row=xi*cc[0][i]+(xi-1)*cc[1][i]
            b1=b1-(np.outer(xi*ct[0][:,i],row)+np.outer(col,xi*cc[0][i]))/m.d[i]+(np.outer(col,row)/m.d[i] if i==0 else 0)
            b2_=b2_-(np.outer((xi-1)*ct[1][:,i],row)+np.outer(col,(xi-1)*cc[1][i]))/m.d[i]+(np.outer(col,row)/m.d[i] if i==1 else 0)
        return b1,b2_
    # numerical check of beta by central differences, and Euler
    h=1e-5; x0=0.37; bb=beta(x0)
    print('  beta check: %.1e %.1e  Euler %.1e  Hermitian %.1e'%(norm((Gam((1+h,1),x0)-Gam((1-h,1),x0))/(2*h)-bb[0]),norm((Gam((1,1+h),x0)-Gam((1,1-h),x0))/(2*h)-bb[1]),norm(bb[0]+bb[1]-Gam((1,1),x0)),norm(bb[0]-H(bb[0]))+norm(bb[1]-H(bb[1]))))
    Kp=2; ser=[np.zeros((2,2),complex) for _ in range(Kp+1)]
    for xi,w in zip(gl_x,gl_w):
        b1,b2_=beta(xi); B=b1+b2_
        Dc=[D0i]
        for k in range(Kp): Dc.append(-D0i@B@Dc[-1])
        X1=polymulmat(polymulmat(Dc,[b1],Kp),polymulmat(Dc,[D0],Kp),Kp); X2=polymulmat(polymulmat(Dc,[b2_],Kp),polymulmat(Dc,[D0],Kp),Kp)
        A=polymulmat([H(x) for x in X1],X2,Kp); B2=polymulmat([H(x) for x in X2],X1,Kp)
        for k in range(Kp+1): ser[k]+=-w*(A[k]-B2[k])/1j
    Hh=inv(D0@H(D0)); K1=ser[0]
    print('  trace(H K1)=%.1e'%abs(np.trace(Hh@K1)),' eig(K1)',np.linalg.eigvalsh(K1),' herm %.1e'%norm(K1-H(K1)))
    gam=m.GW[0,1]/(3j*np.conj(d1)*d2); Phi3=np.array([[0,gam],[np.conj(gam),0]])
    for L in [-1e2*(1+0.2j),-1e3*(1+0.3j),-1e4*(1+0.7j)]:
        dl=m.delta(L,8)
        B=[bl(x) for x in dl]
        print('  L=',L,' Phi3 %.1e'%rel(B[1][0]*L**4/(-6j*np.pi),Phi3),' b2 %.1e'%rel(B[2][1]*L**3/(-4j*np.pi),b2),' |d2xx L^3| %.2e'%norm(B[2][0]*L**3),
          ' |d3xx L^2| %.2e |d3xf L^2| %.2e'%(norm(B[3][0]*L**2),norm(B[3][1]*L**2)),' |d3ff L^3| %.2e'%norm(B[3][3]*L**3),' |d4ff L| %.2e'%norm(B[4][3]*L),
          ' K: ',['%.1e'%rel(B[5+2*k][3]/(2j*np.pi*L**k),ser[k]) for k in range(Kp)])
        print('       |d1xf| %.1e |d1ff| %.1e |d2ff| %.1e'%(norm(B[1][1]),norm(B[1][3]),norm(B[2][3])))
