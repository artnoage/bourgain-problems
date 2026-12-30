// Fast library of the auditor: levels in quad precision, periods in double precision.
// Same conventions as auditlib.py (X = zx = d1, Y = zy = d3, q = XY p_C, det C = 1).
#pragma once
#include <complex>
#include <vector>
#include <array>
#include <string>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
#include <quadmath.h>
typedef std::complex<double> cd;
typedef __float128 Q;
typedef __complex128 cq;
typedef std::array<std::array<cd,4>,4> M4;
static const double PI = 3.14159265358979323846;
static inline cq mk(Q a, Q b){ cq z; __real__ z = a; __imag__ z = b; return z; }
static inline cd dn(cq z){ return cd((double)__real__ z, (double)__imag__ z); }
static inline Q ab(cq z){ return cabsq(z); }
typedef std::array<std::array<cq,4>,4> M4q;

static M4 mul(const M4&A, const M4&B){ M4 C; for(int i=0;i<4;i++)for(int j=0;j<4;j++){ cd s=0; for(int k=0;k<4;k++) s+=A[i][k]*B[k][j]; C[i][j]=s;} return C; }
static M4 id4(){ M4 I; for(auto&r:I) for(auto&x:r) x=0; for(int i=0;i<4;i++) I[i][i]=1; return I; }
static M4 expiH(const M4&H, double t){           // exp(i t H), scaling and squaring
    double n=0; for(auto&r:H)for(auto&x:r) n+=std::norm(x); n=std::sqrt(n)*std::fabs(t);
    int s=0; while(n>0.25){ n/=2; s++; }
    M4 A; double f=t/std::pow(2.0,s); for(int i=0;i<4;i++)for(int j=0;j<4;j++) A[i][j]=cd(0,1)*H[i][j]*f;
    M4 R=id4(), T=id4(); for(int k=1;k<=14;k++){ T=mul(T,A); for(auto&r:T)for(auto&x:r) x/=double(k); for(int i=0;i<4;i++)for(int j=0;j<4;j++) R[i][j]+=T[i][j]; }
    for(int k=0;k<s;k++) R=mul(R,R); return R; }
template<class RNG> static M4 gue(RNG&g){ std::normal_distribution<double> N; M4 H; for(int i=0;i<4;i++){ H[i][i]=N(g); for(int j=i+1;j<4;j++){ H[i][j]=cd(N(g),N(g))/std::sqrt(2.0); H[j][i]=std::conj(H[i][j]); } }
    cd tr=0; for(int i=0;i<4;i++) tr+=H[i][i]; for(int i=0;i<4;i++) H[i][i]-=tr/4.0;
    double n=0; for(auto&r:H)for(auto&x:r) n+=std::norm(x); n=std::sqrt(n); for(auto&r:H)for(auto&x:r) x/=n; return H; }
static cd det4(const M4&C){ M4 A=C; cd d=1; for(int c=0;c<4;c++){ int p=c; for(int r=c;r<4;r++) if(std::abs(A[r][c])>std::abs(A[p][c])) p=r; if(p!=c){ std::swap(A[p],A[c]); d=-d; } d*=A[c][c]; for(int r=c+1;r<4;r++){ cd f=A[r][c]/A[c][c]; for(int k=c;k<4;k++) A[r][k]-=f*A[c][k]; } } return d; }
template<class RNG> static M4 haarU(RNG&g){ std::normal_distribution<double> N; M4 A; for(auto&r:A)for(auto&x:r) x=cd(N(g),N(g));
    // Gram-Schmidt on columns (twice)
    for(int rep=0;rep<2;rep++) for(int j=0;j<4;j++){ for(int k=0;k<j;k++){ cd s=0; for(int i=0;i<4;i++) s+=std::conj(A[i][k])*A[i][j]; for(int i=0;i<4;i++) A[i][j]-=s*A[i][k]; }
        double n=0; for(int i=0;i<4;i++) n+=std::norm(A[i][j]); n=std::sqrt(n); for(int i=0;i<4;i++) A[i][j]/=n; }
    cd f=std::exp(cd(0,-std::arg(det4(A))/4)); for(auto&r:A)for(auto&x:r) x*=f; return A; }

static bool inv4(const M4q&A0, M4q&B){ M4q A=A0; for(int i=0;i<4;i++)for(int j=0;j<4;j++) B[i][j]=mk(i==j,0);
    for(int c=0;c<4;c++){ int p=c; for(int r=c;r<4;r++) if(ab(A[r][c])>ab(A[p][c])) p=r; std::swap(A[p],A[c]); std::swap(B[p],B[c]); cq d=A[c][c]; if(ab(d)==0) return false;
        for(int k=0;k<4;k++){ A[c][k]/=d; B[c][k]/=d; } for(int r=0;r<4;r++) if(r!=c){ cq f=A[r][c]; for(int k=0;k<4;k++){ A[r][k]-=f*A[c][k]; B[r][k]-=f*B[c][k]; } } } return true; }
static M4q polar(const M4&C){ M4q M; for(int i=0;i<4;i++)for(int j=0;j<4;j++) M[i][j]=mk(C[i][j].real(),C[i][j].imag());
    for(int k=0;k<3;k++){ M4q B; inv4(M,B); M4q T; for(int i=0;i<4;i++)for(int j=0;j<4;j++) T[i][j]=(M[i][j]+conjq(B[j][i]))/2; M=T; } return M; }
static cq detq(const M4q&C, const int*S, int n){ cq A[4][4]; for(int i=0;i<n;i++)for(int j=0;j<n;j++) A[i][j]=C[S[i]][S[j]]; cq d=mk(1,0);
    for(int c=0;c<n;c++){ int p=c; for(int r=c;r<n;r++) if(ab(A[r][c])>ab(A[p][c])) p=r; if(ab(A[p][c])==0) return mk(0,0); if(p!=c){ for(int k=0;k<n;k++) std::swap(A[p][k],A[c][k]); d=-d; } d*=A[c][c];
        for(int r=c+1;r<n;r++){ cq f=A[r][c]/A[c][c]; for(int k=c;k<n;k++) A[r][k]-=f*A[c][k]; } } return d; }

typedef std::vector<cq> Pol;
static Pol pm(const Pol&a,const Pol&b){ Pol r(a.size()+b.size()-1, mk(0,0)); for(size_t i=0;i<a.size();i++)for(size_t j=0;j<b.size();j++) r[i+j]+=a[i]*b[j]; return r; }
static Pol pa(const Pol&a,const Pol&b){ Pol r(std::max(a.size(),b.size()),mk(0,0)); for(size_t i=0;i<a.size();i++) r[i]+=a[i]; for(size_t i=0;i<b.size();i++) r[i]+=b[i]; return r; }
static Pol ps(Q c,Pol a){ for(auto&x:a) x*=c; return a; }

struct Data {                       // polynomials of a coin
    cq q[3][3][3]; Pol g2,g3,D; std::vector<cd> g2d,g3d; bool ok;
};
static Data mkdata(const M4&C){ Data d; M4q M=polar(C); int all[4]={0,1,2,3}; cq de=detq(M,all,4); Q a=atan2q(__imag__ de,__real__ de)/4; cq f=mk(cosq(a),-sinq(a)); for(auto&r:M)for(auto&x:r) x*=f;
    for(auto&x:d.q)for(auto&y:x)for(auto&z:y) z=mk(0,0);
    for(int m=0;m<16;m++){ int S[4],n=0; for(int i=0;i<4;i++) if(m>>i&1) S[n++]=i; cq v=n?detq(M,S,n):mk(1,0); int A=1+(m&1)-((m>>1)&1), B=1+((m>>2)&1)-((m>>3)&1), k=((m>>1)&1)+((m>>3)&1); d.q[A][B][k]+=(n%2?-v:v); }
    std::vector<Pol> F(5,Pol(1,mk(0,0)));
    auto row=[&](int i,int j){ Pol p(3); for(int k=0;k<3;k++) p[k]=d.q[i][j][k]; return p; };
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){ F[i+j]=pa(F[i+j],pa(pm(row(i,1),row(j,1)),ps(-4,pm(row(i,2),row(j,0))))); }
    Pol e=F[0],dd=ps(Q(1)/4,F[1]),c=ps(Q(1)/6,F[2]),b=ps(Q(1)/4,F[3]),aa=F[4];
    d.g2=pa(pa(pm(aa,e),ps(-4,pm(b,dd))),ps(3,pm(c,c)));
    d.g3=pa(pa(pa(pm(pm(aa,c),e),ps(2,pm(pm(b,c),dd))),pa(ps(-1,pm(aa,pm(dd,dd))),ps(-1,pm(pm(b,b),e)))),ps(-1,pm(pm(c,c),c)));
    d.D=pa(pm(pm(d.g2,d.g2),d.g2),ps(-27,pm(d.g3,d.g3)));
    for(auto x:d.g2) d.g2d.push_back(dn(x)); for(auto x:d.g3) d.g3d.push_back(dn(x)); d.ok=true; return d; }

// 16 roots of Disc/w^4 by Aberth iteration in quad precision; start = previous roots or empty
static bool roots16(const Data&d, std::vector<cq>&z, int maxit=400){ int n=16; const cq*c=&d.D[4];
    if((int)z.size()!=n){ z.resize(n); for(int i=0;i<n;i++){ double t=2*PI*(i+0.31)/n, r=(i%2?0.8:1.2); z[i]=mk(r*cos(t),r*sin(t)); } }
    Q last=1; for(int it=0;it<maxit;it++){ Q mx=0; for(int i=0;i<n;i++){ cq p=c[n],dp=mk(0,0); for(int k=n-1;k>=0;k--){ dp=dp*z[i]+p; p=p*z[i]+c[k]; } cq w=(ab(dp)==0)?mk(1e-3Q,1e-3Q):p/dp; cq s=mk(0,0); bool cl=false; for(int j=0;j<n;j++) if(j!=i){ cq u=z[i]-z[j]; if(ab(u)<1e-30Q){ cl=true; continue; } s+=mk(1,0)/u; }
            (void)cl; cq st=w/(mk(1,0)-w*s); if(ab(st)>0.5Q) st*=0.5Q/ab(st); z[i]-=st; Q a=ab(st)/(ab(z[i])+1e-30Q); if(a>mx) mx=a; }
        if(mx<1e-26Q) return true; if(mx<1e-17Q&&it>2&&mx>=0.3Q*last) return true; last=mx; }
    return last<1e-17Q; }

static inline cd ev(const std::vector<cd>&p, cd w){ cd s=0; for(int k=(int)p.size()-1;k>=0;k--) s=s*w+p[k]; return s; }

struct Lev { std::vector<double> th; std::vector<char> let; std::vector<cd> in; bool ok; };   // real letters sorted by angle, inner levels
static Lev classify(const Data&d, const std::vector<cq>&z, double tol=1e-13){ Lev L; L.ok=true; for(auto x:z){ double m=(double)(ab(x)-1); if(std::fabs(m)<tol) L.th.push_back(std::fmod((double)atan2q(__imag__ x,__real__ x)+2*PI,2*PI)); else if(m<0) L.in.push_back(dn(x)); }
    std::sort(L.th.begin(),L.th.end()); if(L.th.size()+2*L.in.size()!=16) L.ok=false;
    for(double t:L.th){ cd w=std::polar(1.0,t); double G3=(ev(d.g3d,w)*std::polar(1.0,-6*t)).real(); L.let.push_back(G3<0?'s':'e'); } return L; }

// ---------- lattices
static cd agm(cd a, cd b){ if(std::abs(a-b)>std::abs(a+b)) b=-b; for(int k=0;k<60;k++){ cd a1=(a+b)*0.5,b1=std::sqrt(a*b); if(std::abs(a1-b1)>std::abs(a1+b1)) b1=-b1; a=a1;b=b1; if(std::abs(a-b)<=1e-16*std::abs(a)) break; } return a; }
static double agmr(double a,double b){ for(int k=0;k<60;k++){ double a1=(a+b)/2,b1=std::sqrt(a*b); a=a1;b=b1; if(std::fabs(a-b)<=1e-16*a) break; } return a; }
static void cubic(cd g2, cd g3, cd e[3]){          // roots of 4x^3-g2 x-g3
    cd p=-g2/4.0,q=-g3/4.0; cd D=std::sqrt(q*q/4.0+p*p*p/27.0); cd u3=-q/2.0+D; if(std::abs(-q/2.0-D)>std::abs(u3)) u3=-q/2.0-D; cd u=std::pow(u3,1.0/3.0); cd om(-0.5,std::sqrt(3.0)/2);
    for(int k=0;k<3;k++){ cd uu=u*(k==0?cd(1):k==1?om:om*om); e[k]=uu-(std::abs(uu)>0?p/(3.0*uu):cd(0)); }
    for(int it=0;it<3;it++) for(int k=0;k<3;k++){ cd f=((4.0*e[k])*e[k]-g2)*e[k]-g3, h=4.0*(e[k]-e[(k+1)%3])*(e[k]-e[(k+2)%3]); if(std::abs(h)>1e-12*(std::norm(e[k])+std::abs(g2))) e[k]-=f/h; } }
struct Lat { cd a,b; };
static Lat lattice(cd g2, cd g3){ cd e[3]; cubic(g2,g3,e); cd A=std::sqrt(e[0]-e[2]),B=std::sqrt(e[0]-e[1]),C=std::sqrt(e[1]-e[2]); cd w1=PI/agm(A,B), w2=cd(0,PI)/agm(A,C); if((std::conj(w1)*w2).imag()<0) w2=-w2;
    for(int k=0;k<60;k++){ double n=std::round((w2/w1).real()); w2-=n*w1; if(std::abs(w2)<std::abs(w1)*(1-1e-14)){ cd t=w1; w1=w2; w2=-t; } else break; } return {w1,w2}; }
static cd nearest(const Lat&L, cd t){ double A=(std::conj(L.a)*L.b).imag(); double m=(std::conj(t)*L.b).imag()/A, n=(std::conj(L.a)*t).imag()/A; cd best=0; double bd=1e300; for(int i=0;i<2;i++)for(int j=0;j<2;j++){ cd v=(std::floor(m)+i)*L.a+(std::floor(n)+j)*L.b; double x=std::abs(v-t); if(x<bd){bd=x;best=v;} } return best; }
static void realper(double G2,double G3,double&R,double&V,int&g){ double D=G2*G2*G2-27*G3*G3; if(D>0){ double m=2*std::sqrt(G2/12), c=G3/std::sqrt(G2*G2*G2/27); if(c>1)c=1; if(c<-1)c=-1; double t=std::acos(c)/3; double e0=m*std::cos(t), e1=m*std::cos(t-2*PI/3), e2=m*std::cos(t+2*PI/3);
        // differences by the product formula, stable at double roots
        double d01=2*m*std::sin(PI/3)*std::sin(PI/3-t), d12=2*m*std::sin(PI/3)*std::sin(t), d02=2*m*std::sin(PI/3)*std::sin(t+PI/3); (void)e0;(void)e1;(void)e2; double sD=std::sqrt(D)/4; if(d01<1e-3*m) d01=sD/(d12*d02); if(d12<1e-3*m) d12=sD/(d01*d02);
        g=1; R=PI/agmr(std::sqrt(d02),std::sqrt(d01)); V=PI/agmr(std::sqrt(d02),std::sqrt(d12)); }
    else { double q=-G3/4,p=-G2/4; double s=std::sqrt(q*q/4+p*p*p/27); double u=std::cbrt(-q/2+(q<=0?s:-s)); double x=u-(u!=0?p/(3*u):0); for(int k=0;k<3;k++){ double f=4*x*x*x-G2*x-G3,h=12*x*x-G2; if(std::fabs(h)>1e-12) x-=f/h; }
        double h=std::sqrt(std::fabs(3*x*x-G2/4)); g=2; double a1=2*h+3*x,a2=2*h-3*x; double pr=4*h*h-9*x*x; /* = -disc-type quantity */ double im2=(3*x*x-G2)/4*1.0; (void)pr; im2=(3*x*x-G2)/4; /* imaginary part^2 of the complex pair */ if(a1<1e-3*h) a1=4*im2/a2; if(a2<1e-3*h) a2=4*im2/a1; R=2*PI/agmr(2*std::sqrt(h),std::sqrt(a1)); V=2*PI/agmr(2*std::sqrt(h),std::sqrt(a2)); } }

// Gauss-Legendre
struct GL { std::vector<double> x,w; GL(int n){ x.resize(n);w.resize(n); for(int i=0;i<n;i++){ double z=std::cos(PI*(i+0.75)/(n+0.5)),pp=1; for(int it=0;it<100;it++){ double p1=1,p2=0; for(int j=0;j<n;j++){ double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);} pp=n*(z*p1-p2)/(z*z-1); double z1=z; z=z1-p1/pp; if(std::fabs(z-z1)<1e-15) break; } x[i]=-z; w[i]=2/((1-z*z)*pp*pp); } } };
static const GL G16(16), G12(12);
static const cd KAPPA0(0,2*PI);

// J(w1) = int_0^{w1} f dw/w along the straight ray; sing = real letters (points of the circle)
static thread_local std::vector<cd> OUTER;   // mirror levels 1/conj(p_i): f has logarithmic singularities there when the pair is near an O- or D-phase
static cd Jval(const Data&d, cd w1, const std::vector<double>&th, double*maxerr=nullptr, cd*fend=nullptr){
    std::vector<double> br; br.push_back(0); double t=0; while(t<1-1e-14){ cd w=t*w1; double ds=1e9; for(double a:th) ds=std::min(ds,std::abs(w-std::polar(1.0,a))); for(cd o:OUTER) ds=std::min(ds,std::abs(w-o)); double h=std::min(0.12,0.35*ds)/std::abs(w1); h=std::max(h,1e-7); if(t+h>1-1e-14||1-t-h<0.3*h) h=1-t; t+=h; br.push_back(t); }
    std::vector<double> xs; std::vector<cd> ys; cd J=0; const GL&G=G16;
    for(size_t p=0;p+1<br.size();p++){ double a=br[p],b=br[p+1]; for(size_t i=0;i<G.x.size();i++){ double s=(a+b)/2+(b-a)/2*G.x[i]; cd w=s*w1; Lat L=lattice(ev(d.g2d,w),ev(d.g3d,w)); cd gs; int n=xs.size(); if(n==0) gs=KAPPA0; else { int m=std::min(n,4); gs=0; for(int u=0;u<m;u++){ double l=1; for(int v=0;v<m;v++) if(v!=u) l*=(s-xs[n-m+v])/(xs[n-m+u]-xs[n-m+v]); gs+=l*ys[n-m+u]; } }
            cd f=nearest(L,gs); double er=std::abs(f-gs)/std::abs(L.a); if(maxerr) *maxerr=std::max(*maxerr,er); xs.push_back(s); ys.push_back(f); J+=G.w[i]*(b-a)/2*f*w1; } }
    if(fend) *fend=ys.back()*w1; return J; }

static double arcint(const Data&d,double a,double b,bool useV,const std::vector<cd>&sing){ double out=0; std::vector<std::pair<double,double>> st{{a,b}}; const GL&G=G16; while(!st.empty()){ auto [x,y]=st.back(); st.pop_back(); double L=y-x; bool need=L>0.5; if(!need&&L>1e-7) for(auto s:sing){ double dx=std::max({x-s.real(),0.0,s.real()-y}); if(std::hypot(dx,s.imag())<0.7*L){need=true;break;} }
        if(need){ double m=(x+y)/2; st.push_back({x,m}); st.push_back({m,y}); continue; }
        for(size_t i=0;i<G.x.size();i++){ double t=(x+y)/2+L/2*G.x[i]; cd w=std::polar(1.0,t); double G2=(ev(d.g2d,w)*std::polar(1.0,-4*t)).real(),G3=(ev(d.g3d,w)*std::polar(1.0,-6*t)).real(); double R,V;int g; realper(G2,G3,R,V,g); out+=L/2*G.w[i]*(useV?V:R); } } return out; }

struct Per { bool ok=false; int r=0,P=0; std::string word; int iN[3],iG[3]; double hN[3],hG[3],bN[3],bG[3]; bool aN[3],cN[3],aG[3],cG[3]; double aNv[3],cNv[3],aGv[3],cGv[3]; std::vector<double> RN[3],RG[3]; double maxerr=0; std::vector<double> th; std::vector<char> let; std::vector<cd> in; int empty=0; int quad[4];
    // coordinates (t0,t1..t4,b2) of X = x/(x,n) on both sides
    std::array<double,6> pm, pp; double nm,np; std::vector<std::string> lab_m,lab_p; };

static Per periods(const Data&d, const Lev&L, bool full=true){ Per P; int n=L.th.size(); P.r=n; P.P=L.in.size(); P.th=L.th; P.let=L.let; P.in=L.in; if(!L.ok||n<8) return P; OUTER.clear(); for(cd p:L.in) OUTER.push_back(1.0/std::conj(p));
    auto arcb=[&](int i){ i=(i%n+n)%n; double a=L.th[i],b=(i==n-1)?L.th[0]+2*PI:L.th[i+1]; return std::pair<double,double>(a,b); };
    std::vector<char> ty(n); std::vector<cd> sing; for(double t:L.th) for(int k=-1;k<3;k++) sing.push_back(cd(t+2*PI*k,0)); for(auto p:L.in){ cd s=cd(0,-1)*std::log(p); for(int k=-1;k<3;k++){ sing.push_back(s+2*PI*k); sing.push_back(std::conj(s)+2*PI*k); } }
    int nN=0,nG=0; std::vector<int> Ns,Gs; for(int i=0;i<n;i++){ auto [a,b]=arcb(i); double t=(a+b)/2; cd w=std::polar(1.0,t); double G2=(ev(d.g2d,w)*std::polar(1.0,-4*t)).real(),G3=(ev(d.g3d,w)*std::polar(1.0,-6*t)).real(); double R,V;int g; realper(G2,G3,R,V,g); char l0=L.let[i],l1=L.let[(i+1)%n]; if(g==2) ty[i]='O'; else if(l0=='s'&&l1=='s'){ty[i]='N';nN++;Ns.push_back(i);} else if(l0=='e'&&l1=='e'){ty[i]='G';nG++;Gs.push_back(i);} else ty[i]='D'; P.word+=l0; P.word+=ty[i]; }
    if(nN!=2||nG!=2) return P;
    cd JN[3],JG[3]; cd tmp[2]; for(int k=0;k<2;k++){ auto [a,b]=arcb(Ns[k]); tmp[k]=Jval(d,std::polar(1.0,(a+b)/2),L.th,&P.maxerr); } int o=tmp[0].real()>tmp[1].real()?0:1; P.iN[1]=Ns[o];P.iN[2]=Ns[1-o];JN[1]=tmp[o];JN[2]=tmp[1-o];
    for(int k=0;k<2;k++){ auto [a,b]=arcb(Gs[k]); tmp[k]=Jval(d,std::polar(1.0,(a+b)/2),L.th,&P.maxerr); } o=tmp[0].imag()>tmp[1].imag()?0:1; P.iG[1]=Gs[o];P.iG[2]=Gs[1-o];JG[1]=tmp[o];JG[2]=tmp[1-o];
    if(!(JN[1].real()>0&&JN[2].real()<0&&JG[1].imag()>0&&JG[2].imag()<0)) return P;
    std::vector<cd> Jp; for(auto p:L.in) Jp.push_back(Jval(d,p,L.th,&P.maxerr));
    auto arc=[&](int i,bool v){ auto [a,b]=arcb(i); std::vector<cd> s; for(auto x:sing) if(std::abs(x-a)>1e-9&&std::abs(x-b)>1e-9) s.push_back(x); return arcint(d,a,b,v,s); };
    for(int k=1;k<=2;k++){ int i=P.iN[k]; P.hN[k]=2*std::fabs(JN[k].real()); P.bN[k]=arc(i,true); P.aN[k]=L.let[(i-1+n)%n]=='s'; P.cN[k]=L.let[(i+2)%n]=='s'; P.aNv[k]=P.aN[k]?arc(i-1,true):0; P.cNv[k]=P.cN[k]?arc(i+1,true):0; for(auto j:Jp) P.RN[k].push_back(2*std::fabs(JN[k].real()-j.real()));
        i=P.iG[k]; P.hG[k]=2*std::fabs(JG[k].imag()); P.bG[k]=arc(i,false); P.aG[k]=L.let[(i-1+n)%n]=='e'; P.cG[k]=L.let[(i+2)%n]=='e'; P.aGv[k]=P.aG[k]?arc(i-1,false):0; P.cGv[k]=P.cG[k]?arc(i+1,false):0; for(auto j:Jp) P.RG[k].push_back(2*std::fabs(JG[k].imag()-j.imag())); }
    auto coord=[&](double*h,double*b,bool*A,double*Av,bool*C,double*Cv,std::vector<double>*R,std::array<double,6>&p,double&nn,std::vector<std::string>&lab){ nn=h[1]+h[2]; p[0]=h[1]/nn; int m=1; lab.clear(); for(size_t i=0;i<R[1].size()&&m<5;i++){ p[m++]=R[1][i]/nn; lab.push_back("R"+std::to_string(i+1)); } if(A[1]&&m<5){p[m++]=Av[1]/nn;lab.push_back("a1");} if(C[1]&&m<5){p[m++]=Cv[1]/nn;lab.push_back("c1");} if(A[2]&&m<5){p[m++]=1-Av[2]/nn;lab.push_back("a2");} if(C[2]&&m<5){p[m++]=1-Cv[2]/nn;lab.push_back("c2");} P.empty=5-m; while(m<5) p[m++]=NAN; p[5]=b[2]/nn; };
    coord(P.hN,P.bN,P.aN,P.aNv,P.cN,P.cNv,P.RN,P.pm,P.nm,P.lab_m); coord(P.hG,P.bG,P.aG,P.aGv,P.cG,P.cGv,P.RG,P.pp,P.np,P.lab_p); P.ok=true; return P; }
