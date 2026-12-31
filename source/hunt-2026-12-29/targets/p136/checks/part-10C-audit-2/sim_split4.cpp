// Own simulation of (59.7), i u_t = -u_xx + 2|u|^2 u + eps g(x,|u|^2) u, period 1. A test, not a proof.
// Time: fourth order symmetric composition (Suzuki, five Strang steps); the nonlinear step is exact because |u(x)| is constant in it.
// Actions: I_n = (2/pi) int_{G_n} arccosh(|Delta|/2) dlambda. Delta from a fourth order Magnus method with Simpson nodes;
// the gaps are numbered by counting the zeros of Delta from lambda = +LAM downwards (w = pi (n + 1/2) there).
// usage: sim_split4 test NX dt T0 eps
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
#include <string>
using namespace std; typedef complex<double> cd; const double PI = acos(-1.0);
const int B = 32;
int NX; vector<vector<double>> Re, Im; // [x][b]
vector<int> rev; vector<double> cw, sw;
void initfft(){ rev.assign(NX,0); int L=__builtin_ctz(NX); for(int i=0;i<NX;i++){int r=0; for(int j=0;j<L;j++) if(i>>j&1) r|=1<<(L-1-j); rev[i]=r;}
  cw.resize(NX/2); sw.resize(NX/2); for(int i=0;i<NX/2;i++){cw[i]=cos(2*PI*i/NX); sw[i]=sin(2*PI*i/NX);} }
void fft(int sgn){ for(int i=0;i<NX;i++) if(i<rev[i]){ swap(Re[i],Re[rev[i]]); swap(Im[i],Im[rev[i]]); }
  for(int len=2;len<=NX;len<<=1){ int st=NX/len; for(int i=0;i<NX;i+=len) for(int j=0;j<len/2;j++){ double c=cw[j*st], s=sgn*sw[j*st];
    double *a=Re[i+j].data(),*b=Im[i+j].data(),*p=Re[i+j+len/2].data(),*q=Im[i+j+len/2].data();
    #pragma GCC ivdep
    for(int k=0;k<B;k++){ double x=p[k]*c-q[k]*s, y=p[k]*s+q[k]*c; p[k]=a[k]-x; q[k]=b[k]-y; a[k]+=x; b[k]+=y; } } } }
string test; double eps;
inline double g(double x,double s){ if(test=="A") return 8*cos(2*PI*x); if(test=="B") return 4*cos(4*PI*x); return 3*cos(4*PI*x)*s+2*sin(2*PI*x)-s*s; }
void nonlin(double tau){ for(int i=0;i<NX;i++){ double x=(double)i/NX; double *a=Re[i].data(),*b=Im[i].data();
    for(int k=0;k<B;k++){ double s=a[k]*a[k]+b[k]*b[k]; double ph=-tau*(2*s+eps*g(x,s)); double c=cos(ph), d=sin(ph); double u=a[k]*c-b[k]*d; b[k]=a[k]*d+b[k]*c; a[k]=u; } } }
void lin(double tau){ fft(-1); for(int i=0;i<NX;i++){ int n=i<=NX/2?i:i-NX; double ph=-tau*(2*PI*n)*(2*PI*n); double c=cos(ph)/NX, d=sin(ph)/NX; double *a=Re[i].data(),*b=Im[i].data();
    for(int k=0;k<B;k++){ double u=a[k]*c-b[k]*d; b[k]=a[k]*d+b[k]*c; a[k]=u; } } fft(+1); }
const int M=200;
struct Pot { vector<cd> v; }; // values at j/(2M), j=0..2M
double Delta(const Pot&p,double l){ // f' = [[-i l, i u],[-i ubar, i l]] f ; su(1,1): fundamental matrix [[al, be],[conj be, conj al]]
  double h=1.0/M; cd al=1, be=0; for(int j=0;j<M;j++){ cd u0=p.v[2*j],u1=p.v[2*j+1],u2=p.v[2*j+2];
    // A = [[-i l, q],[conj q, i l]], q = i u. Simpson part, and -(h^2/12)[A0,A2]
    cd q0=cd(0,1)*u0,q1=cd(0,1)*u1,q2=cd(0,1)*u2; double a=-l*h; cd q=h/6*(q0+4.0*q1+q2);
    // [A0,A2]_{11} = q0 conj q2 - q2 conj q0 = 2 i Im(q0 conj q2);  [A0,A2]_{12} = -2 i l (q2 - q0)
    double c11=2*imag(q0*conj(q2)); cd c12=cd(0,-2*l)*(q2-q0); a-=h*h/12*c11; q-=h*h/12*c12;
    // exp [[i a, q],[conj q, -i a]]: s^2 = |q|^2 - a^2
    double s2=norm(q)-a*a, ch, sh; if(s2>1e-14){double s=sqrt(s2); ch=cosh(s); sh=sinh(s)/s;} else if(s2<-1e-14){double s=sqrt(-s2); ch=cos(s); sh=sin(s)/s;} else {ch=1;sh=1;}
    cd e=cd(ch,sh*a), f=sh*q; cd na=e*al+f*conj(be), nb=e*be+f*conj(al); al=na; be=nb; }
  return 2*real(al); }
void actions(const vector<cd>&u,vector<double>&I,int K){ // I[n+K]
  Pot p; p.v.resize(2*M+1); vector<cd> c(NX); for(int n=0;n<NX;n++){ c[n]=0; for(int i=0;i<NX;i++) c[n]+=u[i]*polar(1.0/NX,-2*PI*n*i/NX);} 
  for(int j=0;j<=2*M;j++){ cd s=0; for(int n=0;n<NX;n++){ int m=n<NX/2?n:n-NX; if(n==NX/2) continue; s+=c[n]*polar(1.0,2*PI*m*(double)j/(2*M)); } p.v[j]=s; }
  double S=0; for(int i=0;i<NX;i++) S+=norm(u[i])/NX;
  const double LAM=30, st=0.04; double l=LAM; double D=Delta(p,l); double w=l-S/(2*l); int n=(int)floor(w/PI-0.5); // zeros with index n: w = pi (n+1/2) below l
  vector<double> z(2*K+2,NAN); // z[n+K+1] = zero with w = pi(n+1/2), n = -K-1..K
  while(l>-LAM){ double l2=l-st, D2=Delta(p,l2); if(D*D2<=0){ double a=l2,b=l; double fa=D2; for(int it=0;it<45;it++){ double m=(a+b)/2,fm=Delta(p,m); if(fa*fm<=0) b=m; else {a=m;fa=fm;} } if(n<=K&&n>=-K-1) z[n+K+1]=(a+b)/2; n--; if(n<-K-1) break; } l=l2; D=D2; }
  I.assign(2*K+1,0);
  for(int m=-K;m<=K;m++){ double a=z[m+K],b=z[m+K+1]; double sg=(m%2==0)?1:-1; // maximum of sg*Delta on (a,b)
    double lo=a,hi=b; const double gr=(sqrt(5.0)-1)/2; double x1=hi-gr*(hi-lo),x2=lo+gr*(hi-lo),f1=sg*Delta(p,x1),f2=sg*Delta(p,x2);
    for(int it=0;it<38;it++){ if(f1>f2){hi=x2;x2=x1;f2=f1;x1=hi-gr*(hi-lo);f1=sg*Delta(p,x1);} else {lo=x1;x1=x2;f1=f2;x2=lo+gr*(hi-lo);f2=sg*Delta(p,x2);} }
    double mu=(lo+hi)/2; if(sg*Delta(p,mu)<=2) continue; double e0,e1; { double u=a,v=mu; for(int it=0;it<48;it++){double t=(u+v)/2; if(sg*Delta(p,t)>2) v=t; else u=t;} e0=(u+v)/2; } { double u=mu,v=b; for(int it=0;it<48;it++){double t=(u+v)/2; if(sg*Delta(p,t)>2) u=t; else v=t;} e1=(u+v)/2; }
    double c0=(e0+e1)/2,r=(e1-e0)/2,s=0; const int Q=24; // substitution lambda = c0 + r cos t, midpoint rule in t (the integrand is even, periodic and analytic)
    for(int j=0;j<Q;j++){ double t=PI*(j+0.5)/Q; double d=sg*Delta(p,c0+r*cos(t))/2; if(d>1) s+=acosh(d)*sin(t); } I[m+K]=2/PI*r*s*PI/Q; } }
int main(int c,char**v){ test=v[1]; NX=atoi(v[2]); double dt=atof(v[3]),T0=atof(v[4]); eps=atof(v[5]); double epsT=eps; if(c>6) epsT=atof(v[6]); // time T0/epsT
  initfft(); Re.assign(NX,vector<double>(B)); Im=Re; const int K=3;
  if(test=="check"){ vector<cd> u(NX),ub(NX); for(int i=0;i<NX;i++){double x=(double)i/NX; u[i]=2.0+3.0*polar(1.0,2*PI*x)+cd(0.3,0.5)*polar(1.0,-4*PI*x)+0.2*polar(1.0,6*PI*x); ub[i]=conj(u[i]);} vector<double> I,J; int L=8; actions(u,I,L); actions(ub,J,L); double s=0,S=0,d=0; for(int n=-L;n<=L;n++){s+=I[n+L]; d=max(d,fabs(I[n+L]-J[-n+L]));} for(auto z:u) S+=norm(z)/NX;
    printf("sum I_n = %.10f  int|u|^2 = %.10f   max |I_n(u)-I_{-n}(conj u)| = %.2e\n",s,S,d); for(int n=-4;n<=4;n++) printf(" I_%d=%.6f",n,I[n+L]); printf("\n"); return 0; }
  vector<double> par(B); for(int b=0;b<B;b++){ double A0,A1; int n0,n1; if(test=="A"){ double S=40; double q=33+6.0*b/(B-1); par[b]=q; A0=sqrt(S-q); A1=sqrt(q); n0=0; n1=1; } else { double S=2; double q=0.4+1.2*b/(B-1); par[b]=q; A0=sqrt(S-q); A1=sqrt(q); n0=-1; n1=1; }
    for(int i=0;i<NX;i++){ double x=(double)i/NX; cd z=A0*polar(1.0,2*PI*n0*x)+A1*polar(1.0,2*PI*n1*x+0.7); if(test=="C") z+=0.2*polar(1.0,4*PI*x)+0.3; Re[i][b]=z.real(); Im[i][b]=z.imag(); } }
  auto get=[&](int b){ vector<cd> u(NX); for(int i=0;i<NX;i++) u[i]=cd(Re[i][b],Im[i][b]); return u; };
  vector<vector<double>> I0(B); for(int b=0;b<B;b++) actions(get(b),I0[b],K); vector<double> mx(B,0),mw(B,0); double h2=0;
  // mean frequency difference of the two large modes (test A, eps = 0): slope of arg u_1 - arg u_0
  double ga=1/(4-pow(4.0,1.0/3)); double co[5]={ga,ga,1-4*ga,ga,ga}; double T=T0/epsT; long nst=(long)ceil(T/dt); dt=T/nst; int nout=60; long per=nst/nout+1; vector<double> ph0(B),phl(B),acc(B,0); double tt=0;
  auto phase=[&](int b){ cd a=0,d=0; int n0=test=="A"?0:-1; for(int i=0;i<NX;i++){ cd z(Re[i][b],Im[i][b]); a+=z*polar(1.0,-2*PI*n0*i/(double)NX); d+=z*polar(1.0,-2*PI*1*i/(double)NX);} return arg(d*conj(a)); };
  for(int b=0;b<B;b++) phl[b]=phase(b);
  for(long s=1;s<=nst;s++){ for(int q=0;q<5;q++){ double t=co[q]*dt; nonlin(t/2); lin(t); nonlin(t/2); } tt+=dt;
    if(eps==0&&s%5==0) for(int b=0;b<B;b++){ double f=phase(b); double d=remainder(f-phl[b],2*PI); acc[b]+=d; phl[b]=f; }
    if(s%per==0||s==nst){ for(int b=0;b<B;b++){ vector<double> I; auto u=get(b); actions(u,I,K); double w=0,m=0; for(int n=-K;n<=K;n++){ double d=fabs(I[n+K]-I0[b][n+K]); m=max(m,d); w+=max(1,n*n)*d; } mx[b]=max(mx[b],m); mw[b]=max(mw[b],w); double hh=0; for(int n=-NX/2+1;n<NX/2;n++){ cd z=0; for(int i=0;i<NX;i++) z+=u[i]*polar(1.0/NX,-2*PI*n*i/NX); hh+=pow(max(1,abs(n)),4.0)*norm(z);} h2=max(h2,sqrt(hh)); } } }
  int j=max_element(mx.begin(),mx.end())-mx.begin(); vector<double> so=mx; sort(so.begin(),so.end());
  printf("test %s eps %.5f T %.0f dt %.2e: max |I_n(t)-I_n(0)| %.4f at b=%.3f, median %.5f; max weighted sum %.4f; max change/sqrt(eps) %.3f; max |u|_{H^2} %.2f\n",test.c_str(),eps,T,dt,mx[j],par[j],so[B/2],*max_element(mw.begin(),mw.end()),eps>0?mx[j]/sqrt(eps):0.0,h2);
  if(eps==0){ printf("  mean slope of arg u_1 - arg u_{0 or -1} by b:"); for(int b=0;b<B;b+=3) printf(" %.2f:%.3f",par[b],acc[b]/tt); printf("\n"); }
}
