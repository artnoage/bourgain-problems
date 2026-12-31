// Galerkin system i u_n' = n^2 u_n + [Pi_N f(|u|^2)u]_n,  f(y)=b1 y + b2 y^2 ; Strang splitting, nonlinear part by RK (alias free)
#include <complex>
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <string>
#include <cstdlib>
#include <algorithm>
#include "pocketfft_hdronly.h"
typedef std::complex<double> cd;
using std::vector;
struct Sys{
  int N,L; double b1,b2; vector<cd> buf,ph; 
  pocketfft::detail::pocketfft_c<double>* plan;
  Sys(int N_,double b1_,double b2_):N(N_),b1(b1_),b2(b2_){ L=6*N+2; 
    auto good=[](int m){for(int p:{2,3,5})while(m%p==0)m/=p;return m==1;}; while(!good(L))L++;
    buf.resize(L); plan=new pocketfft::detail::pocketfft_c<double>(L);}
  // g = -i Pi_N f(|u|^2)u
  void rhs(const vector<cd>&u,vector<cd>&g){
    std::fill(buf.begin(),buf.end(),cd(0,0));
    for(int n=-N;n<=N;n++) buf[(n+L)%L]=u[n+N];
    plan->exec(reinterpret_cast<pocketfft::detail::cmplx<double>*>(buf.data()),1.0,false);
    for(int j=0;j<L;j++){ double y=std::norm(buf[j]); buf[j]*=(b1+b2*y)*y; }
    plan->exec(reinterpret_cast<pocketfft::detail::cmplx<double>*>(buf.data()),1.0/L,true);
    for(int n=-N;n<=N;n++){ cd z=buf[(n+L)%L]; g[n+N]=cd(z.imag(),-z.real()); }
  }
  double H(const vector<cd>&u){
    std::fill(buf.begin(),buf.end(),cd(0,0));
    double K=0; for(int n=-N;n<=N;n++){ buf[(n+L)%L]=u[n+N]; K+=double(n)*n*std::norm(u[n+N]); }
    plan->exec(reinterpret_cast<pocketfft::detail::cmplx<double>*>(buf.data()),1.0,false);
    double P=0; for(int j=0;j<L;j++){ double y=std::norm(buf[j]); P+=b1*y*y/2+b2*y*y*y/3; }
    return K+P/L;
  }
};
int main(int argc,char**argv){
  int N=atoi(argv[1]); double M=atof(argv[2]),A=atof(argv[3]),b1=atof(argv[4]),b2=atof(argv[5]),T=atof(argv[6]); int seed0=atoi(argv[7]),ns=atoi(argv[8]);
  double cfl=argc>9?atof(argv[9]):1.0;
  for(int s=0;s<ns;s++){
    std::mt19937_64 gen(seed0+s); std::normal_distribution<double> nd(0,std::sqrt(0.5));
    int Nmax=512; vector<cd> gm(2*Nmax+1); 
    // same gammas for all N (order 0,1,-1,2,-2,...)
    gm[Nmax]=cd(nd(gen),nd(gen)); for(int k=1;k<=Nmax;k++){ gm[Nmax+k]=cd(nd(gen),nd(gen)); gm[Nmax-k]=cd(nd(gen),nd(gen)); }
    Sys S(N,b1,b2); vector<cd> u(2*N+1),k1(2*N+1),k2(2*N+1),v(2*N+1),ph(2*N+1),php(2*N+1); vector<double> wt(2*N+1);
    for(int n=-N;n<=N;n++){ double a=std::max(1,std::abs(n)); double abar=A*std::pow(a,-M); wt[n+N]=1/abar; u[n+N]=std::sqrt(abar)*gm[Nmax+n]; }
    double h=cfl/(2.0*N*N); long steps=(long)std::ceil(T/h); h=T/steps;
    for(int n=-N;n<=N;n++){ double th=double(n)*n*h/2; ph[n+N]=cd(cos(th),-sin(th)); }
    auto En=[&](const vector<cd>&z){double e=0;for(int i=0;i<=2*N;i++)e+=wt[i]*std::norm(z[i]);return e;};
    double E0=En(u),H0=S.H(u),mx=0; vector<double> u0(2*N+1); for(int i=0;i<=2*N;i++)u0[i]=std::norm(u[i]);
    double mass=0; for(double x:u0)mass+=x;
    double relHigh=0; 
    vector<double> marks={T/16,T/8,T/4,T/2,T}; size_t mk=0; std::string out;
    for(long st=1;st<=steps;st++){
      for(int i=0;i<=2*N;i++)u[i]*=ph[i];
      S.rhs(u,k1); for(int i=0;i<=2*N;i++)v[i]=u[i]+0.5*h*k1[i]; S.rhs(v,k2); for(int i=0;i<=2*N;i++)u[i]+=h*k2[i];
      for(int i=0;i<=2*N;i++)u[i]*=ph[i];
      if(st%7==0){ double e=std::fabs(En(u)-E0); if(e>mx)mx=e; }
      if(st%701==0){ for(int i=0;i<=2*N;i++){int n=std::abs(i-N); if(n>=N/2&&u0[i]*wt[i]>0.3){ double q=std::fabs(std::norm(u[i])/u0[i]-1)*n; if(q>relHigh)relHigh=q; } } }
      if(mk<marks.size()&&st*h>=marks[mk]-1e-9){ char b[64]; snprintf(b,64," %.4f",mx); out+=b; mk++; }
    }
    printf("N=%d M=%g A=%g b1=%g b2=%g T=%g seed=%d mass=%.4f E0=%.2f | sup|dE| at T/16,T/8,T/4,T/2,T:%s | n*rel.change(high)=%.3f dH/H=%.1e\n",N,M,A,b1,b2,T,seed0+s,mass,E0,out.c_str(),relHigh,(S.H(u)-H0)/H0);
    fflush(stdout);
  }
}
